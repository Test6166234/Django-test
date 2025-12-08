from django.urls import path
from . import views

app_name = 'polls'

urlpatterns = [
    path('', views.index, name='index'),
    path('movies/', views.movies_list, name='movies_list'),
    path('movies/add/', views.add_movie, name='add_movie'),
    path('movies/<int:movie_id>/delete/', views.delete_movie, name='delete_movie'),
    path('movies/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('movies/<int:movie_id>/edit/', views.edit_movie, name='edit_movie'),
    path('change-banner/', views.change_banner, name='change_banner'),
]
