from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.auth_schema import RegisterRequest, LoginRequest
from app.services.auth_service import register_user, login_user

router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/register")
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    user = register_user(db, data.email, data.password, data.organization_name)
    return {"msg": "Admin + Organization created"}


@router.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):

    result = login_user(db, data.email, data.password)

    if not result:
        raise HTTPException(401, "Invalid credentials")

    return {
        "access_token": result["access_token"],
        "role": result["role"],
        "message": "Login successful"
    }