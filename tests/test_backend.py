# backend.test.py — pytest for FastAPI
import os
import importlib
from fastapi.testclient import TestClient

os.environ['ADMIN_PASSWORD'] = 'test_password'
os.environ['JWT_SECRET'] = 'test_secret_for_ci_only_0123456789abcdef'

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


def test_login_fails_closed_without_a_strong_jwt_secret(monkeypatch):
    monkeypatch.setattr(app_module, "JWT_SECRET", "short")
    r = client.post('/api/auth/login', json={'password':'test_password'})
    assert r.status_code == 503


def test_cors_does_not_reflect_untrusted_origins():
    r = client.options(
        '/api/status',
        headers={
            'Origin': 'https://attacker.example',
            'Access-Control-Request-Method': 'GET',
        },
    )
    assert 'access-control-allow-origin' not in r.headers
    assert r.headers.get('access-control-allow-credentials') != 'true'
