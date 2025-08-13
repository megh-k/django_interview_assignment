from django.db import models

from clients.models import Client


class DocumentType(models.Model):
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title


class Document(models.Model):
    document_type = models.ForeignKey(DocumentType, on_delete=models.CASCADE)
    file = models.FileField(upload_to="uploads/")
    client = models.ForeignKey(Client, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.client} - {self.document_type}"
