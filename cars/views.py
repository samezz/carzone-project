from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render

from contacts.forms import InquiryForm
from contacts.services import inquiry_already_sent, process_car_inquiry

from .models import Car
from .search_helpers import (
    filter_choices,
    filtered_car_list,
    pagination_query_string,
)


def cars(request):
    car_list, query = filtered_car_list(request)
    paginator = Paginator(car_list, 4)
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'cars': page_obj,
        'page_obj': page_obj,
        'query': query,
        **filter_choices(),
    }
    return render(request, 'cars/cars.html', context)


def search(request):
    car_list, query = filtered_car_list(request)
    paginator = Paginator(car_list, 6)
    page_obj = paginator.get_page(request.GET.get('page'))
    context = {
        'cars': page_obj,
        'page_obj': page_obj,
        'query': query,
        'query_string': pagination_query_string(request),
        'selected_model': request.GET.get('select-model', '').strip(),
        'selected_body_style': request.GET.get('select-body-style', '').strip(),
        'selected_city': request.GET.get('select-city', '').strip(),
        'selected_year': request.GET.get('select-year', '').strip(),
        'selected_fuel': request.GET.get('select-fuel', '').strip(),
        'selected_transmission': request.GET.get('transmission', '').strip(),
        **filter_choices(),
    }
    return render(request, 'cars/search.html', context)


def _inquiry_initial(request):
    if not request.user.is_authenticated:
        return {}
    return {
        'first_name': request.user.first_name,
        'last_name': request.user.last_name,
        'email': request.user.email,
    }


def car_details(request, pk):
    car = get_object_or_404(Car, pk=pk)
    features = car.features or []
    feature_columns = [[], [], []]
    for index, feature in enumerate(features):
        feature_columns[index % 3].append(feature)

    inquiry_form = InquiryForm(initial=_inquiry_initial(request))
    open_inquiry_modal = False
    if request.method == 'POST':
        response, inquiry_form = process_car_inquiry(request, car)
        if response is not None:
            return response
        open_inquiry_modal = True

    return render(
        request,
        'cars/car_details.html',
        {
            'car': car,
            'feature_columns': feature_columns,
            'inquiry_form': inquiry_form,
            'open_inquiry_modal': open_inquiry_modal,
            'inquiry_already_sent': inquiry_already_sent(request, car),
        },
    )