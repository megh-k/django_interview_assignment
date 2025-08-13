from django.db import models
from django.contrib import admin

from clients.models import Client
from staff.models import RelationshipManager
from django.core.mail import send_mail
from uuid import uuid4
from django.urls import reverse

MEDIA_DIR = 'uploads/'

class DocumentType(models.Model):
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title


class Document(models.Model):
    document_type = models.ForeignKey(DocumentType, on_delete=models.CASCADE)
    file = models.FileField(upload_to=MEDIA_DIR)
    client = models.ForeignKey(Client, null=True, on_delete=models.SET_NULL, related_name="documents")

    def __str__(self):
        return f"{self.client} - {self.document_type}"
    
    @property
    @admin.display(description="file name")
    def filename(self):
        file_name = str(self.file) 
        if MEDIA_DIR in file_name:
            file_name = file_name.split("/")[1]
        return file_name

class DocumentRequest(models.Model):
    client = models.ForeignKey(Client, null=True, on_delete=models.SET_NULL, related_name="document_request")
    relationship_manager = models.ForeignKey(
        RelationshipManager, on_delete=models.CASCADE
    )
    documents_needed = models.ManyToManyField(DocumentType)
    upload_token = models.UUIDField(default=uuid4, unique=True, editable=False)
    upload_complete = models.BooleanField(default=False, editable=False)
    upload_notified = models.BooleanField(default=False, editable=False)

    def __str__(self):
        documents_needed_list = [
            doctype.title for doctype in self.documents_needed.all()
        ]
        return f"{self.relationship_manager} - {self.client}: {', '.join(documents_needed_list)}"
    
    @property
    @admin.display(description="documents requested")
    def documents_needed_str(self):
        documents_needed_list = [
            doctype.title for doctype in self.documents_needed.all()
        ]
        return ', '.join(documents_needed_list)

    def send_email(self):
        # TODO: replace domain using Site.objects.get_current() if used in production
        domain = "https://localhost:8000/"
        send_mail(
            subject=f"Document request from {self.relationship_manager}",
            message="\n".join(
                [
                    f"Hello {self.client},",
                    "",
                    f"{self.relationship_manager} has requested that you upload the following documents:",
                    '\n'.join([f'- {doc.title}' for doc in self.documents_needed.all()]),
                    "",
                    "Please follow this link to upload your documents:",
                    f"{domain}{reverse('upload-documents', args=[str(self.upload_token)])}",
                ]
            ),
            recipient_list=[self.client.email_address],
            fail_silently=False,
            from_email="doc-manager@futureforex.com",
        )
