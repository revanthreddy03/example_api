from fastapi import APIRouter, HTTPException, Depends
from models.building import Building
from schemas.building import BuildingCreate, BuildingUpdate
from typing import List
from models.owner import Owner
from beanie import PydanticObjectId
from auth.dependencies import get_current_owner
from datetime import datetime

router = APIRouter(prefix="/buildings", tags=["buildings"])

@router.post("/")
async def create_building(
    building_data: BuildingCreate,
    current_owner: Owner = Depends(get_current_owner)
):
    building = Building(
        **building_data.dict(),
        owner_id=str(current_owner.id)
    )
    await building.insert()
    return {"message": "Building created successfully", "building_id": str(building.id)}

@router.get("/", response_model=List[Building])
async def get_buildings_by_owner(current_owner: Owner = Depends(get_current_owner)):
    buildings = await Building.find(Building.owner_id == str(current_owner.id)).to_list()
    return buildings

@router.get("/{building_id}")
async def get_building_by_id(
    building_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    building = await Building.get(building_id)
    if not building or building.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Building not found")
    return building

@router.put("/{building_id}")
async def update_building(
    building_id: PydanticObjectId,
    update_data: BuildingUpdate,
    current_owner: Owner = Depends(get_current_owner)
):
    building = await Building.get(building_id)
    if not building or building.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Building not found")

    update_dict = update_data.dict(exclude_unset=True)
    await building.set(update_dict)
    return {"message": "Building updated successfully"}

@router.delete("/{building_id}")
async def delete_building(
    building_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    building = await Building.get(building_id)
    if not building or building.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Building not found")

    await building.delete()
    return {"message": "Building deleted successfully"}