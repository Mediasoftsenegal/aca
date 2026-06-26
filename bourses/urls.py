from django.urls import path

from . import views

app_name = "bourses"

urlpatterns = [
    path("", views.BourseListView.as_view(), name="liste"),
    path("<slug:slug>/", views.BourseDetailView.as_view(), name="detail"),
]
