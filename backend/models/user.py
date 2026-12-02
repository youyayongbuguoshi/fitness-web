from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from db.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    username: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    nickname: Mapped[str] = mapped_column(String(64), default="")
    fitness_goal: Mapped[str] = mapped_column(String(32), default="保持健康")
    experience_level: Mapped[str] = mapped_column(String(32), default="beginner")
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
