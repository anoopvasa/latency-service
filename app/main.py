from fastapi import FastAPI
from pydantic import BaseModel
import orjson
import os
import uuid
from app.data_models import EchoIn, EchoOut, CreateSessionIn, CreateSessionOut
from fastapi import HTTPException
from app.store import get_redis

app = FastAPI(title="latency-service")


# Session Management

@app.post("/session/create", response_model=CreateSessionOut)
async def create_session(body: CreateSessionIn):
    if not body.user_id:
        raise HTTPException(status_code=400, detail="user_id required")
    sid = str(uuid.uuid4())
    r = await get_redis()
    await r.set(f"sess:{sid}", body.user_id, ex=300)
    return CreateSessionOut(session_id=sid)

@app.get("/session/{sid}")
async def get_session(sid: str):
    r = await get_redis()
    val = await r.get(f"sess:{sid}")
    if not val:
        raise HTTPException(status_code=404, detail="not found")
    return {"user_id": val}

# Endpoints

@app.get("/health")
async def health():
    return {"status": "OK"}


@app.post("/echo",response_model=EchoOut)
async def echo(body: EchoIn):
    return EchoOut(echoed=body.message)


@app.post("/echoagain",response_model=EchoOut)
async def echo_again(body: EchoIn):
    return EchoOut(echoed=body.message)    