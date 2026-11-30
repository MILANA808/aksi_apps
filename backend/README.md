# AKSI Milana — Backend (FastAPI)

## Запуск локально
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export ADMIN_PASSWORD='use-a-unique-strong-password'
export JWT_SECRET="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export AKSI_CORS_ORIGINS='http://localhost:3000,http://localhost:5173'
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API: `http://localhost:8000/api`
Health: `http://localhost:8000/health`

JWT secret must be a random value of at least 32 characters. The API refuses to issue tokens when it is missing or weak.\n\n## Эндпоинты
- `GET /api/status`
- `GET /api/demo`
- `POST /api/auth/login`
- `POST /api/process` (JWT)
