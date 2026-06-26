from django.urls import path

from . import views

app_name = "ressources"

urlpatterns = [
    path("", views.RessourceListView.as_view(), name="liste"),
    path("<slug:slug>/", views.RessourceDetailView.as_view(), name="detail"),
]
