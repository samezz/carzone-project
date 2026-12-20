# This is copied from carzone/urls.py

from django.urls import path
from . import views




urlpatterns = [
    
    #include the urls.py file of the pages app and create a view function in views.py for the home, about, cars, contact pages
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('cars/', views.cars, name='cars'),
    path('contact/', views.contact, name='contact'),


]