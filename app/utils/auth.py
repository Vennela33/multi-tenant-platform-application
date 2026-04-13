from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
from app.config import settings
import hashlib

pwd_context = CryptContext(schemes=["bcrypt"])



# 🔐 Step 2: Hash using bcrypt
def hash_password(password: str):
    sha256_hash = hashlib.sha256(password.encode()).hexdigest()
    return pwd_context.hash(sha256_hash)


# 🔐 Step 3: Verify password
def verify_password(password: str, hashed: str):
    sha256_hash = hashlib.sha256(password.encode()).hexdigest()
    return pwd_context.verify(sha256_hash, hashed)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=24)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)