from django.contrib import admin

from clients.models import Client


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "relationship_manager",
        "active",
        "associated_documents",
        "documents_requested",
    )
    search_fields = ("first_name", "last_name")
    list_filter = ["active", "relationship_manager"]
    autocomplete_fields = ["relationship_manager"]
    # TODO: Default filter active true?
    fieldsets = [
        (
            "Personal information",
            {"fields": ["first_name", "last_name", "email_address"]},
        ),
        ("Advanced", {"fields": ["active", "relationship_manager"]}),
    ]

    @admin.display(description="documents")
    def associated_documents(self, obj):
        associated_documents = obj.documents.all()
        return ", ".join([str(doc.document_type) for doc in associated_documents])

    def documents_requested(self, obj):
        documents_outstanding = obj.document_request.filter(upload_complete=False)
        return ", ".join([doc.documents_needed_str for doc in documents_outstanding])
