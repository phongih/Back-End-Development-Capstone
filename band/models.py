
from django.db import models

class Song(models.Model):
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=200, blank=True)
    album = models.CharField(max_length=200, blank=True)
    year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.title

class Photo(models.Model):
    caption = models.CharField(max_length=200, blank=True)
    url = models.URLField()
    taken_at = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.caption or self.url
