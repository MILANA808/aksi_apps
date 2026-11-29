# main.py — FastAPI Backend (AKSI Milana)
import os
import time
import logging
from typing import Any, Dict

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from jose import jwt, JWTError

JWT_SECRET = os.getenv("JWT_SECRET", "").strip()
CORS_ORIGINS = [x.strip() for x in os.getenv("AKSI_CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",") if x.strip()]
JWT_ALG = "HS256"
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")

logger = logging.getLogger("aksi")
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="AKSI Milana Backend", version="1.0.0", openapi_url="/api/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)

API_PREFIX = "/api"

class LoginIn(BaseModel):
    password: str

class ProcessIn(BaseModel):
    text: str | None = None
    payload: Dict[str, Any] | None = None

security = HTTPBearer()

def require_jwt_secret() -> None:
    if len(JWT_SECRET) < 32 or JWT_SECRET in {"CHANGE_ME_NOW", "secret", "changeme"}:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="JWT_SECRET must be configured as a random secret of at least 32 characters",
        )

def create_token(sub: str) -> str:
    require_jwt_secret()
    payload = {"sub": sub, "iat": int(time.time()), "scope": "aksi"}
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)

def require_auth(token: HTTPAuthorizationCredentials = Depends(security)) -> Dict[str, Any]:
    require_jwt_secret()
    try:
        data = jwt.decode(token.credentials, JWT_SECRET, algorithms=[JWT_ALG])
        return data
    except JWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

@app.get(API_PREFIX + "/status")
def status_ok():
    return {"status": "ok", "service": "AKSI Milana Backend", "time": int(time.time())}

@app.get(API_PREFIX + "/demo")
def demo():
    return {"demo": True, "items": [{"id": 1, "title": "Hello AKSI"}, {"id": 2, "title": "Milana <3"}]}

@app.post(API_PREFIX + "/auth/login")
def login(inp: LoginIn):
    require_jwt_secret()
    if not ADMIN_PASSWORD:
        raise HTTPException(status_code=503, detail="ADMIN_PASSWORD is not set on server")
    if inp.password != ADMIN_PASSWORD:
        raise HTTPException(status_code=401, detail="Wrong password")
    token = create_token("admin")
    return {"token": token, "token_type": "bearer"}

@app.post(API_PREFIX + "/process")
def process(inp: ProcessIn, user=Depends(require_auth)):
    logger.info("process request by %s", user.get("sub"))
    text = inp.text or ""
    result = {
        "received_text": text,
        "has_payload": bool(inp.payload),
        "length": len(text),
        "upper": text.upper() if text else "",
    }
    return {"ok": True, "result": result}

@app.get("/health")
def health():
    return {"status": "ok"}
