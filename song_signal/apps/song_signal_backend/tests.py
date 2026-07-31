from datetime import date
from decimal import Decimal

from django.test import TestCase

from .models import MusicCompany, Song


class SongModelTests(TestCase):
    def test_create_song(self) -> None:
        song = Song.objects.create(
            song_name="Night Drive",
            artist_name="Example Artist",
            label_master_owner="Example Label",
            daily_plays=1200,
            total_plays=50000,
            billboard_position=12,
            billboard_start_date=date(2026, 1, 15),
            date_pulled=date(2026, 7, 27),
        )

        self.assertEqual(Song.objects.count(), 1)
        self.assertEqual(song.song_name, "Night Drive")
        self.assertEqual(song.artist_name, "Example Artist")
        self.assertEqual(song.label_master_owner, "Example Label")
        self.assertEqual(song.daily_plays, 1200)
        self.assertEqual(song.total_plays, 50000)
        self.assertEqual(song.billboard_position, 12)
        self.assertEqual(song.billboard_start_date, date(2026, 1, 15))
        self.assertEqual(song.date_pulled, date(2026, 7, 27))

    def test_delete_song(self) -> None:
        song = Song.objects.create(
            song_name="Night Drive",
            artist_name="Example Artist",
            label_master_owner="Example Label",
            daily_plays=1200,
            total_plays=50000,
            billboard_position=12,
            billboard_start_date=date(2026, 1, 15),
            date_pulled=date(2026, 7, 27),
        )

        song.delete()

        self.assertEqual(Song.objects.count(), 0)
        self.assertFalse(Song.objects.filter(pk=song.pk).exists())


class MusicCompanyModelTests(TestCase):
    def test_create_music_company(self) -> None:
        company = MusicCompany.objects.create(
            company_name="Example Records",
            ticker="SPOT",
            open=Decimal("42.50"),
            high=Decimal("43.10"),
            low=Decimal("41.90"),
            close=Decimal("42.80"),
            volume=Decimal("1500000.00"),
        )

        self.assertEqual(MusicCompany.objects.count(), 1)
        self.assertEqual(company.company_name, "Example Records")
        self.assertEqual(company.ticker, "SPOT")
        self.assertEqual(company.open, Decimal("42.50"))
        self.assertEqual(company.high, Decimal("43.10"))
        self.assertEqual(company.low, Decimal("41.90"))
        self.assertEqual(company.close, Decimal("42.80"))
        self.assertEqual(company.volume, Decimal("1500000.00"))

    def test_delete_music_company(self) -> None:
        company = MusicCompany.objects.create(
            company_name="Example Records",
            ticker="SPOT",
            open=Decimal("42.50"),
            high=Decimal("43.10"),
            low=Decimal("41.90"),
            close=Decimal("42.80"),
            volume=Decimal("1500000.00"),
        )

        company.delete()

        self.assertEqual(MusicCompany.objects.count(), 0)
        self.assertFalse(MusicCompany.objects.filter(pk=company.pk).exists())
