from core.api_client import APIClient

client = APIClient()

def test_get_users():
    response = client.get("/users")
    assert response.status_code == 200

def test_user_has_required_fields():
    response = client.get("/users/1")
    body = response.json()

    assert "id" in body
    assert "name" in body
    assert "email" in body
