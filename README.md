# Telegram Channel Translator Bot

Бот переводит посты из канала-источника (русский) в канал-приёмник (английский) через Google Translate.

## Настройка

1. Откройте `config.py` и при необходимости измените:
   - `BOT_TOKEN` — токен от @BotFather
   - `SOURCE_CHANNEL_ID` — ID канала-источника
   - `TARGET_CHANNEL_ID` — ID канала-приёмника

2. Добавьте бота в оба канала **как администратора**.

3. Установите зависимости и запустите:

```bash
pip install -r requirements.txt
python bot.py
```

## Деплой на Railway

- В Railway задайте переменные окружения (опционально): `BOT_TOKEN`, `SOURCE_CHANNEL_ID`, `TARGET_CHANNEL_ID`.
- Команда запуска из Procfile: `python bot.py`.
- Для работы с каналами бот должен получать апдейты типа `channel_post` (по умолчанию они включены в коде).

## Логи и БД

- Логи пишутся в `bot.log` и в консоль.
- ID обработанных сообщений хранятся в SQLite: `processed_messages.db` (путь задаётся в `config.py`).
