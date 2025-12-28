def test_create_post(api_client):
    payload = {
        "title": "QA Automation",
        "body": "API testing with pytest",
        "userId": 1
    }

    response = api_client.post("/posts", payload)

    assert response.status_code == 201

    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert "id" in body
