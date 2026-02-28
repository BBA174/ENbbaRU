# -*- coding: utf-8 -*-
"""
SQLite: хранение ID уже обработанных сообщений (защита от дублей при перезапуске).
"""
import sqlite3
import logging
from pathlib import Path

import config

logger = logging.getLogger(__name__)
_conn: sqlite3.Connection | None = None


def get_connection() -> sqlite3.Connection:
    """Единственное подключение к БД."""
    global _conn
    if _conn is None:
        db_path = Path(config.DATABASE_PATH)
        db_path.parent.mkdir(parents=True, exist_ok=True)
        _conn = sqlite3.connect(str(db_path), check_same_thread=False)
        _conn.execute(
            """
            CREATE TABLE IF NOT EXISTS processed (
                message_id INTEGER NOT NULL,
                chat_id INTEGER NOT NULL,
                PRIMARY KEY (message_id, chat_id)
            )
            """
        )
        _conn.commit()
        logger.info("Database connected: %s", config.DATABASE_PATH)
    return _conn


def is_processed(chat_id: int, message_id: int) -> bool:
    """Проверить, обрабатывали ли уже это сообщение."""
    conn = get_connection()
    row = conn.execute(
        "SELECT 1 FROM processed WHERE chat_id = ? AND message_id = ?",
        (chat_id, message_id),
    ).fetchone()
    return row is not None


def mark_processed(chat_id: int, message_id: int) -> None:
    """Отметить сообщение как обработанное."""
    conn = get_connection()
    conn.execute(
        "INSERT OR IGNORE INTO processed (chat_id, message_id) VALUES (?, ?)",
        (chat_id, message_id),
    )
    conn.commit()
    logger.debug("Marked processed: chat_id=%s message_id=%s", chat_id, message_id)


def close() -> None:
    """Закрыть соединение с БД."""
    global _conn
    if _conn is not None:
        _conn.close()
        _conn = None
        logger.info("Database connection closed.")
