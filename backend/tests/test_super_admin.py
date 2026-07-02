from app.core.config import settings
from tests.conftest import auth_headers


def test_admin_cannot_manage_roles(client):
    # First user becomes admin (not super admin).
    admin = auth_headers(client)
    resp = client.get("/api/users/manage", headers=admin)
    assert resp.status_code == 403


def test_super_admin_bootstrap_and_role_change(client, monkeypatch):
    # Configure the super-admin email before registering that user.
    monkeypatch.setattr(settings, "SUPER_ADMIN_EMAIL", "boss@example.com")

    boss = auth_headers(client, name="Boss", email="boss@example.com")
    member = auth_headers(client, name="Member", email="member@example.com")

    # The bootstrapped user is a super admin.
    me = client.get("/api/auth/me", headers=boss).json()
    assert me["role"] == "super_admin"

    # Super admin can list all users with roles.
    listing = client.get("/api/users/manage", headers=boss)
    assert listing.status_code == 200
    member_id = next(u["id"] for u in listing.json() if u["email"] == "member@example.com")

    # Promote the member to admin.
    resp = client.put(
        f"/api/users/{member_id}/role",
        json={"role": "admin"},
        headers=boss,
    )
    assert resp.status_code == 200
    assert resp.json()["role"] == "admin"

    # Now that they are admin they can create projects.
    proj = client.post("/api/projects", json={"name": "P"}, headers=member)
    assert proj.status_code == 201


def test_super_admin_cannot_change_own_role(client, monkeypatch):
    monkeypatch.setattr(settings, "SUPER_ADMIN_EMAIL", "boss@example.com")
    boss = auth_headers(client, name="Boss", email="boss@example.com")
    me = client.get("/api/auth/me", headers=boss).json()
    resp = client.put(
        f"/api/users/{me['id']}/role",
        json={"role": "member"},
        headers=boss,
    )
    assert resp.status_code == 400
