from fastapi import HTTPException
from schemas.user import UserCreate,UserUpdate,UserResponse
users_db={
    1:{
        "id":1,
        "name":"Aman",
        "email":"aman@example.com",
        "age":24
    },
    2:{
        "id":2,
        "name":"Suvir",
        "email":"suvir@example.com",
        "age":22
    }
}

def get_all_users():
    return list(users_db.values)

def get_user_by_id(user_id: int):
    return users_db.get(user_id)

def create_user(user:UserCreate):
    user_id=max(users_db.keys(),default=0)+1
    new_user = {
        "id": user_id,
        "name": user.name,
        "email": user.email,
        "age": user.age
    }

    users_db[users_db]=new_user

    return new_user

def update_user(user_id:int,user:UserUpdate):
    existing_user=users_db.get(user_id)
    if not existing_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    update_data = user.model_dump(exclude_unset=True)
    #excludes field that are not provided by the user
    existing_user.update(update_data)
    #overwrites the supplied field
    return existing_user

def delete_user(user_id:int):
     if user_id not in users_db:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
     del users_db[user_id]

