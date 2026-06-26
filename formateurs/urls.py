from django.urls import path

from . import views

app_name = "formateurs"

urlpatterns = [
    path("", views.FormateurListView.as_view(), name="liste"),
    path("<slug:slug>/", views.FormateurDetailView.as_view(), name="detail"),
]
