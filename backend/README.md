# AKSI Milana — Backend (FastAPI)

## Запуск локально
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ADMIN_PASSWORD='strong_password_here'
export JWT_SECRET='change_me_now'
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API: `http://localhost:8000/api`
Health: `http://localhost:8000/health`

## Эндпоинты
- `GET /api/status`
- `GET /api/demo`
- `POST /api/auth/login`
- `POST /api/process` (JWT)
