from django.db import models
from django.contrib.auth.models import User

class Device(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    power = models.FloatField()
    standby_power = models.FloatField(default=0)
    is_on = models.BooleanField(default=False)

    def __str__(self):
        return self.name
