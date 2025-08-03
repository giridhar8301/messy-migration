import re

def is_valid_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None

def validate_user_creation(data):
    errors = []

    if not data.get("name"):
        errors.append("Name is required.")
    if not data.get("email"):
        errors.append("Email is required.")
    elif not is_valid_email(data["email"]):
        errors.append("Invalid email format.")
    if not data.get("password"):
        errors.append("Password is required.")
    elif len(data["password"]) < 6:
        errors.append("Password must be at least 6 characters.")

    return errors
