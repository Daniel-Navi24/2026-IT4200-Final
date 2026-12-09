def test_home_returns_welcome_message(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.is_json
    assert response.get_json()["message"] == "Welcome to the IT4200 Pokemon API!"


def test_home_lists_endpoints(client):
    endpoints = client.get("/").get_json()["endpoints"]
    assert "/pokemon" in endpoints
    assert "/types" in endpoints
    assert "/battle" in endpoints
    assert "/" not in endpoints


def test_home_has_no_duplicate_endpoints(client):
    endpoints = client.get("/").get_json()["endpoints"]
    assert len(endpoints) == len(set(endpoints))
