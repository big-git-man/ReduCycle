from contextlib import asynccontextmanager
from math import asin, cos, radians, sin, sqrt
from fastapi import Depends, FastAPI, Header, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, selectinload
from .database import Base, engine, get_db
from .models import AnalyticsEvent, Course, Device, Location, LocationVerification, TechnologyModel
from .schemas import AnalyticsEventIn, LocationCreate, LocationUpdate, RecommendationRequest, VerificationCreate
from .seed import seed
from .services import recommend
from .settings import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db=next(get_db()); seed(db); db.close()
    yield

app=FastAPI(title="ReduCycle API",version="1.0.0",lifespan=lifespan)
app.add_middleware(CORSMiddleware,allow_origins=settings.cors_origins.split(','),allow_methods=["GET","POST","PATCH"],allow_headers=["Content-Type","X-Admin-Token"])

def device_out(d): return {"slug":d.slug,"name":d.name,"category":d.category.name,"description":d.description,"components":d.components,"reuse_guidance":d.reuse_guidance,"repair_guidance":d.repair_guidance,"recycling_guidance":d.recycling_guidance,"safety_notes":d.safety_notes,"source_url":d.source_url}
@app.get('/health')
def health(): return {"status":"ok"}
@app.get('/api/devices')
def devices(db:Session=Depends(get_db)): return [device_out(d) for d in db.query(Device).options(selectinload(Device.category)).order_by(Device.name)]
@app.get('/api/devices/{slug}')
def device(slug:str,db:Session=Depends(get_db)):
    d=db.query(Device).options(selectinload(Device.category)).filter_by(slug=slug).first()
    if not d: raise HTTPException(404,"Device not found")
    return device_out(d)
@app.post('/api/recommend')
def recommendation(payload:RecommendationRequest, db:Session=Depends(get_db)):
    if not db.query(Device.id).filter_by(slug=payload.device_slug).first(): raise HTTPException(404,"Device not found")
    return recommend(payload)
@app.get('/api/courses')
def courses(db:Session=Depends(get_db)): return [{"slug":c.slug,"title":c.title,"description":c.description,"lessons":[{"slug":l.slug,"title":l.title,"summary":l.summary,"objectives":l.objectives,"content":l.content,"sources":l.sources,"questions":[{"id":q.id,"prompt":q.prompt,"options":q.options,"explanation":q.explanation} for q in l.questions]} for l in c.lessons]} for c in db.query(Course).options(selectinload(Course.lessons))]
@app.get('/api/models/3d')
def models(db:Session=Depends(get_db)): return [{"slug":m.slug,"name":m.name,"description":m.description,"asset_url":m.asset_url,"source":m.source,"license":m.license,"components":[{"slug":c.slug,"name":c.name,"description":c.description,"function":c.function} for c in m.components]} for m in db.query(TechnologyModel).options(selectinload(TechnologyModel.components))]
def distance_km(lat1:float, lon1:float, lat2:float, lon2:float)->float:
    dlat,dlon=radians(lat2-lat1),radians(lon2-lon1)
    a=sin(dlat/2)**2+cos(radians(lat1))*cos(radians(lat2))*sin(dlon/2)**2
    return 6371*2*asin(sqrt(a))
@app.get('/api/locations')
def locations(city:str|None=None,item:str|None=None,category:str|None=None,latitude:float|None=None,longitude:float|None=None,distance:float=Query(default=25,gt=0,le=500),db:Session=Depends(get_db)):
    q=db.query(Location).filter_by(active=True)
    if city:q=q.filter(Location.city.ilike(f'%{city}%'))
    if category:q=q.filter(Location.category==category)
    found=q.all()
    results=[]
    for x in found:
        if item and item.lower() not in [v.lower() for v in x.accepted_items]: continue
        item_out=location_out(x)
        if latitude is not None and longitude is not None:
            item_out['distance_km']=round(distance_km(latitude,longitude,x.latitude,x.longitude),2)
            if item_out['distance_km']>distance: continue
        results.append(item_out)
    return sorted(results,key=lambda x:x.get('distance_km',0))
@app.get('/api/locations/{location_id}')
def location(location_id:int,db:Session=Depends(get_db)):
    x=db.get(Location,location_id)
    if not x or not x.active: raise HTTPException(404,"Location not found")
    return location_out(x,include_verifications=True)
def location_out(x,include_verifications:bool=False):
    payload={"id":x.id,"name":x.name,"category":x.category,"address":x.address,"city":x.city,"country":x.country,"latitude":x.latitude,"longitude":x.longitude,"accepted_items":x.accepted_items,"opening_hours":x.opening_hours,"website":x.website,"verification_status":x.verification_status,"source_name":x.source_name,"source_url":x.source_url,"last_verified":x.last_verified}
    if include_verifications: payload['verifications']=[{"status":v.status,"source_url":v.source_url,"notes":v.notes,"verified_at":v.verified_at} for v in x.verifications]
    return payload
@app.post('/api/analytics/events',status_code=202)
def analytics(payload:AnalyticsEventIn,db:Session=Depends(get_db)):
    db.add(AnalyticsEvent(name=payload.name,payload=payload.payload));db.commit();return {"accepted":True}
def require_admin(x_admin_token:str|None=Header(default=None)):
    if not settings.admin_token or x_admin_token!=settings.admin_token: raise HTTPException(status.HTTP_403_FORBIDDEN,"Admin authorization required")
@app.post('/api/admin/locations',status_code=201)
def create_location(payload:LocationCreate, _:None=Depends(require_admin),db:Session=Depends(get_db)):
    x=Location(**payload.model_dump());db.add(x);db.commit();db.refresh(x);return location_out(x)
@app.patch('/api/admin/locations/{location_id}')
def update_location(location_id:int,payload:LocationUpdate,_:None=Depends(require_admin),db:Session=Depends(get_db)):
    x=db.get(Location,location_id)
    if not x: raise HTTPException(404,"Location not found")
    for key,value in payload.model_dump(exclude_unset=True).items(): setattr(x,key,value)
    db.commit();db.refresh(x);return location_out(x)
@app.post('/api/admin/locations/{location_id}/verifications',status_code=201)
def verify_location(location_id:int,payload:VerificationCreate,_:None=Depends(require_admin),db:Session=Depends(get_db)):
    x=db.get(Location,location_id)
    if not x: raise HTTPException(404,"Location not found")
    verification=LocationVerification(location=x,**payload.model_dump());x.verification_status=payload.status
    db.add(verification);db.commit();db.refresh(x);return location_out(x,include_verifications=True)
