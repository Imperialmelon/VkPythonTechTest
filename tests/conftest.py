from datetime import datetime
import pytest
from fastapi import FastAPI
from httpx import AsyncClient, ASGITransport


from app.dependencies.accessor import get_user_accessor, get_auth_accessor
from app.dependencies.usecase import get_user_usecase
from app.dependencies.auth import require_session


class MockUserAccessor:
    async def get_user_by_login(self, login): return None
    async def create_user(self, user): return user
    async def get_users(self): return [1, 2]
    async def lock_user(self, user_id): return 1
    async def release_user(self, user_id): return 2


class MockAuthAccessor:
    def __init__(self): self.data = {}
    def put(self, sid, uid): self.data[sid] = uid
    def remove(self, sid): self.data.pop(sid, None)


class MockUserUseCase:
    async def login(self, req, user_acc, auth_acc): return "session123"
    async def logout(self, sid, auth_acc): return None
    async def get_users(self, user_acc): return [1, 2]

    async def create_user(
        self,
        req,
        user_acc): return {
        "id": 1,
        "env": req.env,
        "domain": req.domain,
        "project_id": req.project_id,
        "login": req.login,
        "created_at": datetime.now(),
        "locktime": None}

    async def lock_user(self, uid, acc): return 1
    async def release_user(self, uid, acc): return 1


@pytest.fixture
def user_accessor():
    return MockUserAccessor()


@pytest.fixture
def auth_accessor():
    return MockAuthAccessor()


@pytest.fixture
def user_usecase():
    return MockUserUseCase()


async def require_session_override(request):
    return "test-session"


@pytest.fixture
def fastapi_app(user_accessor, auth_accessor, user_usecase):
    app = FastAPI()

    app.dependency_overrides[require_session] = lambda: "test-session"
    app.dependency_overrides[get_user_accessor] = lambda: user_accessor
    app.dependency_overrides[get_auth_accessor] = lambda: auth_accessor
    app.dependency_overrides[get_user_usecase] = lambda: user_usecase

    from app.routers.auth.router import auth_router
    from app.routers.user.router import user_router
    app.include_router(user_router)
    app.include_router(auth_router)

    return app


@pytest.fixture
async def client(fastapi_app):
    transport = ASGITransport(app=fastapi_app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
