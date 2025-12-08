from django.shortcuts import render, redirect, get_object_or_404
from .models import Movie

# Главная страница
def index(request):
    movies = Movie.objects.all()[:6]
    banner = request.session.get('banner_image', '/static/polls/images/main_banner.jpg')
    return render(request, 'polls/index.html', {'movies': movies, 'banner': banner})

def delete_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    movie.delete()
    return redirect('polls:movies_list')



# Список всех фильмов
def movies_list(request):
    movies = Movie.objects.all()
    return render(request, 'polls/movies_list.html', {'movies': movies})

# Детальная страница фильма
def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    return render(request, 'polls/detail.html', {'movie': movie})

# Добавление фильма
def add_movie(request):
    error = None
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        genre = request.POST.get('genre', '').strip()
        description = request.POST.get('description', '').strip()
        poster = request.POST.get('poster', '').strip()
        trailer = request.POST.get('trailer', '').strip()
        movie_link = request.POST.get('movie_link', '').strip()

        if not title or not poster or not trailer or not movie_link:
            error = "Название, постер, трейлер и ссылка на фильм обязательны."
        else:
            Movie.objects.create(
                title=title,
                genre=genre,
                description=description,
                poster=poster,
                trailer=trailer,
                movie_link=movie_link
            )
            return redirect('polls:movies_list')

    return render(request, 'polls/add_movie.html', {'error': error})

# Редактирование фильма
def edit_movie(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    error = None
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        genre = request.POST.get('genre', '').strip()
        description = request.POST.get('description', '').strip()
        poster = request.POST.get('poster', '').strip()
        trailer = request.POST.get('trailer', '').strip()
        movie_link = request.POST.get('movie_link', '').strip()
        rating = request.POST.get('rating')

        if not title or not poster or not trailer or not movie_link:
            error = "Название, постер, трейлер и ссылка на фильм обязательны."
        else:
            movie.title = title
            movie.genre = genre
            movie.description = description
            movie.poster = poster
            movie.trailer = trailer
            movie.movie_link = movie_link
            if rating:
                try:
                    movie.rating = float(rating)
                except ValueError:
                    pass
            movie.save()
            return redirect('polls:movie_detail', movie_id=movie.id)

    return render(request, 'polls/edit_movie.html', {'movie': movie, 'error': error})

# Смена баннера
def change_banner(request):
    if request.method == 'POST':
        banner_url = request.POST.get('banner_image', '').strip()
        if banner_url:
            request.session['banner_image'] = banner_url
        return redirect('polls:index')
    return render(request, 'polls/change_banner.html')
