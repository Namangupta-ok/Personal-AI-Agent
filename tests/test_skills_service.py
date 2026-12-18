
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.services.skills_service import (
    create_skill,
    list_skills,
    get_skills_for_role,
)


def main():
    skill_name = "JavaScript"
    target_role = "Frontend Developer"

    existing_skills = list_skills()

    skill_exists = any(
        skill["skill_name"].lower() == skill_name.lower()
        and skill["target_role"] == target_role
        for skill in existing_skills
    )

    if skill_exists:
        print("Test skill already exists. Skipping insertion.")
    else:
        result = create_skill(
            skill_name=skill_name,
            proficiency_level="Beginner",
            target_role=target_role,
        )
        print(result)

    print("\n--- All Skills ---")
    for skill in list_skills():
        print(dict(skill))

    print("\n--- Skills for Frontend Developer ---")
    for skill in get_skills_for_role(target_role):
        print(dict(skill))


if __name__ == "__main__":
    main()
