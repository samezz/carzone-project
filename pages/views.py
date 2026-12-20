from django.shortcuts import render

from cars.models import Car

from .models import Team


def teams_context():
    return {'teams': Team.objects.all()}


def home(request):
    featured_cars = Car.objects.filter(is_featured=True).order_by('-created_date')
    if not featured_cars.exists():
        featured_cars = Car.objects.all().order_by('-created_date')[:6]
    latest_cars = Car.objects.all().order_by('-created_date')[:6]
    context = {
        **teams_context(),
        'featured_cars': featured_cars,
        'latest_cars': latest_cars,
    }
    return render(request, 'pages/home.html', context)


def about(request):
    return render(request, 'pages/about.html', teams_context())


def services(request):
    return render(request, 'pages/services.html')


def contact(request):
    return render(request, 'pages/contact.html')