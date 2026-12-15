from django.urls import path

from . import views


app_name = "chess"
urlpatterns = [
    path("", views.index, name="index"),
    path("new_line", views.new_line, name="new_line"),
    path("lines/<int:line_id>", views.lines, name="lines"),
    path("lines/<int:line_id>/delete", views.delete_line, name="delete_line"),
]