import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()

def test_get_inventory(client):
    response = client.get("/inventory")
    assert response.status_code == 200

def test_add_item_invalid(client):
    response = client.post("/inventory", json={"barcode": "000"})
    assert response.status_code == 404