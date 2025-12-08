from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=100)
    genre = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    poster = models.URLField(blank=True)
    trailer = models.URLField(blank=True)
    movie_link = models.URLField(blank=True)
    rating = models.FloatField(default=0)

    def __str__(self):
        return self.title


class Comment(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='comments')
    nickname = models.CharField(max_length=50)
    text = models.TextField(blank=True)
    rating = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nickname} - {self.movie.title}"
