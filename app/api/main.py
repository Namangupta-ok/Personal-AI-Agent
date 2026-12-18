
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api.schemas import (
    AcademicTaskCreate,
    AcademicTaskUpdate,
    ApplicationCreate,
    ApplicationUpdate,
    SkillCreate,
    SkillUpdate,
)

from app.database.database import (
    get_academic_tasks,
    get_academic_task_by_id,
    update_academic_task,
    delete_academic_task,
)

from app.services.agent_service import (
    get_dashboard,
    get_dashboard_summary,
    generate_daily_plan,
)

from app.services.academic_service import create_task

from app.services.application_service import (
    create_application,
    list_applications,
    update_application_record,
    remove_application,
)

from app.services.skills_service import (
    create_skill,
    list_skills,
    update_skill_record,
    remove_skill,
)


app = FastAPI(
    title="Personal AI Placement & Career Management Agent",
    description=(
        "API for managing academic activities, skills, "
        "job applications, and AI-powered planning."
    ),
    version="1.4.0",
)


WEB_DIR = Path(__file__).resolve().parents[1] / "web"


@app.get("/", include_in_schema=False)
def home():
    return FileResponse(WEB_DIR / "index.html")


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# DASHBOARD ENDPOINTS

@app.get("/dashboard")
def dashboard():
    try:
        data = get_dashboard()

        return {
            "academic_tasks": [
                dict(task) for task in data["academic_tasks"]
            ],
            "pending_tasks": [
                dict(task) for task in data["pending_tasks"]
            ],
            "job_applications": [
                dict(application)
                for application in data["job_applications"]
            ],
            "pending_applications": [
                dict(application)
                for application in data["pending_applications"]
            ],
            "skills": [
                dict(skill) for skill in data["skills"]
            ],
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not load dashboard.",
        )


@app.get("/dashboard/summary")
def dashboard_summary():
    try:
        return get_dashboard_summary()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not load dashboard summary.",
        )


# AI AGENT ENDPOINTS

@app.get("/agent/daily-plan")
def daily_plan():
    try:
        plan = generate_daily_plan()

        return {
            "status": "success",
            "plan": plan,
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=502,
            detail=(
                "The AI daily planner could not generate a plan. "
                "Check the API configuration and try again."
            ),
        )


# ACADEMIC TASK ENDPOINTS

@app.post("/tasks", status_code=201)
def create_academic_task(task: AcademicTaskCreate):
    try:
        return create_task(
            title=task.title,
            due_date=task.due_date.isoformat() if task.due_date else None,
            category=task.category,
            status=task.status,
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not create academic task.",
        )


@app.get("/tasks")
def list_academic_tasks(status: str | None = None):
    try:
        return get_academic_tasks(status=status)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not retrieve academic tasks.",
        )


@app.get("/tasks/{task_id}")
def get_academic_task(task_id: int):
    task = get_academic_task_by_id(task_id)

    if task is None:
        raise HTTPException(status_code=404, detail="Academic task not found.")

    return task


@app.put("/tasks/{task_id}")
def edit_academic_task(task_id: int, task: AcademicTaskUpdate):
    existing_task = get_academic_task_by_id(task_id)

    if existing_task is None:
        raise HTTPException(status_code=404, detail="Academic task not found.")

    try:
        updated = update_academic_task(
            task_id=task_id,
            title=task.title,
            due_date=task.due_date.isoformat() if task.due_date else None,
            category=task.category,
            status=task.status,
        )

        if not updated:
            raise HTTPException(status_code=404, detail="Academic task not found.")

        return {
            "message": "Academic task updated successfully.",
            "task_id": task_id,
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not update academic task.",
        )


@app.delete("/tasks/{task_id}")
def remove_academic_task(task_id: int):
    existing_task = get_academic_task_by_id(task_id)

    if existing_task is None:
        raise HTTPException(status_code=404, detail="Academic task not found.")

    try:
        deleted = delete_academic_task(task_id)

        if not deleted:
            raise HTTPException(status_code=404, detail="Academic task not found.")

        return {
            "message": "Academic task deleted successfully.",
            "task_id": task_id,
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not delete academic task.",
        )


# JOB APPLICATION ENDPOINTS

@app.post("/applications", status_code=201)
def add_job_application(application: ApplicationCreate):
    try:
        return create_application(
            company_name=application.company_name,
            role=application.role,
            status=application.status,
            applied_date=(
                application.applied_date.isoformat()
                if application.applied_date else None
            ),
            notes=application.notes,
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not create application.",
        )


@app.get("/applications")
def get_job_applications(status: str | None = None):
    try:
        return list_applications(status=status)

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not retrieve applications.",
        )


@app.put("/applications/{application_id}")
def edit_job_application(
    application_id: int,
    application: ApplicationUpdate,
):
    try:
        return update_application_record(
            application_id=application_id,
            company_name=application.company_name,
            role=application.role,
            status=application.status,
            applied_date=(
                application.applied_date.isoformat()
                if application.applied_date else None
            ),
            notes=application.notes,
        )

    except ValueError as error:
        if str(error) == "Application not found.":
            raise HTTPException(status_code=404, detail=str(error))
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not update application.",
        )


@app.delete("/applications/{application_id}")
def remove_job_application(application_id: int):
    try:
        return remove_application(application_id)

    except ValueError as error:
        if str(error) == "Application not found.":
            raise HTTPException(status_code=404, detail=str(error))
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not delete application.",
        )


# SKILL ENDPOINTS

@app.post("/skills", status_code=201)
def add_new_skill(skill: SkillCreate):
    try:
        return create_skill(
            skill_name=skill.skill_name,
            proficiency_level=skill.proficiency_level,
            target_role=skill.target_role,
        )

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not create skill.",
        )


@app.get("/skills")
def get_all_skills():
    try:
        return list_skills()

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not retrieve skills.",
        )


@app.put("/skills/{skill_id}")
def edit_skill(skill_id: int, skill: SkillUpdate):
    try:
        return update_skill_record(
            skill_id=skill_id,
            skill_name=skill.skill_name,
            proficiency_level=skill.proficiency_level,
            target_role=skill.target_role,
        )

    except ValueError as error:
        if str(error) == "Skill not found.":
            raise HTTPException(status_code=404, detail=str(error))
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not update skill.",
        )


@app.delete("/skills/{skill_id}")
def remove_existing_skill(skill_id: int):
    try:
        return remove_skill(skill_id)

    except ValueError as error:
        if str(error) == "Skill not found.":
            raise HTTPException(status_code=404, detail=str(error))
        raise HTTPException(status_code=400, detail=str(error))

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not delete skill.",
        )


# FRONTEND STATIC FILES

app.mount(
    "/",
    StaticFiles(directory=WEB_DIR),
    name="web",
)
