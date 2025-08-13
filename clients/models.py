from django.db import models

from staff.models import RelationshipManager


class ActiveClientsManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(active=True)


class Client(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=50)
    relationship_manager = models.ForeignKey(RelationshipManager, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)

    objects = ActiveClientsManager()
    all_objects = models.Manager()

    @property
    def name(self):
        return f"{self.first_name} {self.last_name}"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
