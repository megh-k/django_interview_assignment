from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render
from documents.forms import DocumentRequestUploadForm
from documents.models import DocumentRequest, Document
from pathlib import Path


def upload_documents(request, token):
    doc_request = get_object_or_404(DocumentRequest, upload_token=token)
    if request.method == "POST":
        form = DocumentRequestUploadForm(
            request.POST, request.FILES, document_request=doc_request
        )
        if form.is_valid():
            documents_submitted = {}
            for doc_type in doc_request.documents_needed.all():
                uploaded_file = form.cleaned_data.get(f"file_{doc_type.pk}")
                if uploaded_file:
                    doc = Document.objects.create(
                        document_type=doc_type,
                        file=uploaded_file,
                        client=doc_request.client,
                    )
                    documents_submitted[doc_type] = Path(doc.file.name).name
                    print(f"{doc_type} created for {doc_request.client}")
            doc_request.upload_complete = True
            doc_request.save()
            doc_request.relationship_manager.notify_relationship_manager(
                doc_request.client, documents_submitted
            )
            return HttpResponse("Thank you for your submission")
    else:
        form = DocumentRequestUploadForm(document_request=doc_request)
    return render(request, "documents/upload.html", {"form": form})
