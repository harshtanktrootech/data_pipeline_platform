from django.db import transaction
from django.utils import timezone

from attendance.models import EmployeeDailyAttendance
from employees.models import Employee
from etl.extractor import extract_csv
from etl.loader import load_attendance, load_employee, save_execution_errors
from etl.transformer import transform_attendance, transform_employee, validate_dataframe
from executions.models import PipelineExecution

EMPLOYEE_COLUMNS = {"emp_id", "name", "email", "age", "phone", "department", "salary"}
ATTENDANCE_COLUMNS = {"emp_id", "date", "in_time", "out_time", "break_time"}


def _save_records(df, execution, transform_fn, model_class, load_fn):
    df = transform_fn(df)
    valid_df, errors = validate_dataframe(df, model_class)

    with transaction.atomic():
        saved_count = load_fn(valid_df)
        failed_count = save_execution_errors(execution, errors)

    return len(df), saved_count, failed_count


def run_employee_pipeline(df, execution):
    return _save_records(df, execution, transform_employee, Employee, load_employee)


def run_attendance_pipeline(df, execution):
    return _save_records(
        df,
        execution,
        transform_attendance,
        EmployeeDailyAttendance,
        lambda valid_df: load_attendance(valid_df, execution),
    )


def execute_pipeline(file_path, execution):
    try:
        df = extract_csv(file_path)
        cols = set(df.columns)

        if ATTENDANCE_COLUMNS.issubset(cols):
            total, saved_count, failed_count = run_attendance_pipeline(df, execution)
        elif EMPLOYEE_COLUMNS.issubset(cols):
            total, saved_count, failed_count = run_employee_pipeline(df, execution)
        else:
            raise ValueError("Invalid CSV columns. Expected Attendance or Employee columns.")

        execution.total_records = total
        execution.success_records = saved_count
        execution.failed_records = failed_count

        if saved_count > 0 and failed_count == 0:
            execution.status = PipelineExecution.Status.SUCCESS
        elif saved_count > 0:
            execution.status = PipelineExecution.Status.PARTIAL_SUCCESS
        else:
            execution.status = PipelineExecution.Status.FAILED

    except Exception as e:
        execution.status = PipelineExecution.Status.FAILED
        execution.error_message = str(e)

    finally:
        execution.finished_at = timezone.now()
        execution.save()

    return execution