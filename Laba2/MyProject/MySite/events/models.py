from django.db import models


class Event(models.Model):
    name = models.CharField(max_length=150)
    date = models.DateField()
    location = models.CharField(max_length=200)
    max_participants = models.IntegerField()
    is_active = models.BooleanField(default=True)
    organizer = models.CharField(max_length=100)

    def __str__(self):
        return self.name