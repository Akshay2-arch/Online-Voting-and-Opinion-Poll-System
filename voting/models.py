from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User

#create the election model
class Election(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    start_date = models.DateTimeField()

    end_date = models.DateTimeField()

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='created_elections'
    )

    is_active = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

#create the candidate model
class Candidate(models.Model):

    election = models.ForeignKey(
        Election,
        on_delete=models.CASCADE,
        related_name='candidates'
    )

    name = models.CharField(max_length=100)

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name  