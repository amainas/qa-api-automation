def test_get_non_existing_post(api_client):
    response = api_client.get("/posts/999999")
    assert response.status_code == 404
