from django.contrib import admin
from .models import Campus


@admin.register(Campus)
class CampusAdmin(admin.ModelAdmin):
    list_display = ('nome', 'cidade', 'latitude', 'longitude')
    search_fields = ('nome', 'cidade')