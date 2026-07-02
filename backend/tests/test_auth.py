def test_register_first_user_is_admin(client):
    resp = client.post(
        "/api/auth/register",
        json={"name": "Admin", "email": "admin@example.com", "password": "password123"},
    )
    assert resp.status_code == 201
    data = resp.json()
    assert data["user"]["role"] == "admin"
    assert data["access_token"]


def test_second_user_is_member(client):
    client.post(
        "/api/auth/register",
        json={"name": "Admin", "email": "admin@example.com", "password": "password123"},
    )
    resp = client.post(
        "/api/auth/register",
        json={"name": "Bob", "email": "bob@example.com", "password": "password123"},
    )
    assert resp.json()["user"]["role"] == "member"


def test_duplicate_email_rejected(client):
    payload = {"name": "A", "email": "a@example.com", "password": "password123"}
    client.post("/api/auth/register", json=payload)
    resp = client.post("/api/auth/register", json=payload)
    assert resp.status_code == 409


def test_login_and_me(client):
    client.post(
        "/api/auth/register",
        json={"name": "Admin", "email": "admin@example.com", "password": "password123"},
    )
    resp = client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "password123"},
    )
    assert resp.status_code == 200
    token = resp.json()["access_token"]

    me = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == "admin@example.com"


def test_protected_route_requires_token(client):
    assert client.get("/api/auth/me").status_code == 401


def test_login_wrong_password(client):
    client.post(
        "/api/auth/register",
        json={"name": "Admin", "email": "admin@example.com", "password": "password123"},
    )
    resp = client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "wrong"},
    )
    assert resp.status_code == 401
