from django.urls import reverse

from .models import SiteSettings

NAV_ITEMS = (
    {'label': 'Home', 'url_name': 'home'},
    {'label': 'Cars', 'url_name': 'cars'},
    {'label': 'About', 'url_name': 'about'},
    {'label': 'Services', 'url_name': 'services'},
    {'label': 'Contact', 'url_name': 'contact', 'is_dropdown': True},
)


def navbar(request):
    nav_items = []
    for item in NAV_ITEMS:
        url = reverse(item['url_name'])
        nav_items.append({
            'label': item['label'],
            'url': url,
            'active': request.path == url,
            'is_dropdown': item.get('is_dropdown', False),
        })
    return {'nav_items': nav_items}


def site_settings(request):
    return {'site': SiteSettings.load()}