from fastapi import Depends,HTTPException

def get_current_user():
    return {"id":1,"name":"suvir","role":"admin"}


def require_admin(user=Depends(get_current_user)):
    if user["role"]!="admin":
        raise HTTPException(status_code=403,detail="Forbidden")
    return user