import pandas as pd
from src.database import get_engine
from src.data_cleaning import (
    clean_employee_data,
    clean_department_data,
)
from src.analytics import (
    department_analysis,
    joining_analysis,
    salary_analysis,
)
from src.reports import generate_reports


def main():
    print("=" * 50)
    print("EMPLOYEE DATA MANAGEMENT & ANALYTICS SYSTEM")
    print("=" * 50)

    # Step 1: Load and clean datasets
    print("\nLoading employee datasets...")

    employees = clean_employee_data("data/employees.csv")
    departments = clean_department_data("data/departments.csv")

    print("Employee records:", len(employees))
    print("Department records:", len(departments))

    # Step 2: Connect to PostgreSQL
    print("\nConnecting to PostgreSQL...")

    engine = get_engine()

    # Step 3: Create database tables
    with engine.begin() as connection:
        with open("sql/schema.sql", "r") as file:
            schema = file.read()

        for statement in schema.split(";"):
            if statement.strip():
                connection.exec_driver_sql(statement)

        # Clear old records before reloading
        connection.exec_driver_sql("DELETE FROM employees")
        connection.exec_driver_sql("DELETE FROM departments")

        # Insert department records first
        departments.to_sql(
            "departments",
            connection,
            if_exists="append",
            index=False,
        )

        # Insert employee records
        employees.to_sql(
            "employees",
            connection,
            if_exists="append",
            index=False,
        )

    print("Data successfully loaded into PostgreSQL!")

    # Step 4: Read data from PostgreSQL
    db_employees = pd.read_sql(
        "SELECT * FROM employees",
        engine,
    )

    db_departments = pd.read_sql(
        "SELECT * FROM departments",
        engine,
    )

    db_employees["joining_date"] = pd.to_datetime(
        db_employees["joining_date"]
    )

    # Step 5: Perform analytics
    print("\nGenerating employee analytics...")

    department_report = department_analysis(
        db_employees,
        db_departments,
    )

    joining_report = joining_analysis(db_employees)

    salary_report = salary_analysis(db_employees)

    # Step 6: Display results
    print("\nDEPARTMENT-WISE EMPLOYEE ANALYSIS")
    print(department_report.to_string(index=False))

    print("\nEMPLOYEE JOINING ANALYSIS")
    print(joining_report.to_string(index=False))

    print("\nSALARY ANALYSIS")
    print(salary_report.to_string(index=False))

    # Step 7: Generate reports
    generate_reports(
        department_report,
        joining_report,
        salary_report,
    )

    print("\nPROJECT EXECUTED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
