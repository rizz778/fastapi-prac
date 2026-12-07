from pydantic import BaseModel,EmailStr, Field

class UserCreate(BaseModel):
    name:str | None = None
    email:EmailStr
    age:int =Field(ge=18, le=100)
    password:str
    isActive: bool = True

class UserResponse(BaseModel):
    id: int
    name: str
    email:EmailStr
    age:int

