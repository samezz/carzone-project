from django.shortcuts import get_object_or_404, redirect

from cars.models import Car

from .services import process_car_inquiry


def inquiry(request):
    """Legacy URL: accept POST and send the user back to the car page."""
    if request.method != 'POST':
        return redirect('cars')

    car_pk = request.POST.get('car_id') or request.POST.get('car')
    car = get_object_or_404(Car, pk=car_pk)
    response, _form = process_car_inquiry(request, car)
    if response is not None:
        return response
    return redirect('car_details', pk=car.pk)
