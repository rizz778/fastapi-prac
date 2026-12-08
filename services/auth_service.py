
async def get_user_by_email(collection,email:str):
    return await collection.find_one({"email":email})