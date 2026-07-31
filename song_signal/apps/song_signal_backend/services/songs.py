"""Fetch and persist Song records."""

import datetime
from apps.song_signal_backend.clients import songs as songs_client
from apps.song_signal_backend.models import Song

def sync_songs(date: str | None = None) -> int | None:
    """Pull Billboard Hot 100 data and save Song models.

    Args:
        date: Optional chart date as YYYY-MM-DD. If omitted, fetches the
            latest chart.

    Returns:
        The number of Song rows created, or None if the chart could not
        be fetched.
    """
    payload = songs_client.fetch_billboard_hot_100(date=date)
    if not payload:
        return None  # fetch failed or chart was empty

    songs = []
    today = datetime.date.today()
    if date == None: date = payload.date
    for entry in payload.entries:
        songs.append(
            Song.objects.update_or_create(
                song_name=entry.title,
                artist_name=entry.artist,
                chart_date = date,
                defaults={
                    "weeks_on_chart":entry.weeks,
                    "peak_rank":entry.peakPos,
                    "current_rank":entry.rank,
                    "date_pulled":today,
                }
            )
        )
    
    return len(songs)  # count of songs loaded into the database

