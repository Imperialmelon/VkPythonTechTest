from datetime import datetime
from sqlalchemy import (
    TIMESTAMP,
    func,
)

from sqlalchemy.orm import Mapped, mapped_column
from app.store.base.base_model import BaseModel


class User(BaseModel):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    login: Mapped[str] = mapped_column(unique=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(nullable=False)
    salt: Mapped[str] = mapped_column(nullable=False)
    project_id: Mapped[int] = mapped_column(nullable=False)
    env: Mapped[str] = mapped_column(nullable=False)
    domain: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), nullable=False, server_default=func.now())
    locktime: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True), nullable=True, default=None)
