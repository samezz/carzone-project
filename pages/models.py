from typing import TYPE_CHECKING

from django.db import models

if TYPE_CHECKING:
    from django.db.models.manager import Manager


# Create your models here.


# teams model: it is a model for the teams section of the website.
class Team(models.Model):
    if TYPE_CHECKING:
        objects: Manager
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    designation = models.CharField(max_length=255) # like: CEO, CTO, etc.
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/') # photos/2026/12/20/
    facebook_link = models.URLField(max_length=255) # like: https://www.facebook.com/
    twitter_link = models.URLField(max_length=255) # like: https://www.twitter.com/
    google_plus_link = models.URLField(max_length=255) # like: https://www.google.com/
    created_date = models.DateTimeField(auto_now_add=True) # auto_now_add=True means that the field will be automatically set to the current date and time when the object is created.
    updated_date = models.DateTimeField(auto_now=True) # auto_now=True means that the field will be automatically set to the current date and time when the object is updated.

    # __str__ method is a special method in Python, for readability, that is used to return a string representation of the object e.g. 
    # instead of showing the object id, "team object(1)", it will show the first and last name of the team member.
    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"



