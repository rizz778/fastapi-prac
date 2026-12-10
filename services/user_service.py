from core.security import hash_password
from fastapi import HTTPException
from schemas.user import UserCreate,UserUpdate,UserResponse
from pymongo.errors import DuplicateKeyError
from bson import ObjectId


def serialize_user(user):
    return {
        "id":str(user["_id"]),
        "name":user["name"],
        "email":user["email"],
        "age":user["age"],
        "role":user.get("role","user")
    }

# find() returns a cursor so we convert it to a list
async def get_all_users(collection,skip:int,limit:int):
    users=await (collection.find()
    .sort("_id",1)
    .skip(skip)
    .limit(limit)
    .to_list(length=limit)
    )
    return [serialize_user(user) for user in users]

# finds one document matching the filter
async def get_user_by_id(collection,user_id: str):
    if not ObjectId.is_valid(user_id):
        return None

    user = await collection.find_one(
        {"_id": ObjectId(user_id)}
    )

    return serialize_user(user) if user else None


#insert_one insert one document result.inserted_id gives generated mongo db document 
async def create_user(collection,user_data:UserCreate):

    safe_data={
        "name":user_data["name"],
        "email":user_data["email"],
        "age": user_data["age"],
        "hashed_password": hash_password(
            user_data["password"]
        ),
        "role":"user"
    }
    try:
        result=await collection.insert_one(safe_data)

    except DuplicateKeyError:
        return None
    
    safe_data["_id"]=result.inserted_id
    return serialize_user(safe_data)



async def update_user(collection,user_id:int,update_data:UserUpdate):

    if not ObjectId.is_valid(user_id):
        return None
    
    result = await collection.update_one(
        {"_id":ObjectId(user_id)},
        {"$set":update_data}
    )

    if result.matched_count==0:
        return None
    
    return await get_user_by_id(collection,user_id)


async def delete_user(collection, user_id: str):
    if not ObjectId.is_valid(user_id):
        return False

    result = await collection.delete_one(
        {"_id": ObjectId(user_id)}
    )

    return result.deleted_count > 0
