from django.contrib import admin
from .models import Movie, Comment

class MovieAdmin(admin.ModelAdmin):
    list_display = ["title", "genre", "rating"]
    search_fields = ["title", "genre"]
    list_filter = ["genre"]

class CommentAdmin(admin.ModelAdmin):
    list_display = ["nickname", "movie", "rating", "created_at"]
    search_fields = ["nickname", "text"]
    list_filter = ["rating", "created_at"]

admin.site.register(Movie, MovieAdmin)
admin.site.register(Comment, CommentAdmin)
