from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import json
import asyncio
from backend.redis_bus.redis_client import RedisClient, RAW_SPOT, DERIVED_GREEKS

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"])
redis_client = RedisClient().get_client()

@app.get("/api/market-summary")
async def get_summary():
    spot = redis_client.hgetall(RAW_SPOT.format("NIFTY"))
    greeks = redis_client.get(DERIVED_GREEKS.format("NIFTY"))
    metrics = redis_client.get("derived:metrics:NIFTY")
    bias = redis_client.get("signal:bias:NIFTY")
    return {
        "spot": spot,
        "greeks": json.loads(greeks) if greeks else None,
        "metrics": json.loads(metrics) if metrics else None,
        "bias": json.loads(bias) if bias else None
    }

@app.websocket("/ws/ticks")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    pubsub = redis_client.pubsub()
    pubsub.subscribe("tick:spot:NIFTY")
    try:
        while True:
            msg = pubsub.get_message(ignore_subscribe_messages=True)
            if msg:
                await websocket.send_text(msg['data'])
            await asyncio.sleep(0.1)
    except WebSocketDisconnect:
        pass
