from django.urls import path
from executions import views

app_name = "executions"

urlpatterns = [
    path("", views.execution_list, name="list"),
    path("<int:execution_id>/", views.execution_detail, name="detail"),
]