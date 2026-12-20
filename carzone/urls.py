
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.static import serve

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pages.urls')),
    path('', include('cars.urls')),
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
