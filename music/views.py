


from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView

from .models import Song
from .forms import SongForm


@login_required
def song_list(request):
    songs = Song.objects.select_related(
        'artist', 'genre'
    ).prefetch_related('genres').all()

    return render(
        request,
        'music/song_list.html',
        {'songs': songs}
    )


class SongListView(ListView):
    model = Song
    template_name = 'music/song_list.html'
    context_object_name = 'songs'

    def get_queryset(self):
        return Song.objects.select_related(
            'artist', 'genre'
        ).prefetch_related('genres')


def song_detail(request, id):
    song = get_object_or_404(
        Song.objects.select_related(
            'artist', 'genre', 'album'
        ).prefetch_related('genres'),
        id=id
    )

    return render(request, 'music/song_detail.html', {
        'song': song
    })


@login_required
def add_song(request):
    if request.method == 'POST':
        form = SongForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()
            return redirect('song_list')
    else:
        form = SongForm()

    return render(request, 'music/add_song.html', {
        'form': form
    })


@login_required
def edit_song(request, id):
    song = get_object_or_404(
        Song.objects.prefetch_related('genres'),
        id=id
    )

    if request.method == 'POST':
        form = SongForm(
            request.POST,
            request.FILES,
            instance=song
        )

        if form.is_valid():
            form.save()
            return redirect('song_list')
    else:
        form = SongForm(instance=song)

    return render(request, 'music/edit_song.html', {
        'form': form,
        'song': song
    })


@login_required
def delete_song(request, id):
    song = get_object_or_404(Song, id=id)

    if request.method == 'POST':
        song.delete()
        return redirect('song_list')

    return render(request, 'music/delete_song.html', {
        'song': song
    })


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'music/register.html', {
        'form': form
    })


from rest_framework import viewsets
from .serializers import SongSerializer


class SongViewSet(viewsets.ModelViewSet):
    queryset = Song.objects.all()
    serializer_class = SongSerializer
