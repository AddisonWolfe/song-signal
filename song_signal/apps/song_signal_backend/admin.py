from django.contrib import admin

from .models import MusicCompany, Song

admin.site.register(Song)
admin.site.register(MusicCompany)
