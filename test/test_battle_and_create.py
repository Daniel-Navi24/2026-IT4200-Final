def test_battle_picks_higher_total(client):
    data = client.get("/battle?first=25&second=150").get_json()
    assert data["winner"] == "Mewtwo"
    assert data["first"]["name"] == "Pikachu"


def test_battle_tie(client):
    data = client.get("/battle?first=7&second=7").get_json()
    assert data["winner"] == "Tie"


def test_battle_missing_params(client):
    assert client.get("/battle?first=1").status_code == 400


def test_battle_unknown_pokemon(client):
    assert client.get("/battle?first=1&second=999").status_code == 404


def test_create_pokemon(client):
    new_pokemon = {
        "id": 54,
        "name": "Psyduck",
        "types": ["Water"],
        "hp": 50,
        "attack": 52,
        "defense": 48,
        "speed": 55,
    }
    response = client.post("/pokemon", json=new_pokemon)
    assert response.status_code == 201
    assert response.get_json()["evolves_to"] is None
    assert client.get("/pokemon/54").get_json()["name"] == "Psyduck"


def test_create_pokemon_missing_fields(client):
    response = client.post("/pokemon", json={"id": 54, "name": "Psyduck"})
    assert response.status_code == 400
    assert "types" in response.get_json()["missing"]


def test_create_pokemon_duplicate_id(client):
    response = client.post("/pokemon", json={
        "id": 25, "name": "Pikachu", "types": ["Electric"],
        "hp": 35, "attack": 55, "defense": 40, "speed": 90,
    })
    assert response.status_code == 409


def test_create_pokemon_requires_json(client):
    response = client.post("/pokemon", data="not json")
    assert response.status_code == 400
