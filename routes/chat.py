from fastapi import APIRouter,WebSocket,WebSocketDisconnect

router=APIRouter()

@router.websocket("/ws/chat") # this defines the websocket endpoint
async def chat(websocket:WebSocket):

    await websocket.accept() # accept the connection

    try:
        while True: # listener loop
            message=await websocket.receive_text()

            await websocket.send_text(
                f"Server recieved{message}"
            )
    except WebSocketDisconnect:
        print("Client Disconnected")