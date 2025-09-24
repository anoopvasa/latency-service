import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
from app.data_models import EchoIn, EchoOut  

@pytest.mark.asyncio
async def test_health():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://localhost:8000") as ac:
        res = await ac.get("/health")
        assert res.status_code == 200
        assert res.json() == {"status": "OK"}

@pytest.mark.asyncio
async def test_echo():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://localhost:8000") as ac:
        res = await ac.post("/echo", json={"message":"Hello anoop from tests"})
        assert res.status_code == 200
        assert res.json() == {"echoed":"Hello anoop from tests"}

