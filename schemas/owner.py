# pg_management/schemas/owner.py
from pydantic import BaseModel, EmailStr
from typing import Optional

class OwnerSignup(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    phone_number: str
    password: str