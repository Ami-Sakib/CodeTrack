
from django.db import models
from learning.models import Class


class Problem(models.Model):

    learning_class = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name='problems'
    )

    problem_url = models.URLField()

    def __str__(self):
        return self.problem_url
