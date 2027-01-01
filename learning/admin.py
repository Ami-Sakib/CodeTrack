
from django.contrib import admin
from .models import Module, Class, Lesson, LearningMaterial


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')


@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ('title', 'module', 'instructor')
    list_filter = ('module',)
    search_fields = ('title', 'description')

    fields = (
        'module',
        'title',
        'description',
        'instructor',
        'video_url',
    )


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'learning_class', 'order')
    list_filter = ('learning_class',)


@admin.register(LearningMaterial)
class LearningMaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'lesson', 'material_type')
    list_filter = ('material_type',)
