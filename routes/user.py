from fastapi import APIRouter, HTTPException,Depends,Query
from schemas.user import UserCreate,UserResponse,UserUpdate
from services import user_service
from dependencies import auth
from core.database import get_users_collection

router=APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/",response_model=[UserResponse])
async def get_users(skip:int=Query(default=0,ge=0),
limit:int=Query(default=20,ge=1,le=100),
collection=Depends(get_users_collection)):
    return user_service.get_all_users(collection,skip,limit)

@router.get("/{user_id}",response_model=UserResponse)
async def get_user(user_id:str,collection=Depends(get_users_collection)):
    user=await user_service.get_user_by_id(collection,user_id)
    if not user:
        raise HTTPException(404,"USER NOT FOUND")


@router.post("/",response_model=UserResponse,status_code=201)
async def create_user(user:UserCreate,collection=Depends(get_users_collection)):
    new_user=await user_service.create_user(user,collection)

    if new_user is None:
        raise HTTPException(409,"Email already registered")

    return new_user




@router.patch("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: str,
    user: UserUpdate,
    collection=Depends(get_users_collection)
):
    update_data = user.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    updated_user = await user_service.update_user(
        collection, user_id, update_data
    )

    if not updated_user:
        raise HTTPException(404, "User not found")

    return updated_user


@router.delete("/{user_id}", status_code=204)
async def delete_user(
    user_id: str,
    collection=Depends(get_users_collection)
):
    deleted = await user_service.delete_user(
        collection, user_id
    )

    if not deleted:
        raise HTTPException(404, "User not found")