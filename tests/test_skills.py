import sqlite3

conn = sqlite3.connect("agent_memory.db")
cursor = conn.cursor()

cursor.execute("""
    INSERT INTO skills (skill_name, proficiency_level, target_role)
    VALUES (?, ?, ?)
""", ("Python", "Beginner", "Software Developer"))

conn.commit()

cursor.execute("SELECT * FROM skills")

print("Skills stored in database:")
for row in cursor.fetchall():
    print(row)

conn.close()