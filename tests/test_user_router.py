from datetime import datetime
import pytest


class U:
    def __init__(
            self,
            id,
            login,
            env="prod",
            domain="regular",
            created_at=None,
            locktime=None):
        self.id = id
        self.login = login
        self.env = env
        self.domain = domain
        self.created_at = created_at or datetime.now()
        self.locktime = locktime


@pytest.mark.asyncio
async def test_get_users(client, user_accessor):

    resp = await client.get("/users/")

    resp_json = resp.json()
    assert len(resp_json) == 2


@pytest.mark.asyncio
async def test_create_user(client, user_accessor):

    resp = await client.post("/users/", json={
        "login": "admin@ya.ru",
        "password": "abcd",
        "env": "prod",
        "domain": "regular",
        "project_id": 1
    })

    assert resp.status_code == 201
    assert resp.json()["login"] == "admin@ya.ru"


@pytest.mark.asyncio
async def test_lock_user(client, user_accessor):

    resp = await client.put("/users/lock/1")

    assert resp.status_code == 200
    assert resp.json() == "user locked"


@pytest.mark.asyncio
async def test_release_user(client, user_accessor):

    resp = await client.put("/users/release/1")

    assert resp.json() == "released user"
