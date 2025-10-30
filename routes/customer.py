# routes/customer.py

from fastapi import APIRouter, Depends
from auth.dependencies import get_current_owner
from models.owner import Owner
from models.customer import Customer
from schemas.customer import CustomerCreate
from datetime import datetime


router = APIRouter(prefix="/customers", tags=["customers"])

@router.get("/")
async def get_customers(current_owner: Owner = Depends(get_current_owner)):
    return await Customer.find(Customer.owner_id == str(current_owner.id)).to_list()


@router.post("/")
async def create_customer(data: CustomerCreate, current_owner: Owner = Depends(get_current_owner)):
    customer = Customer(
        **data.dict(),
        owner_id=str(current_owner.id),
        created_at=datetime.now()
    )
    await customer.insert()
    return {"message": "Customer created", "customer_id": str(customer.id)}
