from beanie import Document
from typing import Optional

class Floor(Document):
    building_id: str  # Link to Building
    floor_number: str
    owner_id: str  # Link to Owner

    class Settings:
        name = "floors"