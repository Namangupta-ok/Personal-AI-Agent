import sqlite3

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DB_NAME = PROJECT_ROOT / "agent_memory.db"

def init_db():
    """Ensures tables are created before inserting or querying."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS academic_tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            due_date TEXT,
            category TEXT,
            status TEXT DEFAULT 'Pending'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            role TEXT NOT NULL,
            status TEXT DEFAULT 'Applied',
            applied_date TEXT,
            notes TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS skills (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            skill_name TEXT NOT NULL,
            proficiency_level TEXT,
            target_role TEXT
        )
    """)

    conn.commit()
    conn.close()

def test_insert_and_fetch():
    # Automatically create tables if they are missing
    init_db()

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 1. Insert a sample academic task
    cursor.execute("""
        INSERT INTO academic_tasks (title, due_date, category, status)
        VALUES (?, ?, ?, ?)
    """, ("Complete Data Structures Assignment 1", "2026-11-15", "Assignment", "Pending"))

    # 2. Insert a sample placement application
    cursor.execute("""
        INSERT INTO applications (company_name, role, status, applied_date, notes)
        VALUES (?, ?, ?, ?, ?)
    """, ("TechCorp", "Software Engineer Intern", "Applied", "2026-10-31", "Applied via campus portal"))

    conn.commit()

    # 3. Fetch and print all academic tasks
    print("--- 📚 Academic Tasks in Memory ---")
    cursor.execute("SELECT * FROM academic_tasks")
    for row in cursor.fetchall():
        print(row)

    # 4. Fetch and print all applications
    print("\n--- 💼 Job Applications in Memory ---")
    cursor.execute("SELECT * FROM applications")
    for row in cursor.fetchall():
        print(row)

    conn.close()

if __name__ == "__main__":
    test_insert_and_fetch()