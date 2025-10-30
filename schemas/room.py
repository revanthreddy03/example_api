from pydantic import BaseModel
from typing import Optional


class RoomCreate(BaseModel):
    room_number: str
    floor_id: str



class RoomUpdate(BaseModel):
    room_number: Optional[str] = None
    floor_id: Optional[str] = None