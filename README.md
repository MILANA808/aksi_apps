# AKSI Milana — Full Product Skeleton

- `/frontend` — интерфейс (vanilla JS)
- `/backend` — FastAPI REST API с JWT
- `/tests` — pytest + smoke
- `/docker` — Dockerfile’ы и compose
- `/docs` — документация

## Docker
```bash
export ADMIN_PASSWORD='a-unique-strong-admin-password'
export JWT_SECRET="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export AKSI_CORS_ORIGINS='http://localhost:3000,http://localhost:5173'
docker compose -f docker/docker-compose.yml up --build
```
