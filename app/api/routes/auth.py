from fastapi import APIRouter
from app.core.security import create_access_token

router = APIRouter()

@router.post("/login")
async def login():
    token = create_access_token({"sub": "user1"})
    return {"access_token": token, "token_type": "bearer"}
