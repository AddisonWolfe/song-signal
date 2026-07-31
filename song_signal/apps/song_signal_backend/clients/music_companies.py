"""Client for music company / market data providers."""

from typing import Any

import requests
from django.conf import settings


def fetch_music_company(music_company_ticker: str) -> dict[str, Any] | None:
    """Call Alpha Vantage and return daily time series JSON for a ticker."""
    response = requests.get(
        "https://www.alphavantage.co/query",
        params={
            "function": "TIME_SERIES_DAILY",
            "symbol": music_company_ticker,
            "apikey": settings.ALPHA_VANTAGE_API_KEY,
        },
        timeout=30,
    )
    if not response.ok:
        return None
    return response.json()
