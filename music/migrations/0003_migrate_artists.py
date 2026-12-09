
from django.db import migrations


def migrate_artists(apps, schema_editor):
    Song = apps.get_model('music', 'Song')
    Artist = apps.get_model('music', 'Artist')

    for song in Song.objects.all():
        artist, created = Artist.objects.get_or_create(
            name=song.artist
        )


class Migration(migrations.Migration):

    dependencies = [
        ('music', '0002_artist'),
    ]

    operations = [
        migrations.RunPython(
            migrate_artists,
            migrations.RunPython.noop
        ),
    ]
