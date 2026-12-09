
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


class Song(models.Model):
    title = models.CharField(max_length=200)

    artist = models.ForeignKey(
        Artist,
        on_delete=models.CASCADE,
        related_name='songs',
        null=True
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

