from beanie import Document
from typing import Optional

class Room(Document):
    room_number: str
    floor_id: str  # Link to Floor
    owner_id: str  # Link to Owner

    class Settings:
        name = "rooms"