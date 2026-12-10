from pydantic import BaseModel,EmailStr, Field
from roles import Role
class UserCreate(BaseModel):
    name:str | None = None
    email:EmailStr
    age:int =Field(ge=18, le=100)
    password:str =Field(min_length=8)

class UserResponse(BaseModel):
    id: str
    name: str
    email:EmailStr
    age:int
    role:Role

class UserUpdate(BaseModel):

    name:str|None=None
    email: EmailStr|None=None
    age: int| None=None