import asyncio
import config
import logging
from aiogram import Bot, Dispatcher
from handlers import common


async def mail():
    TOKEN_TG = config.TOKEN_TG

    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=TOKEN_TG)
    dp = Dispatcher()


    dp.include_router(common.router)

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(mail())