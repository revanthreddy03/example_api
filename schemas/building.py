from pydantic import BaseModel
from typing import Optional

class BuildingCreate(BaseModel):
    name: str
    address: Optional[str] = None
    city: Optional[str] = None

class BuildingResponse(BaseModel):
    id: str
    name: str
    address: Optional[str]
    city: Optional[str]
    owner_id: str


class BuildingUpdate(BaseModel):
    name: Optional[str]
    address: Optional[str]
    city: Optional[str]
