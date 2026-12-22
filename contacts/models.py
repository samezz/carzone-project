from datetime import datetime

from django.conf import settings
from django.db import models


class Contact(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    car = models.ForeignKey('cars.Car', on_delete=models.CASCADE)
    customer_need = models.CharField(max_length=100)
    car_title = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    phone = models.CharField(max_length=100, blank=True)
    message = models.TextField(blank=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    created_date = models.DateTimeField(default=datetime.now, blank=True)

    def __str__(self):
        return self.email

    def save(self, *args, **kwargs):
        if self.car_id:
            self.car_title = self.car.title
        super().save(*args, **kwargs)