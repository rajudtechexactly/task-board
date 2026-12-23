"""Tests for the permission rules, deleting, and the order of the cards."""
from tests.conftest import auth_headers


def create_project(client, headers):
    resp = client.post("/api/projects", json={"name": "P"}, headers=headers)
    return resp.json()["id"]


def create_task(client, headers, project_id, **extra):
    resp = client.post(
        "/api/tasks",
        json={"project_id": project_id, "title": "T", **extra},
        headers=headers,
    )
    assert resp.status_code == 201
    return resp.json()


def test_deleting_project_deletes_everything_inside(client):
    admin = auth_headers(client)
    project_id = create_project(client, admin)
    task_id = create_task(client, admin, project_id)["id"]
    comment = client.post(
        f"/api/tasks/{task_id}/comments", json={"comment": "Hi"}, headers=admin
    ).json()

    resp = client.delete(f"/api/projects/{project_id}", headers=admin)
    assert resp.status_code == 200

    assert client.get(f"/api/tasks/{task_id}", headers=admin).status_code == 404
    resp = client.delete(f"/api/comments/{comment['id']}", headers=admin)
    assert resp.status_code == 404


def test_assignee_can_edit_but_not_delete_task(client):
    admin = auth_headers(client)
    member = auth_headers(client, name="Member", email="member@example.com")
    stranger = auth_headers(client, name="Other", email="other@example.com")
    member_id = client.get("/api/auth/me", headers=member).json()["id"]
    project_id = create_project(client, admin)
    task = create_task(client, admin, project_id, assigned_to=member_id)
    url = f"/api/tasks/{task['id']}"

    assert task["assignee"]["name"] == "Member"
    assert client.put(url, json={"title": "A"}, headers=member).status_code == 200
    assert client.put(url, json={"title": "B"}, headers=stranger).status_code == 403
    assert client.delete(url, headers=member).status_code == 403
    assert client.delete(url, headers=admin).status_code == 200


def test_update_changes_only_the_sent_fields(client):
    admin = auth_headers(client)
    project_id = create_project(client, admin)
    task = create_task(client, admin, project_id, description="Keep me")

    updated = client.put(
        f"/api/tasks/{task['id']}", json={"title": "New"}, headers=admin
    ).json()
    assert updated["title"] == "New"
    assert updated["description"] == "Keep me"


def test_null_is_refused_for_required_fields_but_clears_optional_ones(client):
    admin = auth_headers(client)
    admin_id = client.get("/api/auth/me", headers=admin).json()["id"]
    task = create_task(
        client,
        admin,
        create_project(client, admin),
        description="Text",
        due_date="2027-01-01T00:00:00Z",
        assigned_to=admin_id,
    )
    url = f"/api/tasks/{task['id']}"

    for field in ["title", "status", "priority"]:
        resp = client.put(url, json={field: None}, headers=admin)
        assert resp.status_code == 422

    for field in ["description", "due_date", "assigned_to"]:
        resp = client.put(url, json={field: None}, headers=admin)
        assert resp.status_code == 200
        assert resp.json()[field] is None


def test_task_goes_to_the_bottom_of_its_new_column(client):
    admin = auth_headers(client)
    project_id = create_project(client, admin)
    create_task(client, admin, project_id, status="done")
    first = create_task(client, admin, project_id)
    second = create_task(client, admin, project_id)
    assert (first["position"], second["position"]) == (0, 1)

    # Both ways of changing the status must give the next free position.
    moved = client.put(
        f"/api/tasks/{first['id']}/status", json={"status": "done"}, headers=admin
    ).json()
    assert moved["position"] == 1
    moved = client.put(
        f"/api/tasks/{second['id']}", json={"status": "done"}, headers=admin
    ).json()
    assert moved["position"] == 2


def test_only_the_author_or_an_admin_can_change_a_comment(client):
    admin = auth_headers(client)
    author = auth_headers(client, name="Author", email="author@example.com")
    stranger = auth_headers(client, name="Other", email="other@example.com")
    task_id = create_task(client, admin, create_project(client, admin))["id"]
    comment = client.post(
        f"/api/tasks/{task_id}/comments", json={"comment": "Hi"}, headers=author
    ).json()
    url = f"/api/comments/{comment['id']}"

    resp = client.put(url, json={"comment": "x"}, headers=stranger)
    assert resp.status_code == 403
    resp = client.put(url, json={"comment": "Edited"}, headers=author)
    assert resp.json()["comment"] == "Edited"
    # Read it again, to be sure it was really saved in the database.
    saved = client.get(f"/api/tasks/{task_id}/comments", headers=admin).json()
    assert saved["items"][0]["comment"] == "Edited"
    assert client.delete(url, headers=admin).status_code == 200
