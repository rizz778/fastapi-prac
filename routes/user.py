from fastapi import APIRouter, HTTPException,Depends
from schemas.user import UserCreate,UserResponse,UserUpdate
from services import user_service
from dependencies import auth

router=APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/",response_model=[UserResponse])
async def get_users():
    return user_service.get_all_users()

@router.get("/{user_id}",response_model=UserResponse)
async def get_user(user_id:int):
    return user_service.get_user_by_id(user_id)

@router.post("/",response_model=UserResponse,status_code=201)
async def create_user(user:UserCreate):
    return user_service.create_user(user)


# updating a user

@router.patch("/{user_id}",response_model=UserResponse)
async def update_user(user_id:int,user:UserUpdate):
    return user_service.update_user(user_id,user)


# lets understand dependency injection
@router.delete("/{user_id}",status_code=204)
async def delete_user(user_id:int,user=Depends(auth.require_admin)):
    return user_service.delete_user(user_id)