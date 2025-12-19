from icecream import ic
import asyncio
import json
from aiokafka import AIOKafkaConsumer
from loader import AsyncSession
from database.models import Geolocation

async def consume(bot):

    while True:
        consumer = AIOKafkaConsumer(
            "geo-bot",
            bootstrap_servers="kafka:9092",
            group_id="tg_bot_group",
            retry_backoff_ms=500
        )
        try:
            await consumer.start()
            async for msg in consumer:
                data = json.loads(msg.value)
                tg_id = data.get("tg_id")
                ic(data)

                if not tg_id:
                    continue
                lat = data["lat"]
                lng = data["lng"]
                geolocation_id = data["geolocation_id"]

                async with AsyncSession() as session:
                    geolocation = await session.get(Geolocation,geolocation_id)
                    if not geolocation:
                        return
                    geolocation.latitude = lat
                    geolocation.longitude = lng
                    geolocation.is_sent = True
                    await session.commit()
                await bot.send_location(
                    tg_id,
                    latitude=lat,
                    longitude=lng
                )
                ic(f"Геолокация отправлена пользователю {tg_id}")



        except Exception as e:
            ic(f"Consume err: {e}")
            await asyncio.sleep(5)
        finally:
            await consumer.stop()

