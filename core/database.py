from pymongo import AsyncMongoClient
from config import settings

# we have a database called user_management and a collection called users

async def connect_to_mongodb(app):

    client=AsyncMongoClient(settings.mongodb_url)

    await client.admin.command("ping")

    database = client[settings.database_name]
    users_collection = database["users"]

    await users_collection.create_index(
        "email",
        unique=True
    )

    app.state.mongo_client = client
    app.state.users_collection = users_collection

async def close_mongodb_connection(app):
    await app.state.mongo_client.close()
