
from django.contrib import admin
from .models import Song, Artist, Genre


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')
    search_fields = ('name',)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'genre', 'duration')
    list_filter = ('artist', 'genre')
    search_fields = ('title', 'artist__name', 'genre__name')

    autocomplete_fields = ('artist', 'genre')
