import sqlite3

DB_NAME = "agent_memory.db"

def test_insert_and_fetch():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # 1. Insert a sample academic task (like an MCA assignment)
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