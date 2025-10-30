from pydantic import BaseModel

class FloorCreate(BaseModel):
    building_id: str
    floor_number: str

class FloorUpdate(BaseModel):
    floor_number: str

class FloorResponse(BaseModel):
    id: str
    building_id: str
    floor_number: str