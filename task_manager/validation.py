from datetime import datetime


def validate_task_title(title):
    if not isinstance(title, str) or title.strip() == "":
        print("Empty title")
        return False
    return True


def validate_task_description(description):
    if not isinstance(description, str) or description.strip() == "":
        print("Description cannot be empty")
        return False
    return True


def validate_due_date(due_date):
    if not isinstance(due_date, str) or len(due_date) != 10:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return False

    if due_date[4] != "-" or due_date[7] != "-":
        print("Invalid date format. Please use YYYY-MM-DD.")
        return False

    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return False

    return True