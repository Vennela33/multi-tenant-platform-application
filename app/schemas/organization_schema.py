from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class OrgCreate(BaseModel):
    name: str

class OrgUpdate(BaseModel):
    name: Optional[str] = None


class OrgResponse(BaseModel):
    id: int
    name: str
    created_at: datetime

    class Config:
        from_attributes = True