from django.db import models
from django.contrib.auth.models import User
from jobs.models import Job


class Bid(models.Model):

    BID_STATUS = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    freelancer = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    amount = models.IntegerField()

    proposal = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=BID_STATUS,
        default='pending'
    )
    
    completed_file = models.FileField(
        upload_to='completed_works/',
        null=True,
        blank=True
    )

    def __str__(self):
        return self.freelancer.username