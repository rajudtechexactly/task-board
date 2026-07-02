from tests.conftest import auth_headers


def test_project_crud_and_board(client):
    headers = auth_headers(client)

    # Create project
    resp = client.post(
        "/api/projects",
        json={"name": "My Project", "description": "Test"},
        headers=headers,
    )
    assert resp.status_code == 201
    project_id = resp.json()["id"]

    # Board is auto-created with three columns
    board = client.get(f"/api/projects/{project_id}/board", headers=headers)
    assert board.status_code == 200
    assert len(board.json()["columns"]) == 3

    # List projects
    listing = client.get("/api/projects", headers=headers)
    assert listing.json()["total"] == 1

    # Update
    upd = client.put(
        f"/api/projects/{project_id}",
        json={"name": "Renamed"},
        headers=headers,
    )
    assert upd.json()["name"] == "Renamed"


def test_task_lifecycle_and_activity(client):
    headers = auth_headers(client)
    project_id = client.post(
        "/api/projects", json={"name": "P"}, headers=headers
    ).json()["id"]

    # Create task
    task = client.post(
        "/api/tasks",
        json={"project_id": project_id, "title": "Task 1", "priority": "high"},
        headers=headers,
    )
    assert task.status_code == 201
    task_id = task.json()["id"]
    assert task.json()["status"] == "todo"

    # Move via status endpoint
    moved = client.put(
        f"/api/tasks/{task_id}/status",
        json={"status": "done"},
        headers=headers,
    )
    assert moved.json()["status"] == "done"

    # Board move endpoint
    client.put(
        "/api/board/task/move",
        json={"task_id": task_id, "status": "in_progress", "position": 0},
        headers=headers,
    )

    # Comments
    comment = client.post(
        f"/api/tasks/{task_id}/comments",
        json={"comment": "Nice work"},
        headers=headers,
    )
    assert comment.status_code == 201

    comments = client.get(f"/api/tasks/{task_id}/comments", headers=headers)
    assert comments.json()["total"] == 1

    # Activity log records actions
    acts = client.get(f"/api/projects/{project_id}/activities", headers=headers)
    assert acts.json()["total"] >= 3


def test_member_cannot_create_project(client):
    auth_headers(client)  # first user = admin
    member = auth_headers(
        client, name="Member", email="member@example.com"
    )
    resp = client.post("/api/projects", json={"name": "X"}, headers=member)
    assert resp.status_code == 403
