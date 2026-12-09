from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("executions/", include("executions.urls")),
    path("", include("pipelines.urls")),
]