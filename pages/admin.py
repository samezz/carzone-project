from django.contrib import admin
from django.utils.html import format_html

from .models import ContactMessage, Service, SiteSettings, Team


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'email', 'phone')

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('sort_order', 'title', 'icon_class')
    list_display_links = ('title',)
    list_editable = ('sort_order',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('created_date', 'name', 'email', 'subject')
    readonly_fields = ('created_date',)
    search_fields = ('name', 'email', 'subject', 'message')


class TeamAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'thumbnail',
        'first_name',
        'last_name',
        'designation',
        'created_date',
    )
    list_display_links = ('thumbnail', 'first_name')
    ordering = ('id',)
    search_fields = ('first_name', 'last_name', 'designation')
    list_filter = ('designation',)

    @admin.display(description='Photo')
    def thumbnail(self, obj):
        return format_html(
            '<img src="{}" width="40" style="border-radius: 50%;" />',
            obj.photo.url,
        )


admin.site.register(Team, TeamAdmin)