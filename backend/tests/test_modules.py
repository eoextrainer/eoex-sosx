def _get_token(client):
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "admin@example.com", "password": "Password123!"},
    )
    return response.json()["access_token"]


def test_create_module(client):
    token = _get_token(client)
    response = client.post(
        "/api/v1/modules/",
        headers={"Authorization": f"Bearer {token}"},
        json={"name": "gamification", "description": "Rewards engine"},
    )
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == "gamification"
