
from django.contrib import admin
from .models import Problem


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):

    list_display = (
        'learning_class',
        'problem_url',
    )

    list_filter = (
        'learning_class__module',
    )

    search_fields = (
        'problem_url',
        'learning_class__title',
    )
