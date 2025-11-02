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

JWT_SECRET = os.getenv("JWT_SECRET", "CHANGE_ME_NOW")
JWT_ALG = "HS256"
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "")

logger = logging.getLogger("aksi")
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="AKSI Milana Backend", version="1.0.0", openapi_url="/api/openapi.json")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_PREFIX = "/api"

class LoginIn(BaseModel):
    password: str

class ProcessIn(BaseModel):
    text: str | None = None
    payload: Dict[str, Any] | None = None

security = HTTPBearer()

def create_token(sub: str) -> str:
    payload = {"sub": sub, "iat": int(time.time()), "scope": "aksi"}
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)

def require_auth(token: HTTPAuthorizationCredentials = Depends(security)) -> Dict[str, Any]:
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
    if not ADMIN_PASSWORD:
        raise HTTPException(status_code=500, detail="ADMIN_PASSWORD is not set on server")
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
