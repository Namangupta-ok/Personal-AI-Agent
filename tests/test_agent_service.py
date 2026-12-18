
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.services.agent_service import (
    get_dashboard,
    get_dashboard_summary,
)


def main():
    print("========== PERSONAL AI AGENT DASHBOARD ==========")

    dashboard = get_dashboard()

    print("\n--- Academic Tasks ---")
    for task in dashboard["academic_tasks"]:
        print(dict(task))

    print("\n--- Job Applications ---")
    for application in dashboard["job_applications"]:
        print(dict(application))

    print("\n--- Skills ---")
    for skill in dashboard["skills"]:
        print(dict(skill))

    print("\n--- Dashboard Summary ---")
    print(get_dashboard_summary())


if __name__ == "__main__":
    main()
