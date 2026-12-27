def _register_and_get_tokens(client, email="user@example.com"):
    resp = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": "password123",
            "first_name": "Иван",
            "last_name": "Иванов",
            "favorite_genre_id": 1,
        },
    )
    assert resp.status_code == 201
    return resp.json()


def test_register_login_and_refresh(client):
    tokens = _register_and_get_tokens(client)
    assert "access_token" in tokens and "refresh_token" in tokens

    dup = client.post(
        "/auth/register",
        json={
            "email": "user@example.com",
            "password": "password123",
            "first_name": "Иван",
            "last_name": "Иванов",
        },
    )
    assert dup.status_code == 400

    login_resp = client.post(
        "/auth/login",
        json={"email": "user@example.com", "password": "password123"},
    )
    assert login_resp.status_code == 200

    refresh_resp = client.put(
        "/auth/refresh",
        json={"refresh_token": login_resp.json()["refresh_token"]},
    )
    assert refresh_resp.status_code == 200
    assert "access_token" in refresh_resp.json()


def test_protected_profile_and_password_change(client):
    unauth = client.get("/users/me")
    assert unauth.status_code == 401

    tokens = _register_and_get_tokens(client, "profile@example.com")
    headers = {"Authorization": f"Bearer {tokens['access_token']}"}

    me = client.get("/users/me", headers=headers)
    assert me.status_code == 200
    body = me.json()
    assert body["email"] == "profile@example.com"
    assert "password" not in body and "hashed_password" not in body

    upd = client.patch("/users/me", json={"first_name": "Сергей"}, headers=headers)
    assert upd.status_code == 200
    assert upd.json()["first_name"] == "Сергей"

    pwd_ok = client.put(
        "/users/me/password",
        json={"old_password": "password123", "new_password": "newpassword123"},
        headers=headers,
    )
    assert pwd_ok.status_code == 200

    relogin = client.post(
        "/auth/login",
        json={"email": "profile@example.com", "password": "newpassword123"},
    )
    assert relogin.status_code == 200
