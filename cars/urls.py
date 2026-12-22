from django.urls import path
from django.views.generic import RedirectView

from . import views

urlpatterns = [
    path('cars/', views.cars, name='cars'),
    path('cars/search/', views.search, name='search'),
    path('cars/<int:pk>/', views.car_details, name='car_details'),
    path(
        'search/',
        RedirectView.as_view(pattern_name='search', permanent=False),
    ),
] 