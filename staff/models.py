from django.contrib.auth.models import User
from django.db import models


class RelationshipManager(models.Model):
    first_name = models.CharField(max_length=30, blank=False)
    last_name = models.CharField(max_length=50, blank=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, unique=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def notify_relationship_manager(self, client, documents_submitted):
        message = "\n".join(
            [
                f"The following documents have been submitted by {client}:",
                '\n'.join([f'- {key}: {value}' for key, value in documents_submitted.items()]),
            ]
        )
        print(message)
        # TODO: force users to have emails listed
        self.user.email_user(
            subject=f"Document submission from {client}",
            message=message,
        )
