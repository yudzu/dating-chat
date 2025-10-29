# Работа с БД для чата

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from typing import Optional


async def get_other_user(session: AsyncSession, match_id: int, user_id: int) -> Optional[int]:
    result = await session.execute(
        text("SELECT user_a, user_b FROM matches WHERE id = :id"),
        {"id": match_id}
    )
    row = result.mappings().first()
    if not row:
        return None
    if row["user_a"] == user_id:
        return row["user_b"]
    if row["user_b"] == user_id:
        return row["user_a"]
    return None


async def save_message(session: AsyncSession, match_id: int, sender_id: int, content: str):
    result = await session.execute(
        text("INSERT INTO messages(match_id, sender_id, content) VALUES(:m, :s, :c) RETURNING id, sent_at"),
        {"m": match_id, "s": sender_id, "c": content}
    )
    row = result.mappings().first()
    await session.commit()
    return row
