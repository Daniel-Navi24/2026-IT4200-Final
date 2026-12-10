from app import app

def test_top_pokemon_status():
    client = app.test_client()
    response = client.get('/pokemon/top')
    assert response.status_code == 200

def test_top_pokemon_returns_5():
    client = app.test_client()
    response = client.get('/pokemon/top')
    data = response.get_json()
    assert len(data) == 5
