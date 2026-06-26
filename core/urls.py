from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("contact/", views.ContactView.as_view(), name="contact"),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("captcha.png", views.captcha_image, name="captcha_image"),
]
