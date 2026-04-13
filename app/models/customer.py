from sqlalchemy import Column, Integer, String, ForeignKey, DateTime,Boolean
from datetime import datetime
from app.database import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True)
    name = Column(String(255))
    email = Column(String(255))
    phone = Column(String(20))

    organization_id = Column(Integer, ForeignKey("organizations.id"))
    assigned_to = Column(Integer, ForeignKey("users.id"), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    is_deleted=Column(Boolean,default=False)