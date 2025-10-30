from pydantic import BaseModel
from datetime import date
from typing import Optional

class BookingCreate(BaseModel):
    customer_id: str
    bed_id: str
    start_date: date
    end_date: date
    status: Optional[str] = "future"
    notice_given: Optional[bool] = False
    notice_start_date: Optional[date] = None
    notice_end_date: Optional[date] = None
    notes: Optional[str] = None


class BookingUpdate(BaseModel):
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    status: Optional[str] = None
    notice_given: Optional[bool] = None
    notice_start_date: Optional[date] = None
    notice_end_date: Optional[date] = None
    cancelled: Optional[bool] = None
    notes: Optional[str] = None