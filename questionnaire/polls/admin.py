from .models import Choices, Question
from django.contrib import admin


class ChoiceInline(admin.TabularInline):
    model = Choices
    extra = 3

class ChoiceAdmin(admin.ModelAdmin):
    class ChoiceAdmin(admin.ModelAdmin):
        list_display = ('question_text', 'Choice_text')

admin.site.register(Choices,ChoiceAdmin)




class QuestionAdmin(admin.ModelAdmin):
    list_display = ["question_text", "pub_date", "was_published_recently"]
    list_filter = ["pub_date"]
    search_fields = ["question_text"]
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]

inlines = [ChoiceInline]

admin.site.register(Question, QuestionAdmin)
