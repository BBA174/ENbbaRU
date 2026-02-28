# -*- coding: utf-8 -*-
"""
Точка входа: запуск бота, логирование в файл и консоль, подключение роутеров.
"""
import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

import config
from database import close as db_close
from handlers import channel_router

# ——— Логирование: и в файл, и в консоль ———
def setup_logging() -> None:
    root = logging.getLogger()
    root.setLevel(logging.INFO)
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Консоль
    console = logging.StreamHandler(sys.stdout)
    console.setLevel(logging.INFO)
    console.setFormatter(formatter)
    root.addHandler(console)

    # Файл
    try:
        file_handler = logging.FileHandler(config.LOG_FILE, encoding="utf-8")
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        root.addHandler(file_handler)
    except OSError as e:
        logging.warning("Could not open log file %s: %s", config.LOG_FILE, e)

    logging.info("Logging configured: console + %s", config.LOG_FILE)


async def main() -> None:
    setup_logging()
    logger = logging.getLogger(__name__)

    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()
    dp.include_router(channel_router)

    try:
        logger.info(
            "Starting bot: source=%s target=%s",
            config.SOURCE_CHANNEL_ID,
            config.TARGET_CHANNEL_ID,
        )
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()
        db_close()
        logger.info("Bot stopped.")


if __name__ == "__main__":
    asyncio.run(main())
