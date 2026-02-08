def test_login_success(client):
    response = client.post(
        "/api/v1/auth/login",
        data={"username": "admin@example.com", "password": "Password123!"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]


def test_verify_credentials(client):
    response = client.post(
        "/api/v1/auth/verify",
        data={"username": "admin@example.com", "password": "Password123!"},
    )
    assert response.status_code == 200
    assert response.json()["valid"] is True
