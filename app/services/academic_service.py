
from app.database.database import (
    add_academic_task,
    get_academic_tasks,
)


def create_task(title, due_date=None, category=None, status="Pending"):
    """Create and store a new academic task."""
    if not title or not title.strip():
        raise ValueError("Task title cannot be empty.")

    add_academic_task(
        title=title.strip(),
        due_date=due_date,
        category=category,
        status=status,
    )

    return {
        "message": "Academic task created successfully.",
        "title": title.strip(),
    }


def list_tasks(status=None):
    """Return all academic tasks, optionally filtered by status."""
    return get_academic_tasks(status=status)


def get_pending_tasks():
    """Return only tasks that are still pending."""
    return get_academic_tasks(status="Pending")
