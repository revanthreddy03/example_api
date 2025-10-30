# schemas/customer.py

from pydantic import BaseModel, EmailStr
from typing import Optional

class CustomerCreate(BaseModel):
    name: str
    phone_number: str
    email: Optional[EmailStr] = None
    gender: Optional[str] = None
    address: Optional[str] = None
    id_proof: Optional[str] = None
    emergency_contact: Optional[str] = None