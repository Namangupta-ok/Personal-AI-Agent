
import sys
from pathlib import Path

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.database.database import init_db, add_skill, get_skills


def test_skills():
    # Ensure the database tables exist
    init_db()

    # Add the sample skill only if it doesn't already exist
    existing_skills = get_skills()

    skill_exists = any(
        skill["skill_name"] == "Python"
        and skill["proficiency_level"] == "Beginner"
        and skill["target_role"] == "Software Developer"
        for skill in existing_skills
    )

    if not skill_exists:
        add_skill(
            skill_name="Python",
            proficiency_level="Beginner",
            target_role="Software Developer",
        )

    # Display saved skills
    print("\n--- Skills stored in database ---")

    for skill in get_skills():
        print(skill)

    print("\nSkills test completed successfully.")


if __name__ == "__main__":
    test_skills()
