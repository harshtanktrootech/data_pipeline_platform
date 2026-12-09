from datetime import datetime, timedelta
from django.core.exceptions import ValidationError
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

        unique_together = ("employee", "date")  # Ensures only one record per employee per day

    def clean(self):      # Break and IN-OUT time validation
        errors = {}
        zero = timedelta(0)

        # 1. Break time cannot be negative
        if self.break_time is not None and self.break_time < zero:
            errors["break_time"] = "Break time cannot be negative."

        # 2. out_time must be after in_time
        if self.date and self.in_time and self.out_time:
            shift = (
                datetime.combine(self.date, self.out_time)
                - datetime.combine(self.date, self.in_time)  # 18:00 - 09:00 = 9 hours
            )

            if shift <= zero:
                errors["out_time"] = "Out time must be after in time."

            # 3. Break time cannot be greater than shift duration
            elif self.break_time is not None and self.break_time > shift:
                errors["break_time"] = (
                    "Break time cannot be greater than total working time."
                )

        # 4. Raise all validation errors together
        if errors:
            raise ValidationError(errors)

    def __str__(self):
        return f"{self.employee_id} - {self.date}"