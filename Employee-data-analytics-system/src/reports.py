import os


def generate_reports(department_report, joining_report, salary_report):
    os.makedirs("output", exist_ok=True)

    department_report.to_csv(
        "output/department_report.csv",
        index=False,
    )

    joining_report.to_csv(
        "output/joining_report.csv",
        index=False,
    )

    salary_report.to_csv(
        "output/salary_report.csv",
        index=False,
    )

    print("\nReports generated successfully!")
    print("Check the output folder.")
