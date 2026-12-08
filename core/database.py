from pymongo import AsyncMongoClient
from fastapi import Request
import os

# we have a database called user_management and a collection called users

async def connect_to_mongodb(app):

    client=AsyncMongoClient(
        os.getenv("MONGODB_URL")
    )

    await client.admin.command("ping")

    app.state.mongo_client=client
    app.state.users_collection=(
        client["user_management"]["users"]
    )

async def close_mongodb_connection(app):
    await app.state.mongo_client.close()

def get_users_collection(request:Request):
    return request.app.state.users_collection