from contextlib import asynccontextmanager
from math import cos, radians
from fastapi import Depends, FastAPI, Header, HTTPException, Query, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session, selectinload
from .database import Base, engine, get_db
from .models import AnalyticsEvent, Course, Device, Location, TechnologyModel
from .schemas import AnalyticsEventIn, LocationCreate, RecommendationRequest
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
def recommendation(payload:RecommendationRequest): return recommend(payload)
@app.get('/api/courses')
def courses(db:Session=Depends(get_db)): return [{"slug":c.slug,"title":c.title,"description":c.description,"lessons":[{"slug":l.slug,"title":l.title,"summary":l.summary,"objectives":l.objectives,"content":l.content,"sources":l.sources,"questions":[{"id":q.id,"prompt":q.prompt,"options":q.options,"explanation":q.explanation} for q in l.questions]} for l in c.lessons]} for c in db.query(Course).options(selectinload(Course.lessons))]
@app.get('/api/models/3d')
def models(db:Session=Depends(get_db)): return [{"slug":m.slug,"name":m.name,"description":m.description,"asset_url":m.asset_url,"source":m.source,"license":m.license,"components":[{"slug":c.slug,"name":c.name,"description":c.description,"function":c.function} for c in m.components]} for m in db.query(TechnologyModel).options(selectinload(TechnologyModel.components))]
@app.get('/api/locations')
def locations(city:str|None=None,item:str|None=None,db:Session=Depends(get_db)):
    q=db.query(Location).filter_by(active=True)
    if city:q=q.filter(Location.city.ilike(f'%{city}%'))
    found=q.all()
    return [location_out(x) for x in found if not item or item.lower() in [v.lower() for v in x.accepted_items]]
def location_out(x): return {"id":x.id,"name":x.name,"category":x.category,"address":x.address,"city":x.city,"country":x.country,"latitude":x.latitude,"longitude":x.longitude,"accepted_items":x.accepted_items,"opening_hours":x.opening_hours,"website":x.website,"verification_status":x.verification_status,"source_name":x.source_name,"source_url":x.source_url,"last_verified":x.last_verified}
@app.post('/api/analytics/events',status_code=202)
def analytics(payload:AnalyticsEventIn,db:Session=Depends(get_db)):
    db.add(AnalyticsEvent(name=payload.name,payload=payload.payload));db.commit();return {"accepted":True}
def require_admin(x_admin_token:str|None=Header(default=None)):
    if not settings.admin_token or x_admin_token!=settings.admin_token: raise HTTPException(status.HTTP_403_FORBIDDEN,"Admin authorization required")
@app.post('/api/admin/locations',status_code=201)
def create_location(payload:LocationCreate, _:None=Depends(require_admin),db:Session=Depends(get_db)):
    x=Location(**payload.model_dump());db.add(x);db.commit();db.refresh(x);return location_out(x)
