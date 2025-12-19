import json
from aiogram.types import Message
from aiogram.filters import CommandStart
from loader import red, AsyncSession
import secrets
from aiogram import Router
from database.models import Geolocation
from icecream import ic

router = Router()

@router.message(CommandStart())
async def start_reaction(message: Message):
    tg_id = message.from_user.id
    token = secrets.token_urlsafe(5)
    async with AsyncSession() as session:
        geolocation_record = Geolocation(telegram_id=tg_id)
        session.add(geolocation_record)
        await session.commit()
        await session.refresh(geolocation_record)

    data = {
        "tg_id" : tg_id,
        "geolocation_id" : geolocation_record.id
    }

    red.set(f"geo:{token}", json.dumps(data), ex=60)
    await message.answer(f"Узнай свою геопозицию\nhttp://127.0.0.1:8000/getLocation/?token={token}")





