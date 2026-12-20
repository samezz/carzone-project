
from django.urls import path
from . import views

urlpatterns = [
    path('cars/', views.cars, name='cars'),
    path('cars/<int:pk>/', views.car_details, name='car_details'),
   

 
] 