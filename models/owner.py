# pg_management/models/owner.py

from beanie import Document
from pydantic import EmailStr
from typing import Optional

class Owner(Document):
    name: str
    email: Optional[EmailStr] = None
    phone_number: str
    hashed_password: str

    class Settings:
        name = "owners"
