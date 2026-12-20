from django.shortcuts import render

from .models import Team


def teams_context():
    return {'teams': Team.objects.all()}


def home(request):
    return render(request, 'pages/home.html', teams_context())


def about(request):
    return render(request, 'pages/about.html', teams_context())


def services(request):
    return render(request, 'pages/services.html')


def contact(request):
    return render(request, 'pages/contact.html')


def cars(request):
    return render(request, 'pages/cars.html')