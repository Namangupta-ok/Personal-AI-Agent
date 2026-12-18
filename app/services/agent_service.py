
from datetime import date

from app.services.academic_service import (
    create_task,
    list_tasks,
    get_pending_tasks,
)

from app.services.application_service import (
    create_application,
    list_applications,
    get_pending_applications,
    get_applications_with_age,
)

from app.services.skills_service import (
    create_skill,
    list_skills,
    get_skills_for_role,
)

from app.services.llm_service import ask_gemini


def get_dashboard():
    """Return a summary of the user's personal information."""

    return {
        "academic_tasks": list_tasks(),
        "pending_tasks": get_pending_tasks(),
        "job_applications": list_applications(),
        "pending_applications": get_pending_applications(),
        "skills": list_skills(),
    }


def get_dashboard_summary():
    """Return counts for the main dashboard."""

    dashboard = get_dashboard()

    return {
        "total_tasks": len(dashboard["academic_tasks"]),
        "pending_tasks": len(dashboard["pending_tasks"]),
        "total_applications": len(dashboard["job_applications"]),
        "pending_applications": len(dashboard["pending_applications"]),
        "total_skills": len(dashboard["skills"]),
    }



def generate_daily_plan():
    """Generate a daily plan using real records from the database."""

    dashboard = get_dashboard()

    all_applications = get_applications_with_age()

    pending_applications = [
        application
        for application in all_applications
        if application["status"] in ["Applied", "In Progress"]
    ]

    academic_tasks = [
        task
        for task in dashboard["pending_tasks"]
        if task.get("category") == "Assignment"
    ]

    context = {
        "current_date": date.today().isoformat(),
        "pending_tasks": academic_tasks,
        "pending_applications": pending_applications,
        "skills": dashboard["skills"],
    }

    prompt = f"""
You are the user's Personal AI Placement and Career Management Agent.

Create a practical daily plan using the following real records
from the user's database:

{context}

Instructions:

1. Use current_date as the only reference for today's date.
2. Compare every task due_date with current_date.
3. Clearly identify tasks as overdue, due today, or upcoming.
4. Never describe an overdue task as an upcoming task.
5. Do not invent deadlines, application updates, recruiter responses,
   eligibility details, or completed activities.
6. Suggest career or internship follow-ups only when relevant.
7. Do not claim that a company has responded or that a follow-up
   is due unless the records support it.
8. Keep the plan concise and explain why priorities matter.
9. Do not call an overdue assignment a university backlog.
10. Do not assume skill proficiency levels unless explicitly recorded.
11. Use the days_since_applied value supplied by Python.
12. If days_since_applied is None, say the application date
    is unavailable.
13. Never use a general follow-up interval as a confirmed deadline.
14. Do not describe an application as overdue.
15. Clearly distinguish database facts from AI suggestions.
16. If no relevant tasks or applications exist, say so.
17. Suggest one realistic skill-development activity based
    on the recorded skills.

Return a readable plan with headings and bullet points.
"""

    return ask_gemini(prompt)
