
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.generic import RedirectView
from django.views.static import serve

# ADDED: Carzone admin labels (used by templates/admin/base_site.html).
# - site_header: big text next to the logo in the admin top bar
# - site_title: suffix in the browser tab (e.g. "Cars | Carzone Admin")
# - index_title: heading on /admin/ home above the model list ("Dealership dashboard")
# Default Django values are "Django administration", "Django site admin", "Site administration".
admin.site.site_header = 'Carzone Management'
admin.site.site_title = 'Carzone Admin'
admin.site.index_title = 'Dealership dashboard'

urlpatterns = [
    path('admin/', admin.site.urls),
    # Theme used login.html / signup.html — send those to the real auth views
    path(
        'login.html',
        RedirectView.as_view(pattern_name='login', permanent=False),
    ),
    path(
        'signup.html',
        RedirectView.as_view(pattern_name='register', permanent=False),
    ),
    path('', include('accounts.urls')),
    path('', include('pages.urls')),
    path('', include('cars.urls')),
    path('socialaccounts/', include('allauth.urls')),
    path('contacts/', include('contacts.urls')),
]

# Theme HTML/CSS sometimes requests /img/... (not /static/img/...).
if settings.DEBUG:
    urlpatterns += [
        re_path(
            r'^img/(?P<path>.*)$',
            serve,
            {'document_root': settings.BASE_DIR / 'carzone' / 'static' / 'img'},
        ),
    ]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
