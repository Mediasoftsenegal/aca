from django.urls import path

from . import views

app_name = "alumni"

urlpatterns = [
    path("", views.AlumniView.as_view(), name="liste"),
]
