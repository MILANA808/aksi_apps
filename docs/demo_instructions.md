# Demo Instructions

## Локально
- Backend: uvicorn (см. backend/README.md)
- Frontend: `npx serve ./frontend`

## Docker
```bash
export ADMIN_PASSWORD='set_strong_password'
export JWT_SECRET='set_random_secret'
docker compose -f docker/docker-compose.yml up --build
```
Frontend: http://localhost:8080
Backend:  http://localhost:8000/health
