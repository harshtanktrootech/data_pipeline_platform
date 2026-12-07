from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = (
        "emp_id",
        "name",
        "email",
        "age",
        "phone",
        "department",
        "salary",
        "is_active",
    )

    list_filter = (
        "department",
        "is_active",
    )

    search_fields = (
        "emp_id",
        "name",
        "email",
        "phone",
    )