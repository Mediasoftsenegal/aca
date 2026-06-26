from django.urls import path

from . import views

app_name = "sur_mesure"

urlpatterns = [
    path("", views.SurMesureView.as_view(), name="page"),
    path("merci/", views.SurMesureMerciView.as_view(), name="merci"),
]
