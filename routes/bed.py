from fastapi import APIRouter, HTTPException, Depends, Query
from beanie import PydanticObjectId
from models.bed import Bed
from schemas.bed import BedCreate, BedUpdate
from models.owner import Owner
from models.room import Room
from auth.dependencies import get_current_owner
from typing import List

from typing import Optional
from models.booking import Booking
from datetime import date

router = APIRouter(prefix="/beds", tags=["Beds"])

@router.post("/", response_model=Bed)
async def create_bed(
    bed_data: BedCreate,
    current_owner: Owner = Depends(get_current_owner)
):
    # Validate room existence and ownership
    room = await Room.get(bed_data.room_id)
    if not room or room.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Room not found or not owned by you")

    bed = Bed(
        **bed_data.dict(),
        owner_id=str(current_owner.id)
    )
    await bed.insert()
    return bed

@router.get("/", response_model=List[Bed])
async def get_beds_by_room(
    room_id: str = Query(..., description="Room ID to filter beds"),
    current_owner: Owner = Depends(get_current_owner)
):
    beds = await Bed.find(
        (Bed.room_id == room_id), (Bed.owner_id == str(current_owner.id))
    ).to_list()
    if not beds:
        raise HTTPException(status_code=404, detail="No beds found for this room")
    return beds

@router.get("/{bed_id}")
async def get_bed_by_id(
    bed_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    bed = await Bed.get(bed_id)
    if not bed or bed.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Bed not found")
    return bed

@router.put("/{bed_id}")
async def update_bed(
    bed_id: PydanticObjectId,
    update_data: BedUpdate,
    current_owner: Owner = Depends(get_current_owner)
):
    bed = await Bed.get(bed_id)
    if not bed or bed.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Bed not found")

    await bed.set(update_data.dict(exclude_unset=True))
    return {"message": "Bed updated successfully"}

@router.delete("/{bed_id}")
async def delete_bed(
    bed_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    bed = await Bed.get(bed_id)
    if not bed or bed.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Bed not found")

    await bed.delete()
    return {"message": "Bed deleted successfully"}




@router.get("/available", response_model=List[Bed])
async def get_available_beds(
    start_date: date = Query(...),
    end_date: date = Query(...),
    building_id: Optional[str] = Query(None),
    floor_id: Optional[str] = Query(None),
    room_id: Optional[str] = Query(None),
    current_owner: Owner = Depends(get_current_owner)
):
    # Step 1: Build base query for beds owned by current owner
    bed_query = Bed.find(Bed.owner_id == str(current_owner.id))

    # Step 2: Apply filters
    if room_id:
        bed_query = bed_query.find(Bed.room_id == room_id)
    elif floor_id:
        bed_query = bed_query.find(Bed.room_id.in_(
            await get_room_ids_by_floor(floor_id)
        ))
    elif building_id:
        bed_query = bed_query.find(Bed.room_id.in_(
            await get_room_ids_by_building(building_id)
        ))

    all_beds = await bed_query.to_list()
    available_beds = []

    # Step 3: Check each bed for overlapping bookings
    for bed in all_beds:
        overlapping = await Booking.find(
            (Booking.bed_id == str(bed.id)) &
            (Booking.cancelled == False) &
            (Booking.start_date <= end_date) &
            (Booking.end_date >= start_date)
        ).to_list()

        if not overlapping:
            available_beds.append(bed)

    return available_beds

# Helper functions
async def get_room_ids_by_floor(floor_id: str) -> List[str]:
    from models.room import Room
    rooms = await Room.find(Room.floor_id == floor_id).to_list()
    return [str(room.id) for room in rooms]

async def get_room_ids_by_building(building_id: str) -> List[str]:
    from models.floor import Floor
    from models.room import Room
    floors = await Floor.find(Floor.building_id == building_id).to_list()
    floor_ids = [str(floor.id) for floor in floors]
    rooms = await Room.find(Room.floor_id.in_(floor_ids)).to_list()
    return [str(room.id) for room in rooms]