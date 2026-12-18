
from datetime import date, datetime

from app.database.database import (
    add_application,
    get_applications,
    update_application,
    delete_application,
)


def create_application(
    company_name,
    role,
    status="Applied",
    applied_date=None,
    notes=None,
):
    """Create and store a job application."""

    if not company_name or not company_name.strip():
        raise ValueError("Company name cannot be empty.")

    if not role or not role.strip():
        raise ValueError("Job role cannot be empty.")

    add_application(
        company_name=company_name.strip(),
        role=role.strip(),
        status=status,
        applied_date=applied_date,
        notes=notes,
    )

    return {
        "message": "Job application created successfully.",
        "company_name": company_name.strip(),
        "role": role.strip(),
    }


def list_applications(status=None):
    """Return all applications, optionally filtered by status."""
    return get_applications(status=status)


def update_application_record(
    application_id,
    company_name,
    role,
    status="Applied",
    applied_date=None,
    notes=None,
):
    """Update an existing application."""

    if not company_name or not company_name.strip():
        raise ValueError("Company name cannot be empty.")

    if not role or not role.strip():
        raise ValueError("Job role cannot be empty.")

    updated = update_application(
        application_id=application_id,
        company_name=company_name.strip(),
        role=role.strip(),
        status=status,
        applied_date=applied_date,
        notes=notes,
    )

    if not updated:
        return {"message": "Application not found."}

    return {"message": "Application updated successfully."}


def remove_application(application_id):
    """Delete an existing application."""

    deleted = delete_application(application_id)

    if not deleted:
        return {"message": "Application not found."}

    return {"message": "Application deleted successfully."}


def get_applications_with_age():
    """Return applications with age calculated using Python."""

    today = date.today()
    applications = get_applications()

    results = []

    for application in applications:
        application = application.copy()
        applied_date = application.get("applied_date")

        if applied_date:
            try:
                applied = datetime.strptime(
                    applied_date, "%Y-%m-%d"
                ).date()

                application["days_since_applied"] = (
                    today - applied
                ).days

            except ValueError:
                application["days_since_applied"] = None
        else:
            application["days_since_applied"] = None

        results.append(application)

    return results


def get_pending_applications():
    """Return applications that are still pending."""

    pending_statuses = ["Applied", "In Progress"]

    applications = get_applications()

    return [
        application
        for application in applications
        if application["status"] in pending_statuses
    ]
