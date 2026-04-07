import pytest
from httpx import ASGITransport, AsyncClient
from main import app

@pytest.mark.asyncio
async def test_read_cars():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.get("/cars/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.asyncio
async def test_create_car():
    car_data = {
        "brand": "Test",
        "model": "Model X",
        "year": 2025,
        "color": "Blue"
    }
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        response = await ac.post("/cars/", json=car_data)
    assert response.status_code == 200
    data = response.json()
    assert data["message"] == "Car created"
    assert "id" in data
