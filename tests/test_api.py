from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/healthz").status_code == 200
    assert client.get("/readyz").status_code == 200


def test_enqueue_sets_correlation_id():
    res = client.post("/jobs", json={"payload": "hello"})
    assert res.status_code == 200
    body = res.json()
    assert body["job_id"]
    assert body["correlation_id"]
    assert body["status"] == "pending"
