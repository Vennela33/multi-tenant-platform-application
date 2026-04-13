from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional

class CustomerCreate(BaseModel):
    name: str
    email: EmailStr
    phone: str

class CustomerUpdate(BaseModel):
    name: Optional[str]
    email: Optional[EmailStr]
    phone: Optional[str]

class CustomerResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    assigned_to: Optional[int]
    organization_id: int
    created_at: datetime

    class Config:
        from_attributes = True