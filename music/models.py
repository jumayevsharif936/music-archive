
from django.db import models


class Artist(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name


class Genre(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Album(models.Model):
    title = models.CharField(max_length=200)

    artist = models.ForeignKey(
        Artist,
        on_delete=models.CASCADE,
        related_name='albums'
    )

    release_year = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title


class Song(models.Model):
    title = models.CharField(max_length=200)

    artist = models.ForeignKey(
        Artist,
        on_delete=models.CASCADE,
        related_name='songs',
        null=True
    )

    album = models.ForeignKey(
        Album,
        on_delete=models.SET_NULL,
        related_name='songs',
        null=True,
        blank=True
    )

    genre = models.ForeignKey(
        Genre,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    genres = models.ManyToManyField(
        Genre,
        blank=True,
        related_name='songs'
    )

    duration = models.IntegerField()

    # 11-hafta: Rasm yuklash
    image = models.ImageField(
        upload_to='songs/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.title
