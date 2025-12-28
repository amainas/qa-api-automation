from core.api_client import APIClient

client = APIClient()

def test_get_posts_returns_200():
    response = client.get("/posts")
    assert response.status_code == 200

def test_get_posts_returns_list():
    response = client.get("/posts")
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0
