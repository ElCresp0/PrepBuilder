from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("construct", views.construct_new, name="construct_new"),
    path("construct/<int:line_id>", views.construct, name="construct"),
]