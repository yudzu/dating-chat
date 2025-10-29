# Простая работа с JWT токенами

import jwt
from fastapi import HTTPException

JWT_SECRET = "dev-secret"
JWT_ALG = "HS256"


def create_token(user_id: int) -> str:
    return jwt.encode({"user_id": user_id}, JWT_SECRET, algorithm=JWT_ALG)


def decode_token(token: str) -> int:
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])
        return int(payload["user_id"])
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid token")
