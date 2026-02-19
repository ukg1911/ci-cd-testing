from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_calculation():
    response = client.get("/calculate?points=50")
    assert response.status_code == 200
    # This will fail because the backend has a type error and logic bug
    assert response.json()["final_score"] > 0