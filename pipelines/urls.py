from django.urls import path
from pipelines import views

app_name = "pipelines"

urlpatterns = [
    path("", views.pipeline_list, name="list"),
    path("create/", views.pipeline_create, name="create"),
    path("<int:pipeline_id>/run/", views.pipeline_run, name="run"),
]