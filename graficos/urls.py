from django.urls import path

from . import views

app_name = "graficos"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
]
