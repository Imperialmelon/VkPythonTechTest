from typing import TYPE_CHECKING, Any

from app.store.database.database import Database
from redis import Redis as RedisClient
if TYPE_CHECKING:
    from app.web.app import Application


class Redis(Database):
    def __init__(self, app: "Application"):
        super().__init__(app)

        self.client: Redis | None = None

    async def connect(self, *args):
        url = f"redis://:{self.app.config.redis.password}" \
            f"@{self.app.config.redis.host}:{self.app.config.redis.port}/" \
            f"{self.app.config.redis.database}"
        self.client = RedisClient.from_url(url)

    async def disconnect(self, *args):
        if self.client:
            self.client.close()
            self.client = None
