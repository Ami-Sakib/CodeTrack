from django.contrib import admin
from .models import Module, Class, Lesson, LearningMaterial


admin.site.register(Module)
admin.site.register(Class)
admin.site.register(Lesson)
admin.site.register(LearningMaterial)