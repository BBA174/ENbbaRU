# -*- coding: utf-8 -*-
"""
Перевод текста с русского на английский через Google Translate (deep-translator).
Обработка ошибок: при сбое возвращаем исходный текст и логируем.
"""
import logging
from deep_translator import GoogleTranslator

import config

logger = logging.getLogger(__name__)
_translator: GoogleTranslator | None = None


def _get_translator() -> GoogleTranslator:
    global _translator
    if _translator is None:
        _translator = GoogleTranslator(source=config.SOURCE_LANG, target=config.TARGET_LANG)
    return _translator


def translate(text: str) -> str:
    """
    Перевести текст ru -> en. При ошибке возвращает исходный текст.
    Пустую строку не переводит.
    """
    if not text or not text.strip():
        return text
    try:
        result = _get_translator().translate(text.strip())
        return result if result else text
    except Exception as e:
        logger.warning("Translation failed, using original text: %s", e, exc_info=False)
        return text
