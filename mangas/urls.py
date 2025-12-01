from django.urls import path
from .views import MangaListCreate

urlpatterns = [
    path('', MangaListCreate.as_view(), name='manga-list'),
]
