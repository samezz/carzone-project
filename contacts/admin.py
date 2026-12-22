from django.contrib import admin

from .models import Contact


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'first_name',
        'last_name',
        'email',
        'car',
        'user',
        'city',
        'created_date',
    )
    list_display_links = ('id', 'first_name', 'last_name')
    search_fields = (
        'first_name',
        'last_name',
        'email',
        'car_title',
        'car__title',
    )
    list_select_related = ('car', 'user')
    list_per_page = 25
    ordering = ('-created_date',)
    readonly_fields = ('car_title',)