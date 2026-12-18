
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.database.database import (
    init_db,
    add_academic_task,
    get_academic_tasks,
    add_application,
    get_applications,
    add_skill,
    get_skills,
)


def test_database_operations():
    init_db()

    print("\n--- Academic Tasks ---")
    for task in get_academic_tasks():
        print(task)

    print("\n--- Job Applications ---")
    for application in get_applications():
        print(application)

    print("\n--- Skills ---")
    for skill in get_skills():
        print(skill)

    print("\nDatabase read test completed successfully.")


if __name__ == "__main__":
    test_database_operations()
