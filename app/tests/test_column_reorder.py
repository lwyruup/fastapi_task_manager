import pytest

@pytest.mark.asyncio
async def test_column_reorder(client, auth_token):
    h = {"Authorization": f"Bearer {auth_token}"}

    # проект + доска
    pid = (await client.post("/projects/", headers=h, json={"name":"Beta","key":"BET"})).json()["id"]
    bid = (await client.post("/tm/boards", headers=h, json={"project_id": pid, "name":"Dev"})).json()["id"]

    # 3 колонки
    c1 = (await client.post("/tm/columns", headers=h, json={"board_id": bid, "name":"One"})).json()
    c2 = (await client.post("/tm/columns", headers=h, json={"board_id": bid, "name":"Two"})).json()
    c3 = (await client.post("/tm/columns", headers=h, json={"board_id": bid, "name":"Three"})).json()

    # меняем порядок: c3 -> 0, c1 -> 1, c2 -> 2
    items = [
        {"id": c3["id"], "order": 0},
        {"id": c1["id"], "order": 1},
        {"id": c2["id"], "order": 2},
    ]
    r = await client.patch("/tm/columns/reorder", headers=h, json=items)
    assert r.status_code == 204