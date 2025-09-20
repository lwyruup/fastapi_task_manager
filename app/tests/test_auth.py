import pytest


@pytest.mark.asyncio
async def test_signup_login_me(client):
    # signup
    r1 = await client.post(
        "/auth/signup",
        json={"email": "a@b.com", "password": "secret"},
    )
    assert r1.status_code in (201, 409)  # 201 - создан, 409 - если повторно

    # login
    r2 = await client.post(
        "/auth/login",
        json={"email": "a@b.com", "password": "secret"},
    )
    assert r2.status_code == 200
    token = r2.json()["access_token"]
    assert isinstance(token, str) and token

    # me
    r3 = await client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert r3.status_code == 200
    data = r3.json()
    assert data["email"] == "a@b.com"
    assert "id" in data