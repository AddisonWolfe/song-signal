"""Orchestrate full ETL runs across songs and music companies."""

from datetime import date

from django.conf import settings

from apps.song_signal_backend.services import music_companies as music_companies_service
from apps.song_signal_backend.services import songs as songs_service


def run_etl(
    stats_date: date,
    chart_date: str | None = None,
) -> dict[str, int | None]:
    """Run song sync, then sync every ticker in settings.COMPANY_TICKERS.

    Args:
        stats_date: Trading day to load for each music company.
        chart_date: Optional Billboard chart date (YYYY-MM-DD). If omitted,
            the latest chart is used.

    Returns:
        A summary dict with song count and per-ticker company results
        (1 on success, None on failure).
    """
    results: dict[str, int | None] = {
        "songs": songs_service.sync_songs(date=chart_date),
    }

    for ticker in settings.COMPANY_TICKERS:
        results[ticker] = music_companies_service.sync_music_companies(
            ticker,
            stats_date,
        )

    return results
