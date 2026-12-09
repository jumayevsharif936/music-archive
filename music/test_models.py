
import pytest

from .models import Song, Artist


@pytest.mark.django_db
def test_song_creation():

    artist = Artist.objects.create(
        name="Test Artist",
        country="Uzbekistan"
    )

    song = Song.objects.create(
        title="Test Song",
        artist=artist,
        duration=180
    )

    assert song.title == "Test Song"
    assert song.artist.name == "Test Artist"
    assert song.duration == 180
