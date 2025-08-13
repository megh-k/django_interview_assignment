from django.contrib import admin

from staff.models import RelationshipManager


@admin.register(RelationshipManager)
class RelationshipManagerAdmin(admin.ModelAdmin):
    search_fields = ["first_name", "last_name"]
