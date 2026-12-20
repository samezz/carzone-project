from django.contrib import admin # for the admin panel.
from django.utils.html import format_html # for formatting the html code in the admin panel.

from .models import Team # for the Team model.

# This class is used to customize the admin panel for the Team model.
# It will show the team details in the admin panel.
class TeamAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'thumbnail',
        'first_name',
        'last_name',
        'designation',
        'created_date',
    )

    list_display_links = ('thumbnail', 'first_name',)
    ordering = ('id',)
    search_fields = ('first_name', 'last_name', 'designation',)
    list_filter = ('first_name', 'last_name', 'designation',)


    # This code will show the team photo/thumbnail in the admin panel.
    @admin.display(description='Photo')
    def thumbnail(self, obj):
        return format_html(
            '<img src="{}" width="40" style="border-radius: 50%;" />',
            obj.photo.url,
        )

# This code will register the Team model in the admin panel.
# It will use the TeamAdmin class to customize the admin panel.
admin.site.register(Team, TeamAdmin)