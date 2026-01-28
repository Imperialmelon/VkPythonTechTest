from datetime import datetime
import pytest
from app.usecase.user.usecase import UserUseCase
from app.schemas.user import UserResponse, UserList


class FakeUserAccessor:
    async def get_users(self):
        class User:
            id = 1
            login = "test@ya.ru"
            project_id = 1
            env = "prod"
            domain = "regular"
            created_at = datetime.now()
            locktime = None
        return UserList(users=[User()])

    async def lock_user(self, user_id):
        class User:
            id = 1
            login = "test@ya.ru"
            project_id = 1
            env = "prod"
            domain = "regular"
            created_at = datetime.now()
            locktime = None
        return User()

    async def release_user(self, user_id):
        class User:
            id = 1
            login = "test@ya.ru"
            project_id = 1
            env = "prod"
            domain = "regular"
            created_at = datetime.now()
            locktime = None
        return User()


class FakeAuthAccessor:
    def __init__(self):
        self.removed = None

    def remove(self, session_id):
        self.removed = session_id


@pytest.mark.asyncio
class TestUserUseCase:
    @pytest.fixture
    def user_uc(self):
        return UserUseCase()

    @pytest.fixture
    def user_acc(self):
        return FakeUserAccessor()

    @pytest.fixture
    def auth_acc(self):
        return FakeAuthAccessor()

    async def test_logout(self, user_uc, auth_acc):
        session_id = "abc123"
        await user_uc.logout(session_id, auth_acc)
        assert auth_acc.removed == session_id

    async def test_get_users(self, user_uc, user_acc):
        response = await user_uc.get_users(user_acc)
        assert isinstance(response, UserList)
        assert len(response.users) == 1
        assert response.users[0].login == "test@ya.ru"

    async def test_lock_user(self, user_uc, user_acc):
        locked = await user_uc.lock_user(1, user_acc)
        assert isinstance(locked, UserResponse)
        assert locked.login == "test@ya.ru"

    async def test_release_user(self, user_uc, user_acc):
        released = await user_uc.release_user(1, user_acc)
        assert isinstance(released, UserResponse)
        assert released.login == "test@ya.ru"
