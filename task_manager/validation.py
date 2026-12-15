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
    try:
        if len(due_date) == 10 and due_date[4] == "-" and due_date[7] == "-":
            datetime.strptime(due_date, "%Y-%m-%d")
            return True
    except (TypeError, ValueError, IndexError):
        pass

    print("Invalid date format. Please use YYYY-MM-DD.")
    return False