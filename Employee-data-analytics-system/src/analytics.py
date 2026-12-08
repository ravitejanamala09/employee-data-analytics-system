import pandas as pd


def department_analysis(employees, departments):
    result = employees.merge(
        departments,
        on="department_id",
        how="left",
    )

    report = (
        result.groupby("department_name")
        .agg(
            total_employees=("employee_id", "count"),
            average_salary=("salary", "mean"),
            maximum_salary=("salary", "max"),
            minimum_salary=("salary", "min"),
        )
        .reset_index()
    )

    report["average_salary"] = report["average_salary"].round(2)

    return report


def joining_analysis(employees):
    df = employees.copy()

    df["joining_year"] = df["joining_date"].dt.year

    report = (
        df.groupby("joining_year")
        .agg(total_employees=("employee_id", "count"))
        .reset_index()
    )

    return report


def salary_analysis(employees):
    report = (
        employees.groupby("department_id")
        .agg(
            total_salary=("salary", "sum"),
            average_salary=("salary", "mean"),
        )
        .reset_index()
    )

    report["average_salary"] = report["average_salary"].round(2)

    return report
