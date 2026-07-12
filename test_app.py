import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_get_superpowers(client):
    response = client.get("/superpowers")
    assert response.status_code == 200
    data = response.get_json()
    assert "superpowers" in data
    assert len(data["superpowers"]) == 5


def test_get_superpower_by_id(client):
    response = client.get("/superpowers/1")
    assert response.status_code == 200
    data = response.get_json()
    assert data["id"] == 1
    assert data["name"] == "flight"


def test_get_superpower_not_found(client):
    response = client.get("/superpowers/999")
    assert response.status_code == 404
    data = response.get_json()
    assert "error" in data
