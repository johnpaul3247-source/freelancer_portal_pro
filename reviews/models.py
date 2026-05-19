from django.db import models
from django.contrib.auth.models import User
from jobs.models import Job


class Review(models.Model):

    freelancer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    client = models.ForeignKey(
        User,
        related_name='client_reviews',
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    rating = models.IntegerField()

    comment = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.freelancer.username