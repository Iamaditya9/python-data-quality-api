from fastapi.testclient import TestClient
from app import app
client=TestClient(app)
def test_health():
    response=client.get("/health")
    assert response.status_code==200
    assert response.json()["status"]=="ok"
def test_validate():
    response=client.post("/validate",json={"name":"Alex","email":"alex@example.com","score":88})
    assert response.status_code==200
    assert response.json()["valid"] is True
