from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_date

from apps.song_signal_backend.services import music_companies as music_companies_service


class Command(BaseCommand):
    help = (
        "Fetch music company data from the external API and save MusicCompany records."
    )

    def add_arguments(self, parser) -> None:
        parser.add_argument("ticker", type=str, help="Stock ticker symbol, e.g. WMG")
        parser.add_argument(
            "date",
            type=str,
            help="Trading date as YYYY-MM-DD, e.g. 2026-07-27",
        )

    def handle(self, *args, **options) -> None:
        target_date = parse_date(options["date"])
        if target_date is None:
            self.stderr.write(self.style.ERROR("Invalid date. Use YYYY-MM-DD."))
            return

        company = music_companies_service.sync_music_companies(
            options["ticker"],
            target_date,
        )
        if company is None:
            self.stderr.write(self.style.ERROR("No data saved for that ticker/date."))
            return

        self.stdout.write(self.style.SUCCESS(f"Saved {company}."))
