from app.schemas.user import UserToCreate, UserList, UserWithHash

from app.store.models.user import User
from app.store.base.base_accessor import BaseAccessor


from sqlalchemy import func, select, update, insert, update


class UserAccessor(BaseAccessor):
    async def create_user(self, user: UserToCreate) -> User | None:
        async with self.app.postgres.session.begin() as session:
            stmt = insert(User).values(**user.model_dump()).returning(User)
            result = await session.execute(stmt)
            created_user = result.scalar_one()

            return created_user

    async def get_user_by_login(self, login: str) -> UserWithHash | None:
        async with self.app.postgres.session.begin() as session:
            result = await session.execute(select(User).where(User.login == login))
            return result.scalar_one_or_none()

    async def get_users(self) -> UserList:
        async with self.app.postgres.session.begin() as session:
            stmt = select(User)
            result = await session.execute(stmt)
            users = result.scalars().all()
            return UserList(users=users)

    async def lock_user(self, user_id: int) -> User | None:
        async with self.app.postgres.session.begin() as session:
            stmt = update(User).where(
                User.locktime.is_(None),
                User.id == user_id).values(
                locktime=func.now()).returning(User)
            result = await session.execute(stmt)
            locked_user = result.scalar_one_or_none()
            return locked_user

    async def release_user(self, user_id: int) -> User | None:
        async with self.app.postgres.session.begin() as session:
            stmt = update(User).where(
                User.locktime.is_not(None),
                User.id == user_id).values(
                locktime=None).returning(User)
            result = await session.execute(stmt)
            released_user = result.scalar_one_or_none()
            return released_user
