
from django.test import TestCase
from .models import Song, Photo

class ModelSmokeTests(TestCase):
    def test_create_song_and_photo(self):
        Song.objects.create(title="Demo", artist="You")
        Photo.objects.create(caption="Cover", url="http://example.com/cover.png")
        self.assertEqual(Song.objects.count(), 1)
        self.assertEqual(Photo.objects.count(), 1)
