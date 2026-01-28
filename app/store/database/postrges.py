from typing import TYPE_CHECKING, Any

from sqlalchemy import URL
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.orm import DeclarativeBase
from app.store.base.base_model import BaseModel
from app.store.database.database import Database

if TYPE_CHECKING:
    from app.web.app import Application


class Postrges(Database):
    def __init__(self, app: "Application"):
        super().__init__(app)

        self.engine: AsyncEngine | None = None
        self._db: type[DeclarativeBase] = BaseModel
        self.session: async_sessionmaker[AsyncSession] | None = None

    async def connect(self, *args):
        self.engine = create_async_engine(
            URL.create(
                drivername="postgresql+asyncpg",
                username=self.app.config.postgres.user,
                password=self.app.config.postgres.password,
                host=self.app.config.postgres.host,
                port=self.app.config.postgres.port,
                database=self.app.config.postgres.database,
            ),
            echo=True,
        )
        self.session = async_sessionmaker(
            self.engine, class_=AsyncSession, expire_on_commit=False
        )

    async def disconnect(self, *args):
        await self.engine.dispose()
