def _get_token(client):
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "admin@example.com", "password": "Password123!"},
    )
    return response.json()["access_token"]


def test_list_users_requires_auth(client):
    response = client.get("/api/v1/users/")
    assert response.status_code == 401


def test_create_user_as_admin(client):
    token = _get_token(client)
    response = client.post(
        "/api/v1/users/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "email": "new@example.com",
            "password": "Password123!",
            "nickname": "Newbie",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "new@example.com"
