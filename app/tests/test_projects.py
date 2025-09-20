import pytest


@pytest.mark.asyncio
async def test_create_and_list_projects(client, auth_token):
    headers = {"Authorization": f"Bearer {auth_token}"}

    # create
    r1 = await client.post(
        "/projects/",
        headers=headers,
        json={"name": "Alpha", "key": "ALP"},
    )
    assert r1.status_code == 201, r1.text
    created = r1.json()
    assert created["name"] == "Alpha"
    assert created["key"] == "ALP"

    # list
    r2 = await client.get("/projects/", headers=headers)
    assert r2.status_code == 200
    items = r2.json()
    assert isinstance(items, list)
    assert any(p["key"] == "ALP" for p in items)