"""Fetch and persist MusicCompany records."""

from datetime import date
from decimal import Decimal

from apps.song_signal_backend.clients import music_companies as music_companies_client
from apps.song_signal_backend.models import MusicCompany
import yfinance as yf

def get_company_name(ticker) -> str:
    name = yf.Ticker(ticker).info.get('longName')
    if name == None:
        return f"{ticker}"
    return name[:40]

def sync_music_companies(music_company_ticker: str, target_date: date) -> int | None:
    """Pull Alpha Vantage daily data and save a MusicCompany model.

    Args:
        music_company_ticker: Stock ticker symbol, e.g. "SPOT".
        target_date: Trading day to load from the daily time series.

    Returns:
        1 if a MusicCompany row was created, or None if the API response
        was missing or had no data for target_date.
    """
    payload = music_companies_client.fetch_music_company(music_company_ticker)
    if not payload:
        return None  # API request failed or returned no body

    time_series = payload.get("Time Series (Daily)")
    if not time_series:
        return None  # unexpected payload shape

    date_key = target_date.strftime("%Y-%m-%d")
    target_data = time_series.get(date_key)
    if not target_data:
        return None  # no bars for that trading date

    today = date.today()
    MusicCompany.objects.update_or_create(
        ticker = music_company_ticker,
        stats_date = date_key,
        defaults={
            "company_name":get_company_name(music_company_ticker),
            "open":Decimal(target_data["1. open"]),
            "high":Decimal(target_data["2. high"]),
            "low":Decimal(target_data["3. low"]),
            "close":Decimal(target_data["4. close"]),
            "volume":Decimal(target_data["5. volume"]),
            "date_pulled": today
        }
    )
    return 1  # one company row loaded into the database
