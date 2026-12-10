def test_list_areas(client):
    response = client.get("/areas")
    data = response.get_json()
    assert response.status_code == 200
    assert data["count"] == 9
    assert len(data["areas"]) == data["count"]


def test_areas_are_in_generation_order(client):
    areas = client.get("/areas").get_json()["areas"]
    generations = [area["generation"] for area in areas]
    assert generations == sorted(generations)
    assert areas[0]["region"] == "Kanto"


def test_get_area_by_region(client):
    response = client.get("/areas/Kanto")
    data = response.get_json()
    assert response.status_code == 200
    assert data["generation"] == 1
    assert "Pallet Town" in data["towns"]


def test_get_area_by_region_ignores_case(client):
    response = client.get("/areas/johto")
    assert response.status_code == 200
    assert response.get_json()["region"] == "Johto"


def test_get_area_not_found(client):
    response = client.get("/areas/Orre")
    assert response.status_code == 404
    assert "error" in response.get_json()
