# pg_management/config/database.py

from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
import os

from models.building import Building
from models.floor import Floor
from models.room import Room
from models.bed import Bed
from models.owner import Owner
from models.customer import Customer
from models.booking import Booking


async def init_db():
    client = AsyncIOMotorClient("mongodb://localhost:27017")
    db = client.practiseDB
    await init_beanie(database=db, document_models=[Building,Floor,Room,Bed,Owner,Customer,Booking])