import logging
import asyncio
from loader import bot, dp
from src.middelwares import CheckerSubscriptionsOnChannel,CheckerOnCallbackData
from src.handlers import router
from listeners import kafka
import logging

# Отключаем детальные логи от aiokafka и kafka


async def main():
    logging.getLogger('aiokafka').setLevel(logging.WARNING)
    logging.getLogger('kafka').setLevel(logging.WARNING)
    dp.message.outer_middleware.register(CheckerSubscriptionsOnChannel())
    dp.callback_query.outer_middleware.register(CheckerOnCallbackData())
    
    dp.include_router(router)

    task = asyncio.create_task(kafka.consume(bot))

    await bot.delete_webhook(drop_pending_updates=True)
    try:
        await dp.start_polling(bot)
    finally:
        task.cancel()





if __name__ == "__main__":
    logging.basicConfig(format='%(message)s :%(name)s -%(asctime)s'
                        ,level=logging.DEBUG)
    asyncio.run(main())


