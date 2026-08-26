"""FastAPI/WebSocket server that receives DOM data from scrappy and the extension."""

import socket
from datetime import datetime, timezone

from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from .config import load_port

app = FastAPI()

start_time = datetime.now(timezone.utc)


@app.on_event("startup")
def announce_health_url():
    port = load_port()
    print(f"fundy: server started, health check at http://xen:{port}/health")


@app.get("/health")
def health():
    return {"start_time": start_time.isoformat()}


@app.websocket("/ws")
async def ws_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            message = await websocket.receive()
            if "text" in message:
                print(f"fundy: received filename {message['text']!r}")
            elif "bytes" in message:
                print(f"fundy: received {len(message['bytes'])} bytes")
    except WebSocketDisconnect:
        pass
