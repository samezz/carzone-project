from django.db.models import Max, Q

from .models import Car

SEARCH_FILTER_KEYS = (
    'q',
    'select-model',
    'select-body-style',
    'select-city',
    'select-year',
    'select-fuel',
    'transmission',
    'min_price',
    'max_price',
)


def distinct_values(field_name):
    return list(
        Car.objects.order_by(field_name)
        .values_list(field_name, flat=True)
        .distinct()
    )


def filter_choices():
    return {
        'model_choices': distinct_values('model'),
        'body_style_choices': distinct_values('body_style'),
        'city_choices': distinct_values('city'),
        'year_choices': sorted(distinct_values('year'), reverse=True),
        'fuel_choices': distinct_values('fuel_type'),
        'transmission_choices': distinct_values('transmission'),
        'price_slider_max': int(
            Car.objects.aggregate(m=Max('price'))['m'] or 300000
        ),
    }


def filtered_car_list(request):
    car_list = Car.objects.all().order_by('-created_date', '-id')
    query = request.GET.get('q', '').strip()
    if query:
        car_list = car_list.filter(
            Q(title__icontains=query)
            | Q(model__icontains=query)
            | Q(body_style__icontains=query)
            | Q(city__icontains=query)
        )

    model = request.GET.get('select-model', '').strip()
    if model:
        car_list = car_list.filter(model__iexact=model)

    body_style = request.GET.get('select-body-style', '').strip()
    if body_style:
        car_list = car_list.filter(body_style__iexact=body_style)

    city = request.GET.get('select-city', '').strip()
    if city:
        car_list = car_list.filter(city__iexact=city)

    year = request.GET.get('select-year', '').strip()
    if year.isdigit():
        car_list = car_list.filter(year=int(year))

    fuel = request.GET.get('select-fuel', '').strip()
    if fuel:
        car_list = car_list.filter(fuel_type__iexact=fuel)

    transmission = request.GET.get('transmission', '').strip()
    if transmission:
        car_list = car_list.filter(transmission__iexact=transmission)

    min_price = request.GET.get('min_price', '').strip()
    max_price = request.GET.get('max_price', '').strip()
    if min_price.isdigit():
        car_list = car_list.filter(price__gte=int(min_price))
    if max_price.isdigit():
        car_list = car_list.filter(price__lte=int(max_price))

    return car_list, query


def pagination_query_string(request):
    from urllib.parse import urlencode

    data = {}
    for key in SEARCH_FILTER_KEYS:
        value = request.GET.get(key, '').strip()
        if value:
            data[key] = value
    return urlencode(data)