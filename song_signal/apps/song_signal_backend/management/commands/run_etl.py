from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_date

from apps.song_signal_backend.services import pipeline as pipeline_service


class Command(BaseCommand):
    help = (
        "Run the full ETL pipeline: sync Billboard songs, then sync every "
        "ticker in COMPANY_TICKERS for a given trading date."
    )

    def add_arguments(self, parser) -> None:
        parser.add_argument(
            "stats_date",
            type=str,
            help="Trading date for company OHLC as YYYY-MM-DD, e.g. 2026-07-30",
        )
        parser.add_argument(
            "--chart-date",
            type=str,
            default=None,
            help="Optional Billboard chart date as YYYY-MM-DD (default: latest)",
        )

    def handle(self, *args, **options) -> None:
        stats_date = parse_date(options["stats_date"])
        if stats_date is None:
            self.stderr.write(self.style.ERROR("Invalid stats_date. Use YYYY-MM-DD."))
            return

        chart_date = options["chart_date"]
        if chart_date is not None and parse_date(chart_date) is None:
            self.stderr.write(self.style.ERROR("Invalid --chart-date. Use YYYY-MM-DD."))
            return

        results = pipeline_service.run_etl(
            stats_date=stats_date,
            chart_date=chart_date,
        )

        songs_count = results.pop("songs")
        if songs_count is None:
            self.stderr.write(self.style.ERROR("Song sync failed."))
        else:
            self.stdout.write(self.style.SUCCESS(f"Songs synced: {songs_count} rows."))

        for ticker, count in results.items():
            if count is None:
                self.stderr.write(self.style.ERROR(f"{ticker}: no data saved."))
            else:
                self.stdout.write(self.style.SUCCESS(f"{ticker}: saved."))

        self.stdout.write(self.style.SUCCESS("ETL pipeline complete."))
