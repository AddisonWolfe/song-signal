from django.core.management.base import BaseCommand

from apps.song_signal_backend.services import songs as songs_service


class Command(BaseCommand):
    help = "Fetch song data from the external API and save Song records."

    def handle(self, *args, **options) -> None:
        songs_service.sync_songs()
        self.stdout.write(self.style.SUCCESS("Song sync complete."))
        