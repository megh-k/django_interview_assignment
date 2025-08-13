from django.contrib import admin

from clients.models import Client


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("name", "relationship_manager", "active")
    search_fields = ("first_name", "last_name")
