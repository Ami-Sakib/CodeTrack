
from django.db import models
from learning.models import Class


class Problem(models.Model):

    class ProblemType(models.TextChoices):
        DISCUSSED = 'DISCUSSED', 'Discussed Problem'
        MORE_PRACTICE = 'MORE_PRACTICE', 'More Practice Problem'

    learning_class = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name='problems'
    )

    problem_url = models.URLField()

    problem_type = models.CharField(
        max_length=20,
        choices=ProblemType.choices,
        default=ProblemType.MORE_PRACTICE
    )

    def __str__(self):
        return self.problem_url
