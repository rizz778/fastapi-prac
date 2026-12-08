from pymongo import AsyncMongoClient

client = None
database=None

async def connect_to_mongodb():
    global client,database

    client=AsyncMongoClient(
        ""
    )

    database=client["user_management"]

    await database.command("ping")
    print("connected to MongoDB")

async def close_mongodb_connection():
    global client

    if client:
        await client.close()
        print("MongoDB connection closed")

        