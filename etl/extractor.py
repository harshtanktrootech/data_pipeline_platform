import pandas as pd


def extract_csv(file_path, required_columns=None):
    """
    Read an uploaded CSV file, clean column names,
    and return a DataFrame.
    """

    # 1. Check file extension
    if not str(file_path).lower().endswith(".csv"):
        raise ValueError("Only CSV files are allowed.")

    # 2. Read CSV as strings
    try:
        df = pd.read_csv(file_path, dtype=str)
    except Exception as e:
        raise ValueError(f"Could not read CSV file: {e}")

    # 3. Check if file is empty
    if df.empty:
        raise ValueError("The uploaded CSV file is empty.")

    # 4. Clean column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # 5. Check required columns if provided
    if required_columns is not None:
        missing = [
            column
            for column in required_columns
            if column not in df.columns
        ]

        if missing:
            raise ValueError(
                f"Missing required columns: {', '.join(missing)}"
            )

    return df