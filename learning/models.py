
from django.db import models
from django.conf import settings


class Module(models.Model):

    class ModuleType(models.TextChoices):
        BASIC = 'BASIC', 'Basic'
        STL = 'STL', 'STL'
        ALGORITHMS_DS = 'ALGORITHMS_DS', 'Basic Algorithms and DS'

    name = models.CharField(
        max_length=50,
        choices=ModuleType.choices,
        unique=True
    )

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.get_name_display()


class Class(models.Model):

    module = models.ForeignKey(
        Module,
        on_delete=models.CASCADE,
        related_name='classes'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    instructor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='created_classes'
    )

    video_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title


class Lesson(models.Model):

    learning_class = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name='lessons'
    )

    title = models.CharField(max_length=200)

    content = models.TextField()

    order = models.PositiveIntegerField(default=1)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class LearningMaterial(models.Model):

    class MaterialType(models.TextChoices):
        PDF = 'PDF', 'PDF'
        NOTES = 'NOTES', 'Notes'
        LINK = 'LINK', 'External Link'

    lesson = models.ForeignKey(
        Lesson,
        on_delete=models.CASCADE,
        related_name='materials'
    )

    title = models.CharField(max_length=200)

    material_type = models.CharField(
        max_length=10,
        choices=MaterialType.choices
    )

    notes_content = models.TextField(blank=True)

    file = models.FileField(
        upload_to='learning/materials/',
        blank=True,
        null=True
    )

    external_url = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
