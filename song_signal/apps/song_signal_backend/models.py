from django.db import models


class Song(models.Model):
    song_name = models.CharField(max_length=40)
    artist_name = models.CharField(max_length=40)
    weeks_on_chart = models.IntegerField()
    peak_rank = models.IntegerField()
    current_rank = models.IntegerField()
    date_pulled = models.DateField()
    chart_date = models.DateField()
    
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['song_name', 'artist_name', 'chart_date'], name='unique_song_constraint')
        ]

    def __str__(self) -> str:
        return f"{self.song_name} — {self.artist_name}"


class MusicCompany(models.Model):
    company_name = models.CharField(max_length=40)
    ticker = models.CharField(max_length=10)
    open = models.DecimalField(max_digits=12, decimal_places=2)
    high = models.DecimalField(max_digits=12, decimal_places=2)
    low = models.DecimalField(max_digits=12, decimal_places=2)
    close = models.DecimalField(max_digits=12, decimal_places=2)
    volume = models.DecimalField(max_digits=12, decimal_places=2)
    stats_date = models.DateField()
    date_pulled = models.DateField()

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['ticker', 'stats_date'], name='unique_stock_constraint')
        ]

    def __str__(self) -> str:
        return self.company_name
