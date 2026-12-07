from datetime import timedelta
from django.db import models


class EmployeeDailyAttendance(models.Model):

    employee = models.ForeignKey(
        "employees.Employee",
        on_delete=models.PROTECT,
        to_field="emp_id",
        db_column="emp_id",
        related_name="attendance_records",
    )

    execution = models.ForeignKey(
        "executions.PipelineExecution",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="attendance_records",
    )

    date = models.DateField()

    in_time = models.TimeField()

    out_time = models.TimeField()

    break_time = models.DurationField(
        default=timedelta,
    )

    total_duration = models.DurationField(
        default=timedelta,
    )

    productive_hours = models.DurationField(
        default=timedelta,
    )

    late_by = models.DurationField(
        default=timedelta,
    )

    early_going = models.DurationField(
        default=timedelta,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        db_table = "employee_daily_attendance"

        ordering = [
            "-date",
            "employee",
        ]

        constraints = [
            models.UniqueConstraint(
                fields=["employee", "date"],
                name="unique_employee_attendance_per_day",
            )
        ]

    def __str__(self):
        return f"{self.employee.emp_id} - {self.date}"