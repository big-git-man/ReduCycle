import os
os.environ['DATABASE_URL']='sqlite:///./test_reducycle.db'
from fastapi.testclient import TestClient
from app.main import app

def test_health_and_devices():
    with TestClient(app) as client:
        assert client.get('/health').json()['status']=='ok'
        assert any(x['slug']=='laptop' for x in client.get('/api/devices').json())

def test_recommendation_safety_first():
    with TestClient(app) as client:
        r=client.post('/api/recommend',json={'device_slug':'laptop','works':'yes','damaged':'no','battery_hazard':'yes','goal':'keep'})
        assert r.status_code==200 and r.json()['pathway']=='special-handling'

def test_recommendation_validation():
    with TestClient(app) as client:
        assert client.post('/api/recommend',json={}).status_code==422

def test_unknown_device_is_not_recommended():
    with TestClient(app) as client:
        response=client.post('/api/recommend',json={'device_slug':'invented-device','works':'yes','damaged':'no','battery_hazard':'no','goal':'keep'})
        assert response.status_code==404

def test_admin_location_requires_secret():
    with TestClient(app) as client:
        response=client.post('/api/admin/locations',json={})
        assert response.status_code==403
