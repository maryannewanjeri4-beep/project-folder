from datetime import datetime

# Import validation functions
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    if validate_task_title(title) == False:
        return
    if validate_task_description(description) == False:
        return
    if validate_due_date(due_date) == False:
        return

    task = {
        "title": title,
        "description": description,
        "due_date" : due_date,
        "completed": False
    }
    task.append(task)
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if index < 0:
        print("Invalid task index")
        return
    try:
        tasks[index]["completed"] = True
        print("Task marked as complete!")
    except IndexError:
        print("Invalid task index")

    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    found_pending = False
    for task in tasks:
        if task["completed"] == False:
            print(task["title"], "-", task["description"], "| Due:", task["due_date"])
            found_pending = True
    if found_pending == False:
        print("No pending tasks!")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0
    completed_tasks = 0
    for task in tasks:
          if task["completed"] == True:
            completed_tasks += 1
    progress = (completed_tasks / len(tasks)) * 100
    return progress