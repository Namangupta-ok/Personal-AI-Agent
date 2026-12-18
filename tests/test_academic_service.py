
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.services.academic_service import (
    create_task,
    list_tasks,
    get_pending_tasks,
)


def main():
    test_title = "Test academic service"

    existing_tasks = list_tasks()

    test_task_exists = any(
        task["title"] == test_title
        and task["category"] == "Test"
        for task in existing_tasks
    )

    if test_task_exists:
        print("Test task already exists. Skipping insertion.")
    else:
        result = create_task(
            title=test_title,
            due_date="2026-12-01",
            category="Test",
        )
        print(result)

    print("\n--- All Academic Tasks ---")
    for task in list_tasks():
        print(dict(task))

    print("\n--- Pending Academic Tasks ---")
    for task in get_pending_tasks():
        print(dict(task))


if __name__ == "__main__":
    main()
