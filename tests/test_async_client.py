import pytest
from unittest.mock import AsyncMock, patch
from app.api_client import fetch_status

@pytest.mark.asyncio
@patch("app.api_client.httpx.AsyncClient.get", new_callable=AsyncMock)
async def test_fetch_status(mock_get):
    mock_get.return_value.status_code = 200
    code = await fetch_status()
    assert code == 200
