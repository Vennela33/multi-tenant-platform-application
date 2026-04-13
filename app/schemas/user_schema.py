from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str  # admin / member

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
    organization_id: int
    created_at: datetime

    class Config:
        from_attributes = True

from typing import Optional

class UserUpdate(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[str] = None