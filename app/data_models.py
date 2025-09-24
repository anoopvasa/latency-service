from pydantic import BaseModel

class EchoIn(BaseModel):
    message: str

class EchoOut(BaseModel):
    echoed: str

class CreateSessionIn(BaseModel):
    user_id: str

class CreateSessionOut(BaseModel):
    session_id: str