from fastapi import FastAPI


#intitalise your fastapi app like we do const app=express()
app=FastAPI(
    title="Practice API",
    version="1.0.0"
)

#define your endpoints setup your middlewares

@app.get("/") #decorator modifies behaviour of a function similar to app.get("/",callback) in node
async def root():
    return {"message":"FastAPI is running"} # we use dictionary in python json in js

@app.get("/health")
async def health():
    return {"status":"health"}