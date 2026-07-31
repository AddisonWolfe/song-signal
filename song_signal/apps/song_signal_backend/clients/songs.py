"""Client for song / chart data providers."""

import billboard
import requests


def fetch_billboard_hot_100(
    date: str | None = None,
) -> billboard.ChartData | None:
    """Fetch the Billboard Hot 100 chart and return raw chart data."""
    try:
        chart = billboard.ChartData("hot-100", date=date, timeout=30)
    except (
        billboard.BillboardNotFoundException,
        billboard.BillboardParseException,
        requests.RequestException,
    ):
        return None

    if not chart:
        return None
    return chart
