
from django.shortcuts import render
from .models import Song, Photo

def index(request):
    songs = Song.objects.all().order_by("id")
    photos = Photo.objects.all().order_by("id")
    return render(request, "index.html", {"songs": songs, "photos": photos})
