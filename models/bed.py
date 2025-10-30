from beanie import Document
from typing import Optional

class Bed(Document):
    bed_number: str
    room_id: str  # Link to Room
    owner_id: str  # Link to Owner

    class Settings:
        name = "beds"