from fastapi import WebSocket
from typing import Optional
from icecream import ic

class ConnectionManager:
    def __init__(self):
        # Инициализируем как None. Тип: WebSocket или None.
        self.active_connection: Optional[WebSocket] = None

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connection = websocket
        ic("Соединение установлено")

    async def disconnect(self):
        self.active_connection = None
        ic("Соединение разорвано")


    async def send_to_bot(self, message: dict):
        """Отправить данные сервису бота"""
        websocket = self.active_connection
        if websocket:
            await websocket.send_json(message)

