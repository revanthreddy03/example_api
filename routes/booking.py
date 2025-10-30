from fastapi import APIRouter, HTTPException, Depends, Body
from beanie import PydanticObjectId
from models.booking import Booking
from schemas.booking import BookingCreate, BookingUpdate
from models.owner import Owner
from auth.dependencies import get_current_owner
from typing import List
from datetime import date,datetime,timezone

router = APIRouter(prefix="/bookings", tags=["Bookings"])

# Utility: Check if bed is available for given date range
async def is_bed_available(bed_id: str, start_date: date, end_date: date) -> bool:
    overlapping_bookings = await Booking.find(
        (Booking.bed_id == bed_id),
        (Booking.cancelled == False),
        (Booking.start_date <= end_date),
        (Booking.end_date >= start_date)
    ).to_list()
    return len(overlapping_bookings) == 0

@router.post("/")
async def create_booking(
    booking_data: BookingCreate,
    current_owner: Owner = Depends(get_current_owner)
):
    available = await is_bed_available(booking_data.bed_id, booking_data.start_date, booking_data.end_date)
    if not available:
        raise HTTPException(status_code=400, detail="Bed is not available for the selected dates")

    booking = Booking(
        **booking_data.dict(),
        owner_id=str(current_owner.id)
    )
    await booking.insert()
    return {"message": "Booking created successfully", "booking_id": str(booking.id)}

@router.get("/", response_model=List[Booking])
async def get_bookings_by_owner(current_owner: Owner = Depends(get_current_owner)):
    bookings = await Booking.find(Booking.owner_id == str(current_owner.id)).to_list()
    return bookings

@router.get("/{booking_id}")
async def get_booking_by_id(
    booking_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    booking = await Booking.get(booking_id)
    if not booking or booking.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Booking not found")
    return booking

@router.put("/{booking_id}")
async def update_booking(
    booking_id: PydanticObjectId,
    update_data: BookingUpdate,
    current_owner: Owner = Depends(get_current_owner)
):
    booking = await Booking.get(booking_id)
    if not booking or booking.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Booking not found")

    await booking.set(update_data.dict(exclude_unset=True))
    return {"message": "Booking updated successfully"}

@router.delete("/{booking_id}")
async def delete_booking(
    booking_id: PydanticObjectId,
    current_owner: Owner = Depends(get_current_owner)
):
    booking = await Booking.get(booking_id)
    if not booking or booking.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Booking not found")

    await booking.delete()
    return {"message": "Booking deleted successfully"}




@router.put("/{booking_id}/status")
async def update_booking_status(
    booking_id: PydanticObjectId,
    status: str = Body(..., embed=True),
    current_owner: Owner = Depends(get_current_owner)
):
    booking = await Booking.get(booking_id)
    if not booking or booking.owner_id != str(current_owner.id):
        raise HTTPException(status_code=404, detail="Booking not found")

    booking.status = status
    booking.updated_at = datetime.now(timezone.utc)
    await booking.save()
    return {"message": f"Booking status updated to '{status}'"}