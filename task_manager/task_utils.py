# Import validation functions
from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    if not validate_task_title(title):
        return
    if not validate_task_description(description):
        return
    if not validate_due_date(due_date):
        return

    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, task_list=None):
    if task_list is None:
        task_list = tasks

    try:
        index = int(index)
    except (TypeError, ValueError):
        print("Invalid task index")
        return

    if index < 0:
        print("Invalid task index")
        return

    try:
        task_list[index]["completed"] = True
        print("Task marked as complete!")
    except (IndexError, TypeError):
        print("Invalid task index")


# Public alias used by the command-line application
def mark_task_complete(index, task_list=None):
    mark_task_as_complete(index, task_list)


# Implement view_pending_tasks function
def view_pending_tasks(task_list=None):
    if task_list is None:
        task_list = tasks

    found_pending = False
    for task in task_list:
        if task["completed"] is False:
            print(task["title"], "-", task["description"], "| Due:", task["due_date"])
            found_pending = True
    if not found_pending:
        print("No pending tasks!")


# Implement calculate_progress function
def calculate_progress(task_list=None):
    if task_list is None:
        task_list = tasks
    if len(task_list) == 0:
        return 0

    completed_tasks = sum(1 for task in task_list if task["completed"] is True)
    progress = (completed_tasks / len(task_list)) * 100
    return progress


# Display progress for the command-line application
def view_progress(task_list=None):
    print(f"Progress: {calculate_progress(task_list):.2f}%")