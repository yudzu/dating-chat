# Модели таблиц для чата и матчей

from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, BigInteger, Text, TIMESTAMP, func

Base = declarative_base()


class Match(Base):
    __tablename__ = "matches"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_a = Column(BigInteger, nullable=False)
    user_b = Column(BigInteger, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)


class Message(Base):
    __tablename__ = "messages"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    match_id = Column(BigInteger, nullable=False)
    sender_id = Column(BigInteger, nullable=False)
    content = Column(Text, nullable=False)
    sent_at = Column(TIMESTAMP(timezone=True), server_default=func.now(), nullable=False)
