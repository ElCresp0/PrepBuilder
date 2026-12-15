from django.urls import path

from . import views


app_name = "chess"
urlpatterns = [
    path("", views.index, name="index"),
    path("construct", views.construct_new, name="construct_new"),
    path("construct/<int:line_id>", views.construct, name="construct"),
]