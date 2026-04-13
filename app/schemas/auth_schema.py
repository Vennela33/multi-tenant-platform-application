from pydantic import BaseModel, EmailStr

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    organization_name: str  # creates org + admin

class LoginRequest(BaseModel):
    email: EmailStr
    password: str