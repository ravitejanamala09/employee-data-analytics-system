import pandas as pd


def clean_employee_data(file_path):
    df = pd.read_csv(file_path)

    # Remove duplicate records
    df = df.drop_duplicates(subset=["employee_id"])

    # Clean text columns
    df["first_name"] = df["first_name"].str.strip()
    df["last_name"] = df["last_name"].str.strip()
    df["email"] = df["email"].str.strip().str.lower()

    # Convert data types
    df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
    df["joining_date"] = pd.to_datetime(
        df["joining_date"], errors="coerce"
    )

    # Remove invalid records
    df = df.dropna(
        subset=[
            "employee_id",
            "department_id",
            "salary",
            "joining_date",
            "email",
        ]
    )

    # Validate salary
    df = df[df["salary"] > 0]

    return df


def clean_department_data(file_path):
    df = pd.read_csv(file_path)

    df = df.drop_duplicates(subset=["department_id"])
    df["department_name"] = df["department_name"].str.strip()
    df["location"] = df["location"].str.strip()

    df = df.dropna()

    return df
