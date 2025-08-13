from django.urls import path

from . import views

urlpatterns = [
    path("upload/<uuid:token>/", views.upload_documents, name="upload-documents"),
]
