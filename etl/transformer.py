import pandas as pd
from django.core.exceptions import ValidationError
from attendance.models import EmployeeDailyAttendance



# VALIDATION (COMMON FOR EMPLOYEE & ATTENDANCE)
def validate_dataframe(df, model_class):

    valid_rows = []
    errors = []

    for index, row in df.iterrows():

        data = {}
        raw_data = {}

        # Convert pandas values into normal Python values
        for column, value in row.items():

            if pd.isna(value):
                data[column] = None
                raw_data[column] = ""
            else:
                data[column] = value
                raw_data[column] = str(value)

        # Attendance model uses employee_id instead of emp_id
        if model_class == EmployeeDailyAttendance:
            data["employee_id"] = data.pop("emp_id", None)

        try:
            obj = model_class(**data)

            # Django model validation
            obj.full_clean(validate_unique=False)

            valid_rows.append(index)

        except ValidationError as e:

            errors.append({
                "row_number": index + 2,
                "raw_data": raw_data,
                "error_message": str(e),
            })

    valid_df = df.loc[valid_rows].copy()

    return valid_df, errors



# EMPLOYEE PIPELINE
def transform_employee(df):
    df = df.dropna(how="all").copy()

    for col in ("emp_id", "name", "phone", "age", "salary"):
        df[col] = df[col].str.strip()

    df["email"] = df["email"].str.strip().str.lower()
    df["department"] = df["department"].str.strip().str.upper()

    if "is_active" in df.columns:
        df["is_active"] = df["is_active"].str.strip().str.lower().map({
            "true": True, "yes": True, "1": True,
            "false": False, "no": False, "0": False,
        })
    else:
        df["is_active"] = True

    return df[[
        "emp_id", "name", "email", "age",
        "phone", "department", "salary", "is_active",
    ]]



# ATTENDANCE PIPELINE
def transform_attendance(df):
    df = df.dropna(how="all").copy()
    df["emp_id"] = df["emp_id"].str.strip()

    df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.date
    df["in_time"] = pd.to_datetime(df["in_time"], format="%H:%M", errors="coerce").dt.time
    df["out_time"] = pd.to_datetime(df["out_time"], format="%H:%M", errors="coerce").dt.time
    df["break_time"] = pd.to_timedelta(df["break_time"], errors="coerce")

    in_dt = pd.to_datetime(df["date"].astype(str) + " " + df["in_time"].astype(str), errors="coerce")
    out_dt = pd.to_datetime(df["date"].astype(str) + " " + df["out_time"].astype(str), errors="coerce")

    zero = pd.Timedelta(0)
    df["total_duration"] = (out_dt - in_dt).fillna(zero)
    df["productive_hours"] = (df["total_duration"] - df["break_time"]).fillna(zero)

    expected_in = in_dt.dt.normalize() + pd.Timedelta(hours=10, minutes=30)
    df["late_by"] = (in_dt - expected_in).clip(lower=zero).fillna(zero)
    df["early_going"] = (pd.Timedelta(hours=8, minutes=30) - df["productive_hours"]).clip(lower=zero).fillna(zero)

    return df[[
        "emp_id", "date", "in_time", "out_time", "break_time",
        "total_duration", "productive_hours", "late_by", "early_going",
    ]]