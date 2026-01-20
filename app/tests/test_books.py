import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_create_book():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        response = await ac.post(
            "/books/",
            headers={"Authorization": "Bearer testtoken"},
            json={
                "title": "Test Book",
                "author": "Tester",
                "genre": "Tech",
                "year_published": 2024
            }
        )
        assert response.status_code == 200
