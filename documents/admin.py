from django.contrib import admin, messages

from documents.models import Document, DocumentType, DocumentRequest


@admin.register(DocumentType)
class DocumentTypeAdmin(admin.ModelAdmin):
    search_fields = ["title"]


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ["document_type", "client", "filename"]
    list_filter = ['client', 'document_type']
    autocomplete_fields = ["client", "document_type"]

@admin.register(DocumentRequest)
class DocumentRequestAdmin(admin.ModelAdmin):
    list_display = (
        "documents_needed_str",
        "relationship_manager",
        "client",
        "upload_complete",
    )
    readonly_fields = ["upload_complete", "upload_token"]
    list_filter = ["relationship_manager", "client", "upload_complete"]
    autocomplete_fields = ["relationship_manager", "client"]



    def changelist_view(self, request, extra_context=None):
        queryset = self.model.objects.filter(
            upload_complete=True, upload_notified=False
        )
        for notification in queryset:
            if request.user.pk == notification.relationship_manager.user.pk:
                messages.success(
                    request=request,
                    message=f"NEW* Client has provided documents for request {notification}",
                )
                notification.upload_notified = True
                notification.save()
        return super().changelist_view(request, extra_context)

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        if not change:
            form.instance.send_email()
