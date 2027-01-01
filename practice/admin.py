
from django.contrib import admin
from .models import Problem


@admin.register(Problem)
class ProblemAdmin(admin.ModelAdmin):

    list_display = (
        'learning_class',
        'problem_url',
        'problem_type',
    )

    list_filter = (
        'learning_class__module',
        'problem_type',
    )

    search_fields = (
        'problem_url',
        'learning_class__title',
    )
