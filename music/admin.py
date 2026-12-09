

from django.contrib import admin
from .models import Song, Artist, Genre, Album


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('name', 'country')
    search_fields = ('name',)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Album)
class AlbumAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'release_year')
    list_filter = ('artist', 'release_year')
    search_fields = ('title', 'artist__name')
    autocomplete_fields = ('artist',)


@admin.register(Song)
class SongAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'album', 'genre', 'duration')
    list_filter = ('artist', 'album', 'genre')
    search_fields = ('title', 'artist__name', 'genre__name', 'album__title')

    autocomplete_fields = ('artist', 'genre', 'album')
