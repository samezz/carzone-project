from django.contrib import admin # for the admin panel.
from django.utils.html import format_html # for formatting the html code in the admin panel.

from .models import Car # for the Car model.

# This class is used to customize the admin panel for the Car model.
# It will show the car details in the admin panel.
class CarAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'thumbnail',
        'title',
        'city',
        'body_style',
        'year',
        'color',
        'model',
        'fuel_type',
        'is_featured',
    )
    list_display_links = ('thumbnail', 'title',) # This code will make the title link in the admin panel.
    list_editable = ('is_featured',) # This code will make the is_featured field editable in the admin panel.
    ordering = ('id',) # This code will order the cars by id in the admin panel.
    search_fields = ('title', 'city', 'body_style', 'year', 'color', 'model', 'fuel_type',) # This code will search the cars by title, city, body style, year, color, model, and fuel type in the admin panel.
    list_filter = ('city', 'body_style', 'year', 'color', 'model', 'fuel_type',) # This code will filter the cars by city, body style, year, color, model, and fuel type in the admin panel.


# This code will show the car photo/thumbnail in the admin panel.
    @admin.display(description='Photo')
    def thumbnail(self, obj):
        if not obj.photo:
            return '—'
        return format_html(
            '<img src="{}" width="60" style="border-radius: 4px;" />',
            obj.photo.url,
        )

# This code will register the Car model in the admin panel.
# It will use the CarAdmin class to customize the admin panel.
admin.site.register(Car, CarAdmin)