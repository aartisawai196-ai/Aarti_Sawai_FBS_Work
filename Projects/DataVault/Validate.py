
import re


def check_missing(data):
    missing = data.isna().sum().sum()
    return missing


def check_null(data):
    null_count = 0

    for column in data.columns:
        null_count += data[column].astype(str).str.upper().eq("NULL").sum()

    return null_count


def check_duplicates(data):
    return data.duplicated().sum()


def check_invalid_email(data):
    pattern = r'^[\w.-]+@[\w.-]+\.\w+$'

    invalid = ~data["Email"].astype(str).str.match(pattern, na=False)

    return invalid.sum()


def check_invalid_age(data):
    age = data["Age"]

    numeric_age = __import__("pandas").to_numeric(age, errors="coerce")

    invalid = numeric_age.isna() | (numeric_age < 1) | (numeric_age > 100)

    return invalid.sum()


def check_invalid_marks(data):
    marks = __import__("pandas").to_numeric(
        data["Marks"], errors="coerce"
    )

    invalid = marks.isna() | (marks < 0) | (marks > 100)

    return invalid.sum()

def check_inconsistent_city(data):
    city = data["City"].dropna().astype(str)

    inconsistent = city.ne(city.str.strip().str.title())

    return inconsistent.sum()

def check_invalid_date(data):
    import pandas as pd

    dates = pd.to_datetime(
        data["Join_Date"],
        errors="coerce",
        format="mixed"
    )

    return dates.isna().sum()

print("Validate module imported successfully")
