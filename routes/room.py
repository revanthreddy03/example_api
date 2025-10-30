from fastapi import APIRouter, HTTPException, Depends, Query
from beanie import PydanticObjectId
from models.room import Room
from models.floor import Floor
from schemas.room import RoomCreate, RoomUpdate
from models.owner import Owner
from auth.dependencies import get_current_owner
from typing import List

router = APIRouter(prefix="/rooms", tags=["Rooms"])

@router.post("/", response_model=Room)
async def create_room(
    room_data: RoomCreate,
    current_owner: Owner = Depends(get_current_owner)
):
    # Validate floor existence and ownership
    floor = await Floor.get(room_data.floor_id)
    if not floor or floor.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Floor not found or not owned by you")

    room = Room(
        **room_data.dict(),
        owner_id=str(current_owner.id)
    )
    await room.insert()
    return room

@router.get("/", response_model=List[Room])
async def get_rooms_by_floor(
    floor_id: str = Query(..., description="Floor ID to filter rooms"),
    current_owner: Owner = Depends(get_current_owner)
):
    rooms = await Room.find(
        (Room.floor_id == floor_id), (Room.owner_id == str(current_owner.id))
    ).to_list()
    if not rooms:
        raise HTTPException(status_code=404, detail="No rooms found for this floor")
    return rooms

@router.get("/{room_id}")
async def get_room_by_id(
    room_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    room = await Room.get(room_id)
    if not room or room.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Room not found")
    return room

@router.put("/{room_id}")
async def update_room(
    room_id: PydanticObjectId,
    update_data: RoomUpdate,
    current_owner: Owner = Depends(get_current_owner)
):
    room = await Room.get(room_id)
    if not room or room.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Room not found")

    await room.set(update_data.dict(exclude_unset=True))
    return {"message": "Room updated successfully"}

@router.delete("/{room_id}")
async def delete_room(
    room_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    room = await Room.get(room_id)
    if not room or room.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Room not found")

    await room.delete()
    return {"message": "Room deleted successfully"}