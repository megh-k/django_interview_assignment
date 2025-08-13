from django import forms


class DocumentRequestUploadForm(forms.Form):
    def __init__(self, *args, document_request=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.document_request = document_request
        if document_request:
            for doc_type in document_request.documents_needed.all():
                self.fields[f"file_{doc_type.pk}"] = forms.FileField(
                    label=doc_type.title, required=True
                )
