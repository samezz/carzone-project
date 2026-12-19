# This is copied from carzone/urls.py

from django.urls import path
from . import views



urlpatterns = [
    
    #include the urls.py file of the pages app and create a view function in views.py for the home page
    path('', views.home, name='home'),
]