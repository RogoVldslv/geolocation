import os
from aiogram import Bot, Dispatcher
from sqlalchemy.orm import declarative_base
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from config import BOT_TOKEN, DB_URL
from redis import Redis

engine = create_async_engine(DB_URL, echo=True)

AsyncSession = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,  # чтобы атрибуты объектов хранились в памяти, а не каждый раз приходилось обращаться к бд
)

Base = declarative_base()

red = Redis(
    host=os.getenv("REDIS_HOST"),
    port=6379,
    decode_responses=True
)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()