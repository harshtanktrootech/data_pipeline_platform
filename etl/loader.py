from decimal import Decimal
from attendance.models import EmployeeDailyAttendance
from employees.models import Employee
from executions.models import ExecutionError


def load_employee(valid_df):
    # Save valid employee records into the Employee table.
    
    saved_count = 0

    for _, row in valid_df.iterrows():

        Employee.objects.update_or_create(
            emp_id=row["emp_id"],
            defaults={
                "name": row["name"],
                "email": row["email"],
                "age": int(row["age"]),
                "phone": row["phone"],
                "department": row["department"],
                "salary": Decimal(str(row["salary"])),
                "is_active": bool(row["is_active"]),
            },
        )

        saved_count += 1

    return saved_count


def load_attendance(valid_df, execution):
    # Save valid attendance records into EmployeeDailyAttendance.

    saved_count = 0

    for _, row in valid_df.iterrows():

        EmployeeDailyAttendance.objects.update_or_create(
            employee_id=row["emp_id"],
            date=row["date"],
            defaults={
                "execution": execution,
                "in_time": row["in_time"],
                "out_time": row["out_time"],
                "break_time": row["break_time"],
                "total_duration": row["total_duration"],
                "productive_hours": row["productive_hours"],
                "late_by": row["late_by"],
                "early_going": row["early_going"],
            },
        )

        saved_count += 1

    return saved_count


def save_execution_errors(execution, errors):
    """
    Save failed rows into the ExecutionError table.
    """

    saved_count = 0

    for error in errors:

        ExecutionError.objects.create(
            execution=execution,
            row_number=error["row_number"],
            raw_data=error["raw_data"],
            error_message=error["error_message"],
        )

        saved_count += 1

    return saved_count
