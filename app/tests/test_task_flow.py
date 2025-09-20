import pytest
# tests/test_task_flow.py
import uuid
import pytest

@pytest.mark.asyncio
async def test_board_column_task_flow(client, auth_token):
    h = {"Authorization": f"Bearer {auth_token}"}
    uniq_key = "ALP_" + uuid.uuid4().hex[:6]

    r_p = await client.post("/projects/", headers=h, json={"name": "Alpha", "key": uniq_key})
    assert r_p.status_code == 201
    proj_id = r_p.json()["id"]

    # доска
    r_b = await client.post("/tm/boards", headers=h, json={"project_id": proj_id, "name":"Dev"})
    assert r_b.status_code == 201
    board_id = r_b.json()["id"]

    # колонки
    r_c1 = await client.post("/tm/columns", headers=h, json={"board_id": board_id, "name":"To Do"})
    r_c2 = await client.post("/tm/columns", headers=h, json={"board_id": board_id, "name":"Doing"})
    assert r_c1.status_code == 201 and r_c2.status_code == 201
    col1, col2 = r_c1.json()["id"], r_c2.json()["id"]

    # задача
    r_t = await client.post("/tm/tasks", headers=h, json={"column_id": col1, "title":"Implement login"})
    assert r_t.status_code == 201
    task_id = r_t.json()["id"]
    assert r_t.json()["order"] == 0

    # перенос задачи
    r_mv = await client.patch(f"/tm/tasks/{task_id}/move", headers=h, json={"to_column_id": col2})
    assert r_mv.status_code == 200
    assert r_mv.json()["column_id"] == col2
    assert r_mv.json()["order"] == 0  # первая в новой колонке