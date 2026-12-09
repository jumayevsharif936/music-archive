
from django.urls import path
from . import views
from rest_framework.routers import DefaultRouter
from .views import SongViewSet
from django.urls import include

urlpatterns = [
    path('', views.song_list, name='home'),
    path('songs/', views.song_list, name='song_list'),
    path('songs/<int:id>/', views.song_detail, name='song_detail'),
    path('add-song/', views.add_song, name='add_song'),
    path('edit-song/<int:id>/', views.edit_song, name='edit_song'),
    path('delete-song/<int:id>/', views.delete_song, name='delete_song'),

    path('register/', views.register, name='register'),
]
router = DefaultRouter()

router.register('music', SongViewSet, basename='music')

urlpatterns += [
    path('api/', include(router.urls)),
]
