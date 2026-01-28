from app.schemas.user import UserToCreate, UserList

from app.store.models.user import User
from app.store.base.base_accessor import BaseAccessor


from sqlalchemy import Row, Sequence, func, select, update, insert, update
from sqlalchemy.exc import IntegrityError, SQLAlchemyError


class AuthAccessor(BaseAccessor):
    def put(self, session_id: str, user_id: int):
        client = self.app.redis.client
        client.set(f"session_id:{session_id}", user_id)

    def remove(self, session_id: str):
        client = self.app.redis.client
        if self.get(session_id) is None:
            raise ValueError
        client.delete(f"session_id:{session_id}")

    def get(self, session_id: str) -> str | None:
        client = self.app.redis.client
        user_id = client.get(f"session_id:{session_id}")
        return user_id
