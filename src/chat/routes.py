# WebSocket и REST API для чата

from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query, Depends
from sqlalchemy import text
from src.db import AsyncSessionLocal, get_session
from src.chat.manager import ConnectionManager
from src.chat.service import get_other_user, save_message
from src.auth import decode_token

router = APIRouter()
manager = ConnectionManager()


@router.websocket("/ws/chat")
async def websocket_chat(ws: WebSocket, token: str = Query(...), match_id: int = Query(...)):
    user_id = decode_token(token)

    async with AsyncSessionLocal() as session:
        other_id = await get_other_user(session, match_id, user_id)
        if not other_id:
            await ws.close(code=4403)
            return

    await manager.connect(user_id, ws)
    await ws.send_json({"info": f"connected to match {match_id}"})

    try:
        while True:
            data = await ws.receive_json()
            content = data.get("content")
            if not content:
                await ws.send_json({"error": "empty message"})
                continue

            async with AsyncSessionLocal() as session:
                row = await save_message(session, match_id, user_id, content)

            msg = {
                "id": row["id"],
                "match_id": match_id,
                "sender_id": user_id,
                "content": content,
                "sent_at": row["sent_at"].isoformat()
            }

            await manager.send_to_user(user_id, msg)
            await manager.send_to_user(other_id, msg)

    except WebSocketDisconnect:
        manager.disconnect(user_id, ws)


@router.get("/chat/messages")
async def get_messages(token: str, match_id: int, session=Depends(get_session)):
    user_id = decode_token(token)
    result = await session.execute(
        text("SELECT * FROM messages WHERE match_id = :m ORDER BY sent_at"),
        {"m": match_id}
    )
    rows = result.mappings().all()
    return [dict(r) for r in rows]
