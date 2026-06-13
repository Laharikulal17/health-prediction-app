from datetime import datetime
import re


def validate_patient(data):

    errors = []

    if not data.get("full_name"):
        errors.append("Full Name is required")

    email = data.get("email")

    if not email:
        errors.append("Email is required")

    elif not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        errors.append("Invalid email format")

    dob = data.get("dob")

    try:
        dob_date = datetime.strptime(dob, "%Y-%m-%d")

        if dob_date.date() > datetime.today().date():
            errors.append("Date of birth cannot be in the future")

    except:
        errors.append("Invalid DOB format. Use YYYY-MM-DD")

    numeric_fields = [
        "glucose",
        "haemoglobin",
        "cholesterol"
    ]

    for field in numeric_fields:

        try:
            float(data.get(field))

        except:
            errors.append(f"{field} must be numeric")

    return errors