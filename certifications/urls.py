from django.urls import path

from . import views

app_name = "certifications"

urlpatterns = [
    path("", views.CertificationsView.as_view(), name="liste"),
]
