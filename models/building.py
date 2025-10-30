from beanie import Document
from pydantic import BaseModel
from typing import Optional

class Building(Document):
    name: str
    address: Optional[str] = None
    city: Optional[str] = None
    owner_id: str  # This will link to the Owner

    class Settings:
        name = "buildings"