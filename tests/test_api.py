import pytest

@pytest.mark.anyio
async def test_health(client):
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "healthy"

@pytest.mark.anyio
async def test_create_learner(client):
    resp = await client.post("/api/v1/learners/", json={
        "name": "Test Student",
        "email": "test@example.com",
    })
    assert resp.status_code == 200
    data = resp.json()
    assert data["name"] == "Test Student"
    assert data["id"] is not None

@pytest.mark.anyio
async def test_get_learner_not_found(client):
    resp = await client.get("/api/v1/learners/nonexistent")
    assert resp.status_code == 404
