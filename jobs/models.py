from django.db import models
from django.contrib.auth.models import User


class Job(models.Model):

    STATUS_CHOICES = (
        ('open', 'Open'),
        ('active', 'Active'),
        ('completed', 'Completed'),
    )

    client = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    budget = models.IntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='open'
    )

    def __str__(self):
        return self.title