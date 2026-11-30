# Demo Instructions

## Локально
- Backend: uvicorn (см. backend/README.md)
- Frontend: `npx serve ./frontend`

## Docker
```bash
export ADMIN_PASSWORD='use-a-unique-strong-password'
export JWT_SECRET="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export AKSI_CORS_ORIGINS='http://localhost:3000,http://localhost:5173'
docker compose -f docker/docker-compose.yml up --build
```
Frontend: http://localhost:8080
Backend:  http://localhost:8000/health
