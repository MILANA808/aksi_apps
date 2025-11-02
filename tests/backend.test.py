# backend.test.py — pytest for FastAPI
import os
import importlib
from fastapi.testclient import TestClient

os.environ['ADMIN_PASSWORD'] = 'test_password'
os.environ['JWT_SECRET'] = 'test_secret'

app_module = importlib.import_module('backend.main')
app = app_module.app
client = TestClient(app)

def test_status():
    r = client.get('/api/status')
    assert r.status_code == 200
    assert r.json().get('status') == 'ok'

def test_login_and_process():
    r = client.post('/api/auth/login', json={'password':'test_password'})
    assert r.status_code == 200
    token = r.json()['token']
    r2 = client.post('/api/process', headers={'Authorization': f'Bearer {token}'}, json={'text':'Hello'})
    assert r2.status_code == 200
    data = r2.json()
    assert data['ok'] is True
    assert data['result']['upper'] == 'HELLO'
