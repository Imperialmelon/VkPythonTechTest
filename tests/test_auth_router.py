import pytest


class U:
    def __init__(self, id, login, salt="s", hashed_password="p"):
        self.id = id
        self.login = login
        self.salt = salt
        self.hashed_password = hashed_password


@pytest.mark.asyncio
async def test_login_success(client, user_accessor, auth_accessor):

    response = await client.post("/auth/login", json={
        "login": "test@ya.ru",
        "password": "123"
    })

    assert response.status_code == 200
    assert "session_id" in response.cookies


@pytest.mark.asyncio
async def test_logout(client, auth_accessor):
    resp = await client.post("/auth/logout")

    assert resp.status_code == 200
