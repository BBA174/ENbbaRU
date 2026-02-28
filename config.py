# -*- coding: utf-8 -*-
"""
Конфигурация бота. Можно переопределить через переменные окружения (для Railway).
"""
import os

# Токен бота (из BotFather) — теперь ТОЛЬКО из переменной окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")

# ID канала-источника (русский)
SOURCE_CHANNEL_ID = int(os.getenv("SOURCE_CHANNEL_ID", "-1002279899269"))

# ID канала-приёмника (английский)
TARGET_CHANNEL_ID = int(os.getenv("TARGET_CHANNEL_ID", "-1003608093392"))

# Путь к БД SQLite
DATABASE_PATH = os.getenv("DATABASE_PATH", "processed_messages.db")

# Путь к файлу логов
LOG_FILE = os.getenv("LOG_FILE", "bot.log")

# Языки перевода
SOURCE_LANG = "ru"
TARGET_LANG = "en"