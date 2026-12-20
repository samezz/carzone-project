from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import Car


def cars(request):
    car_list = Car.objects.all().order_by('-created_date', '-id')
    query = request.GET.get('q', '').strip()
    if query:
        car_list = car_list.filter(
            Q(title__icontains=query)
            | Q(model__icontains=query)
            | Q(body_style__icontains=query)
            | Q(city__icontains=query)
        )
    paginator = Paginator(car_list, 4)
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'cars': page_obj,
        'page_obj': page_obj,
    }
    return render(request, 'cars/cars.html', context)


def car_details(request, pk):
    car = get_object_or_404(Car, pk=pk)
    features = car.features or []
    feature_columns = [[], [], []]
    for index, feature in enumerate(features):
        feature_columns[index % 3].append(feature)
    return render(
        request,
        'cars/car_details.html',
        {
            'car': car,
            'feature_columns': feature_columns,
        },
    )