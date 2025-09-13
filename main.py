import asyncio
import logging
import os

from aiogram import Bot, Dispatcher

from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv('TOKEN')
from app.handlers import router

bot = Bot(token=TOKEN) 
dp = Dispatcher()

async def main():
    dp.include_router(router)
    await dp.start_polling(bot)


if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO) # отключить
    asyncio.run(main()) 