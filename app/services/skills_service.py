
from app.database.database import (
    add_skill,
    get_skills,
    update_skill,
    delete_skill,
)


def create_skill(skill_name, proficiency_level=None, target_role=None):
    """Create and store a new skill."""

    if not skill_name or not skill_name.strip():
        raise ValueError("Skill name cannot be empty.")

    skill_name = skill_name.strip()

    add_skill(
        skill_name=skill_name,
        proficiency_level=proficiency_level,
        target_role=target_role,
    )

    return {
        "message": "Skill created successfully.",
        "skill_name": skill_name,
    }


def list_skills():
    """Return all stored skills."""
    return get_skills()


def update_skill_record(
    skill_id,
    skill_name,
    proficiency_level=None,
    target_role=None,
):
    """Update an existing skill."""

    if not skill_name or not skill_name.strip():
        raise ValueError("Skill name cannot be empty.")

    skill_name = skill_name.strip()

    updated = update_skill(
        skill_id=skill_id,
        skill_name=skill_name,
        proficiency_level=proficiency_level,
        target_role=target_role,
    )

    if not updated:
        raise ValueError("Skill not found.")

    return {"message": "Skill updated successfully."}


def remove_skill(skill_id):
    """Delete an existing skill."""

    deleted = delete_skill(skill_id)

    if not deleted:
        raise ValueError("Skill not found.")

    return {"message": "Skill deleted successfully."}


def get_skills_for_role(target_role):
    """Return skills associated with a particular target role."""

    if not target_role or not target_role.strip():
        raise ValueError("Target role cannot be empty.")

    skills = get_skills()

    return [
        skill
        for skill in skills
        if skill["target_role"]
        and skill["target_role"].lower() == target_role.strip().lower()
    ]
