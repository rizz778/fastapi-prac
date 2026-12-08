from fastapi import FastAPI
from routes import user,auth
from contextlib import asynccontextmanager
from core.database import(
    connect_to_mongodb,
    close_mongodb_connection
)
#intitalise your fastapi app like we do const app=express()
app=FastAPI(
    title="Practice API",
    version="1.0.0"
)

@asynccontextmanager
async def lifespan(app:FastAPI):
    await connect_to_mongodb(app)

    yield

    await close_mongodb_connection(app)

app=FastAPI(
    title="Practice API",
    version="1.0.0",
    lifespan=lifespan
)
#define your endpoints setup your middlewares
app.include_router(user.router)
app.include_router(auth.router)
@app.get("/") #decorator modifies behaviour of a function similar to app.get("/",callback) in node
async def root():
    return {"message":"FastAPI is running"} # we use dictionary in python json in js

@app.get("/health")
async def health():
    return {"status":"health"}