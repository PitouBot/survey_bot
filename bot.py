import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import TOKEN
from handlers import start, help, survey, admin
from database import init_db  


logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

init_db()

logger = logging.getLogger(__name__)
bot = Bot(token=TOKEN)
dp = Dispatcher()

dp.include_router(help.router)
dp.include_router(survey.router)
dp.include_router(admin.router)
dp.include_router(start.router)

async def main():
    logger.info("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
