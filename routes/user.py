from fastapi import APIRouter
from schemas.user import UserCreate,UserResponse
router=APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/")
async def get_users():
    return {"users":[]}

@router.get("/{user_id}")
async def get_user(user_id:int):
    return {"user_id":user_id}

@router.post("/",response_model=UserResponse)
async def create_user(user:UserCreate):
    new_user = {
        "id": 1,
        "name": user.name,
        "email": user.email,
        "age": user.age,
        "password": user.password
    }

    return new_user


