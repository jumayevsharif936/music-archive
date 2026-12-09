
from django.db import migrations, models
import django.db.models.deletion


def connect_artists(apps, schema_editor):
    Song = apps.get_model('music', 'Song')
    Artist = apps.get_model('music', 'Artist')

    for song in Song.objects.all():
        artist, created = Artist.objects.get_or_create(
            name=song.artist
        )

        song.artist_new = artist
        song.save(update_fields=['artist_new'])


class Migration(migrations.Migration):

    dependencies = [
        ('music', '0003_migrate_artists'),
    ]

    operations = [
        migrations.AddField(
            model_name='song',
            name='artist_new',
            field=models.ForeignKey(
                to='music.artist',
                on_delete=django.db.models.deletion.CASCADE,
                related_name='songs',
                null=True,
            ),
        ),

        migrations.RunPython(
            connect_artists,
            migrations.RunPython.noop,
        ),

        migrations.RemoveField(
            model_name='song',
            name='artist',
        ),

        migrations.RenameField(
            model_name='song',
            old_name='artist_new',
            new_name='artist',
        ),
    ]
