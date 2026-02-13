from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_item():
    response = client.post("/items", json={
        "name": "apple",
        "quantity": 5,
        "price": 2.0
    })
    assert response.status_code == 200
