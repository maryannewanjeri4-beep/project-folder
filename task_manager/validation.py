from datetime import datetime

def validate_task_title(title):
    if title.strip() == "":
        print("Empty title")
        return False
    else:
        return True
    
def validate_task_description(description):
    if description.strip() == "":
        print("Description cannot be empty")
        return False
    else:
        return True

    
def validate_due_date(due_date):
    if len(due_date) == 10 and due_date[4] == "-" and due_date[7] == "-":
        return True
    else:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return False