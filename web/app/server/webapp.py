import json
from fastapi import Request, status
from fastapi.responses import HTMLResponse
from loader import red
from fastapi import FastAPI, WebSocket
from fastapi.templating import Jinja2Templates
from icecream import ic
from server.connection_manager import ConnectionManager
from aiokafka import AIOKafkaProducer
import asyncio

manager = ConnectionManager()

app = FastAPI()
templates = Jinja2Templates(directory="templates")

producer = AIOKafkaProducer(bootstrap_servers='kafka:9092')

@app.on_event("startup")
async def startup_event():
    while True:
        try:
            await producer.start()
            ic("Запустил")
            return
        except Exception as e:
            ic(f"Web exception when start: {e}")
            await asyncio.sleep(5)

@app.on_event("shutdown")
async def shutdown_event():
    await producer.stop()

@app.get("/getLocation/", response_class=HTMLResponse)
async def get_location(request: Request, token: str):
    if red.get(f"geo:{token}"):
        return templates.TemplateResponse(
            "location.html",
            {"request": request, "token": token}
        )
    else:
        return templates.TemplateResponse(
            "error.html",
            {"request": request}
        )


@app.post("/api/post", status_code=status.HTTP_202_ACCEPTED)
async def get_data(item: dict):
    redis_key = f"geo:{item.get('token')}"
    redis_response = json.loads(red.get(redis_key))
    if redis_response:
        payload = json.dumps({
            "action": "send_geo",
            "tg_id": redis_response["tg_id"],
            "geolocation_id" : redis_response["geolocation_id"],
            "lat": item["data"]["lat"],
            "lng": item["data"]["lng"]
        }).encode("utf-8")
        await producer.send_and_wait("geo-bot",payload)
        red.delete(redis_key)
        return {"status": "queued"}
    return {"status": "permission denied"}

# @app.websocket("/ws")
# async def websocket_connect(websocket : WebSocket):
#     await manager.connect(websocket)
#     try:
#         while True:
#             ic(await websocket.receive_text())
#             event = await websocket.receive()
#             if event['type'] == 'websocket.disconnect':
#                 break
#     finally:
#         await manager.disconnect()
