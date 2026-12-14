from datetime import datetime

def validate_task_title(title):
    if not isinstance(title, str) or not title.strip():
        return False, "Title cannot be empty."
    return True, ""
    
def validate_task_description(description):
    if not isinstance(description, str) or not description.strip():
        return False, "Description cannot be empty."
    if len(description) > 500:
        return False, "Description cannot exceed 500 characters."
    return True, ""   
    
def validate_due_date(due_date):
    if not isinstance(due_date, str) or not due_date.strip():
        return False, "Due date cannot be empty (use YYYY-MM-DD)."
    try:
        datetime.strptime(due_date.strip(), "%Y-%m-%d")
        return True, ""
    except ValueError:
        try:
            raise ValueError("Invalid due date format. Please use YYYY-MM-DD.")
        except ValueError as err:
            return False, str(err)