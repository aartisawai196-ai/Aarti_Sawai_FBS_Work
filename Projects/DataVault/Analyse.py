from Validate import (
    check_missing,
    check_null,
    check_duplicates,
    check_invalid_email,
    check_invalid_age,
    check_invalid_marks,
    check_inconsistent_city,
    check_invalid_date
)


def calculate_percentage(count, total):
    if total == 0:
        return 0

    return round((count / total) * 100, 2)


def generate_report(data):

    rows = data.shape[0]
    columns = data.shape[1]
    total_cells = rows * columns

    report = {
        "Total Rows": rows,
        "Total Columns": columns,
        "Total Cells": total_cells,

        "Missing Values": check_missing(data),
        "NULL Values": check_null(data),
        "Duplicate Records": check_duplicates(data),

        "Invalid Emails": check_invalid_email(data),
        "Invalid Ages": check_invalid_age(data),
        "Invalid Marks": check_invalid_marks(data),

        "Inconsistent Cities": check_inconsistent_city(data),
        "Invalid Dates": check_invalid_date(data)
    }

    return report


def display_report(report):

    print("\n========== DATA QUALITY REPORT ==========")

    print("\n--- DATASET INFORMATION ---")

    print("Total Rows:", report["Total Rows"])
    print("Total Columns:", report["Total Columns"])
    print("Total Cells:", report["Total Cells"])

    print("\n--- DATA QUALITY ISSUES ---")

    total_cells = report["Total Cells"]
    total_rows = report["Total Rows"]

    for issue, count in report.items():

        if issue in ["Total Rows", "Total Columns", "Total Cells"]:
            continue

        if issue == "Duplicate Records":
            percentage = calculate_percentage(count, total_rows)
            denominator = "Rows"

        elif issue in ["Missing Values", "NULL Values"]:
            percentage = calculate_percentage(count, total_cells)
            denominator = "Cells"

        else:
            percentage = calculate_percentage(count, total_rows)
            denominator = "Rows"

        print(f"{issue}: {count}")
        print(f"Percentage: {percentage}% of {denominator}")
        print("----------------------------------------")
