# -*- coding: utf-8 -*-
"""
Обработка постов из канала-источника: перевод и отправка в канал-приёмник.
"""
import logging
from aiogram import Router, F
from aiogram.types import Message
from aiogram.client.bot import DefaultBotProperties
import config
from database import is_processed, mark_processed
from translator import translate

logger = logging.getLogger(__name__)
router = Router(name="channel")


def _is_service_or_empty(message: Message) -> bool:
    """Служебные или пустые сообщения не пересылаем."""
    has_text = bool(message.text and message.text.strip())
    has_caption = bool(message.caption is not None and message.caption.strip())
    has_photo = bool(message.photo)
    has_video = bool(message.video)
    return not (has_text or has_caption or has_photo or has_video)


@router.channel_post(F.chat.id == config.SOURCE_CHANNEL_ID)
async def on_channel_post(message: Message) -> None:
    """
    Новый пост в канале-источнике: переводим и отправляем в канал-приёмник.
    """
    chat_id = message.chat.id
    message_id = message.message_id

    if is_processed(chat_id, message_id):
        logger.debug("Skip already processed: message_id=%s", message_id)
        return

    if _is_service_or_empty(message):
        logger.debug("Skip service/empty message: message_id=%s", message_id)
        return

    try:
        # Только текст
        if message.text:
            translated = translate(message.text)
            await message.bot.send_message(config.TARGET_CHANNEL_ID, translated)
            logger.info("Forwarded text post: message_id=%s -> target", message_id)
        # Фото (с подписью или без)
        elif message.photo:
            caption = translate(message.caption or "")
            await message.bot.send_photo(
                config.TARGET_CHANNEL_ID,
                photo=message.photo[-1].file_id,
                caption=caption or None,
            )
            logger.info("Forwarded photo post: message_id=%s -> target", message_id)
        # Видео (с подписью или без)
        elif message.video:
            caption = translate(message.caption or "")
            await message.bot.send_video(
                config.TARGET_CHANNEL_ID,
                video=message.video.file_id,
                caption=caption or None,
            )
            logger.info("Forwarded video post: message_id=%s -> target", message_id)
        # Только подпись без медиа (редко, но бывает как caption в другом типе)
        elif message.caption:
            translated = translate(message.caption)
            await message.bot.send_message(config.TARGET_CHANNEL_ID, translated)
            logger.info("Forwarded caption-only post: message_id=%s -> target", message_id)

        mark_processed(chat_id, message_id)
    except Exception as e:
        logger.exception("Failed to process message_id=%s: %s", message_id, e)
        # Не помечаем как обработанное — при следующем запуске попробуем снова
        # Исключение не пробрасываем, чтобы бот не падал
