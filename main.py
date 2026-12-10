from fastapi.responses import JSONResponse
from time import process_time
import uuid
from pymongo import response
from fastapi import FastAPI,Request
from routes import user,auth,chat
from contextlib import asynccontextmanager
from core.database import(
    connect_to_mongodb,
    close_mongodb_connection
)
from fastapi.middleware.cors import CORSMiddleware
import time

# fastapi automatically creates three endpoints
# /docs
# /redoc
# OPENApi documents you endpoints and pydantic models
#intitalise your fastapi app like we do const app=express()
# use fastapi documentation for reading https://fastapi.tiangolo.com/?utm_source=chatgpt.com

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

app.add_middleware(
     CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)
# implementation of middleware
# middlewares in fastapi is applied globally on the http request
# if we want to assign a unique request id
# if we wnat to log incoming requests time and resposne status and time


# normal flow
#HTTP REQUEST
#MIDDLEWARE
#ROUTING AND DEPENDENCY RESOLUTION
#ENDPOINT
#SERVICE
#INTERFACE
#MONGODB
#MIDDLEWARE PROCESSES RESPOSNE AND SENDS IT BACK TO CLIENT

@app.middleware("http") # this registers for all http endpoints
#call_next() calls next part of the code
# X-Process-Time passes processing time to headers of response
async def request_timing_endpoint(
    request:Request,
    call_next
):
  request_id=str(uuid.uuid4())
  start_time=time.perf_counter()-start_time

  response = await call_next(request)

  process_time=time.perf_counter()-start_time
  response.headers["X-Request-ID"]=request_id
  response.headers["X-Process-Time"]=str(
    round(process_time,4)
  )

  print(
    f"{request.method} {request.url.path}"
    f"->{response.status_code}"
    f"in {process_time:.4f}"
  ) # send these logs to grafana loki


#define your endpoints setup your middlewares
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(chat.router)
@app.get("/") #decorator modifies behaviour of a function similar to app.get("/",callback) in node
async def root():
    return {"message":"FastAPI is running"} # we use dictionary in python json in js

@app.get("/health")
async def health():
    return {"status":"health"}

@app.exception_handler(Exception)
async def global_exception_handler(
    request:Request,
    exc: Exception
): 
  print(f"Unexpected error:{exc}")

  return JSONResponse(
    status_code=500,
    content={
        "detail":"Internal Server Error"
    }
  )