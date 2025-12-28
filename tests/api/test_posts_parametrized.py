import pytest

@pytest.mark.parametrize("post_id", [1, 2, 3, 4, 5])
def test_get_post_by_id(api_client, post_id):
    response = api_client.get(f"/posts/{post_id}")

    assert response.status_code == 200
    assert response.json()["id"] == post_id
