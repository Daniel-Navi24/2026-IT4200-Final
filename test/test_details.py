def test_evolution_chain_from_first_stage(client):
    data = client.get("/pokemon/4/evolution").get_json()
    assert data["chain"] == ["Charmander", "Charmeleon", "Charizard"]


def test_evolution_chain_from_middle_stage(client):
    data = client.get("/pokemon/8/evolution").get_json()
    assert data["chain"] == ["Wartortle", "Blastoise"]


def test_evolution_chain_for_final_stage(client):
    data = client.get("/pokemon/150/evolution").get_json()
    assert data["chain"] == ["Mewtwo"]


def test_evolution_not_found(client):
    assert client.get("/pokemon/999/evolution").status_code == 404


def test_stats_total(client):
    data = client.get("/pokemon/143/stats").get_json()
    assert data["name"] == "Snorlax"
    assert data["total"] == 160 + 110 + 65 + 30


def test_stats_not_found(client):
    assert client.get("/pokemon/999/stats").status_code == 404


def test_types_are_sorted_and_unique(client):
    data = client.get("/types").get_json()
    assert data["types"] == sorted(set(data["types"]))
    assert data["count"] == len(data["types"])
    assert "Poison" in data["types"]
    assert "Flying" in data["types"]


def test_random_returns_known_pokemon(client):
    ids = [p["id"] for p in client.get("/pokemon").get_json()["pokemon"]]
    data = client.get("/random").get_json()
    assert data["id"] in ids
