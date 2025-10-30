# Entry point of the app

# pg_management/main.py

from fastapi import FastAPI
from config.database import init_db

from routes.building import router as building_router
from routes.floor import router as floor_router
from routes.room import router as room_router
from routes.bed import router as bed_router
from routes.owner import router as owner_router
from routes.customer import router as customer_router
from routes.booking import router as booking_router

app = FastAPI(title="orangestays_api")

app.include_router(building_router)
app.include_router(floor_router)
app.include_router(room_router)
app.include_router(bed_router)
app.include_router(owner_router)
app.include_router(customer_router)
app.include_router(booking_router)

# eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI2OTAxY2M1NDcyNWE3Y2JlYjlkNmRmMDgiLCJleHAiOjE3NjE4MTQxMjd9.F2FIWV3eF2X5i7fD6B5-7KH8nXMysYR8gF8nc86JL1I
@app.on_event("startup")
async def on_startup():
    await init_db()

@app.get("/")
async def root():
    return {"message": "orangestay api is running!"}