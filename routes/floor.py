from fastapi import APIRouter, HTTPException, Depends, Query
from beanie import PydanticObjectId
from models.floor import Floor
from schemas.floor import FloorCreate, FloorUpdate
from models.owner import Owner
from models.building import Building
from typing import List
from auth.dependencies import get_current_owner

router = APIRouter(prefix="/floors", tags=["Floors"])

@router.post("/", response_model=Floor)
async def create_floor(floor: FloorCreate, current_owner: Owner = Depends(get_current_owner)):
    # Check if building exists and belongs to current owner
    building = await Building.get(floor.building_id)
    if not building or building.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Building not found or not owned by you")

    new_floor = Floor(**floor.dict(), owner_id=str(current_owner.id))
    await new_floor.insert()
    return new_floor

@router.get("/", response_model=List[Floor])
async def get_floors_by_building(
    building_id: str = Query(..., description="Building ID to filter floors"),
    current_owner: Owner = Depends(get_current_owner)
):
    floors = await Floor.find(
        (Floor.building_id == building_id),
        (Floor.owner_id == str(current_owner.id))
    ).to_list()
    if not floors:
        raise HTTPException(status_code=404, detail="No floors found for this building")
    return floors

@router.get("/{floor_id}")
async def get_floor_by_id(
    floor_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    floor = await Floor.get(floor_id)
    if not floor or floor.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Floor not found")
    return floor

@router.put("/{floor_id}")
async def update_floor(
    floor_id: PydanticObjectId,
    update_data: FloorUpdate,
    current_owner: Owner = Depends(get_current_owner)
):
    floor = await Floor.get(floor_id)
    if not floor or floor.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Floor not found")

    await floor.set(update_data.dict(exclude_unset=True))
    return {"message": "Floor updated successfully"}

@router.delete("/{floor_id}")
async def delete_floor(
    floor_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    floor = await Floor.get(floor_id)
    if not floor or floor.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Floor not found")

    await floor.delete()
    return {"message": "Floor deleted successfully"}