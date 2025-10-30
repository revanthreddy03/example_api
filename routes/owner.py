# pg_management/routes/user.py

from fastapi import APIRouter, HTTPException
from models.owner import Owner
from schemas.owner import OwnerSignup
from utils.security import hash_password
from beanie import PydanticObjectId

from schemas.auth import LoginRequest, TokenResponse
from utils.security import verify_password, create_access_token

router = APIRouter(prefix="/owners", tags=["owners"])



@router.post("/signup")
async def signup(owner_data: OwnerSignup):
    if owner_data.phone_number:
        existing_owner = await Owner.find_one(Owner.phone_number == owner_data.phone_number)
        if existing_owner:
            raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pw = hash_password(owner_data.password)
    owner = Owner(
        name=owner_data.name,
        email=owner_data.email,
        phone_number=owner_data.phone_number,
        hashed_password=hashed_pw
    )
    await owner.insert()
    return {"message": "Owner registered successfully", "owner_id": str(owner.id)}


@router.get("/{owner_id}")
async def get_owner(owner_id: PydanticObjectId):
    owner = await Owner.get(owner_id)
    if not owner:
        raise HTTPException(status_code=404, detail="Owner not found")
    return owner



@router.post("/login", response_model=TokenResponse)
async def login(data: LoginRequest):
    owner = await Owner.find_one(Owner.phone_number == data.phone_number)
    if not owner or not verify_password(data.password, owner.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid phone number or password")

    token = create_access_token({"sub": str(owner.id)})
    return TokenResponse(access_token=token)
