
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.services.application_service import (
    create_application,
    list_applications,
    get_pending_applications,
)


def main():
    company = "Test Company"
    role = "Python Developer Intern"

    existing_applications = list_applications()

    application_exists = any(
        application["company_name"] == company
        and application["role"] == role
        for application in existing_applications
    )

    if application_exists:
        print("Test application already exists. Skipping insertion.")
    else:
        result = create_application(
            company_name=company,
            role=role,
            status="Applied",
            applied_date="2026-11-01",
            notes="Created for service testing.",
        )
        print(result)

    print("\n--- All Job Applications ---")
    for application in list_applications():
        print(dict(application))

    print("\n--- Pending Job Applications ---")
    for application in get_pending_applications():
        print(dict(application))


if __name__ == "__main__":
    main()
