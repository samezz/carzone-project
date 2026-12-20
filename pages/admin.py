from django.contrib import admin
from .models import Team


# Register your models in singular form, because admin adds an 's' to the model name.

# to be able to see the teams model in the admin panel, we need to register it.
admin.site.register(Team)
# now we can see the teams model in the admin panel.