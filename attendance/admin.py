from django.contrib import admin
from attendance.models import EmployeeDailyAttendance


@admin.register(EmployeeDailyAttendance)
class EmployeeDailyAttendanceAdmin(admin.ModelAdmin):
    list_display = (
        "employee",
        "date",
        "in_time",
        "out_time",
        "break_time",
        "total_duration",
        "productive_hours",
        "late_by",
        "early_going",
        "execution",
    )

    list_filter = (
        "date",
    )

    search_fields = (
        "employee__emp_id",
        "employee__name",
    )