from django.urls import path

from . import views

app_name = "inscriptions"

urlpatterns = [
    path("", views.InscriptionCreateView.as_view(), name="formulaire"),
    path("merci/", views.InscriptionMerciView.as_view(), name="merci"),
]
