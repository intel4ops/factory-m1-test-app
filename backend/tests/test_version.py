from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_version_returns_exact_contract() -> None:
    response = client.get("/version")

    assert response.status_code == 200
    assert response.json() == {
        "service": "factory-m1-test-app",
        "version": "0.1.0",
        "environment": "test",
    }
