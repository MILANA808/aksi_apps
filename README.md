# AKSI Milana — Full Product Skeleton

- `/frontend` — интерфейс (vanilla JS)
- `/backend` — FastAPI REST API с JWT
- `/tests` — pytest + smoke
- `/docker` — Dockerfile’ы и compose
- `/docs` — документация

## Docker
```bash
export ADMIN_PASSWORD='set_strong_password'
export JWT_SECRET='set_random_secret'
docker compose -f docker/docker-compose.yml up --build
```
