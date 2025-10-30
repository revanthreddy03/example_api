from beanie import Document
from pydantic import Field
from datetime import date, datetime
from typing import Optional

class Booking(Document):
    customer_id: str
    bed_id: str
    start_date: date
    end_date: date
    status: Optional[str] = "future"  # e.g., future, active, cancelled, completed
    notice_given: Optional[bool] = False
    notice_start_date: Optional[date] = None
    notice_end_date: Optional[date] = None
    cancelled: Optional[bool] = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None
    notes: Optional[str] = None
    owner_id: str  # Link to Owner

    class Settings:
        name = "bookings"