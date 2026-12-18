
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DB_NAME = PROJECT_ROOT / "agent_memory.db"


def get_connection():
    """Open a connection to the agent's SQLite database."""
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the database tables if they do not exist."""
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS academic_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                due_date TEXT,
                category TEXT,
                status TEXT DEFAULT 'Pending'
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_name TEXT NOT NULL,
                role TEXT NOT NULL,
                status TEXT DEFAULT 'Applied',
                applied_date TEXT,
                notes TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS skills (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                skill_name TEXT NOT NULL,
                proficiency_level TEXT,
                target_role TEXT
            )
        """)


# ACADEMIC TASK OPERATIONS

def add_academic_task(title, due_date=None, category=None, status="Pending"):
    """Add an academic task and return its ID."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO academic_tasks (title, due_date, category, status)
            VALUES (?, ?, ?, ?)
            """,
            (title, due_date, category, status),
        )
        return cursor.lastrowid


def get_academic_tasks(status=None):
    """Return all academic tasks, optionally filtered by status."""
    with get_connection() as conn:
        if status:
            rows = conn.execute(
                """
                SELECT * FROM academic_tasks
                WHERE status = ?
                ORDER BY id
                """,
                (status,),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM academic_tasks ORDER BY id"
            ).fetchall()

        return [dict(row) for row in rows]


def get_academic_task_by_id(task_id):
    """Return one academic task by ID, or None if not found."""
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM academic_tasks WHERE id = ?",
            (task_id,),
        ).fetchone()

        return dict(row) if row else None


def update_academic_task(
    task_id,
    title,
    due_date=None,
    category=None,
    status="Pending",
):
    """Update an existing academic task."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            UPDATE academic_tasks
            SET title = ?, due_date = ?, category = ?, status = ?
            WHERE id = ?
            """,
            (title, due_date, category, status, task_id),
        )

        return cursor.rowcount > 0


def delete_academic_task(task_id):
    """Delete an academic task by ID."""
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM academic_tasks WHERE id = ?",
            (task_id,),
        )

        return cursor.rowcount > 0


# JOB APPLICATION OPERATIONS

def add_application(
    company_name,
    role,
    status="Applied",
    applied_date=None,
    notes=None,
):
    """Add a job application and return its ID."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO applications
                (company_name, role, status, applied_date, notes)
            VALUES (?, ?, ?, ?, ?)
            """,
            (company_name, role, status, applied_date, notes),
        )
        return cursor.lastrowid


def get_applications(status=None):
    """Return all job applications, optionally filtered by status."""
    with get_connection() as conn:
        if status:
            rows = conn.execute(
                """
                SELECT * FROM applications
                WHERE status = ?
                ORDER BY id
                """,
                (status,),
            ).fetchall()
        else:
            rows = conn.execute(
                "SELECT * FROM applications ORDER BY id"
            ).fetchall()

        return [dict(row) for row in rows]


def update_application(
    application_id,
    company_name,
    role,
    status="Applied",
    applied_date=None,
    notes=None,
):
    """Update an existing job application."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            UPDATE applications
            SET company_name = ?, role = ?, status = ?,
                applied_date = ?, notes = ?
            WHERE id = ?
            """,
            (
                company_name,
                role,
                status,
                applied_date,
                notes,
                application_id,
            ),
        )

        return cursor.rowcount > 0


def delete_application(application_id):
    """Delete a job application by ID."""
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM applications WHERE id = ?",
            (application_id,),
        )

        return cursor.rowcount > 0

# SKILL OPERATIONS

def add_skill(skill_name, proficiency_level=None, target_role=None):
    """Save a skill and return its ID."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO skills (skill_name, proficiency_level, target_role)
            VALUES (?, ?, ?)
            """,
            (skill_name, proficiency_level, target_role),
        )
        return cursor.lastrowid


def get_skills():
    """Return all saved skills."""
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM skills ORDER BY id"
        ).fetchall()

        return [dict(row) for row in rows]


def update_skill(skill_id, skill_name, proficiency_level=None, target_role=None):
    """Update an existing skill."""
    with get_connection() as conn:
        cursor = conn.execute(
            """
            UPDATE skills
            SET skill_name = ?, proficiency_level = ?, target_role = ?
            WHERE id = ?
            """,
            (skill_name, proficiency_level, target_role, skill_id),
        )

        return cursor.rowcount > 0


def delete_skill(skill_id):
    """Delete a skill by ID."""
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM skills WHERE id = ?",
            (skill_id,),
        )

        return cursor.rowcount > 0
