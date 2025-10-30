from beanie import Document
from pydantic import EmailStr
from datetime import datetime
from typing import Optional

class Customer(Document):
    owner_id: str  # Link to the owner who added this customer
    name: str
    phone_number: str
    email: Optional[EmailStr] = None
    gender: Optional[str] = None
    address: Optional[str] = None
    id_proof: Optional[str] = None  # e.g., Aadhaar, PAN
    emergency_contact: Optional[str] = None
    created_at: Optional[datetime] = None

    class Settings:
        name = "customers"