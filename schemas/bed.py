from pydantic import BaseModel
from typing import Optional

class BedCreate(BaseModel):
    bed_number: str
    room_id: str


class BedUpdate(BaseModel):
    bed_number: Optional[str] = None
    room_id: Optional[str] = None