
from datetime import date
from pydantic import BaseModel, Field


class AcademicTaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    due_date: date | None = None
    category: str | None = Field(default=None, max_length=100)
    status: str = Field(default="Pending", max_length=50)


class AcademicTaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    due_date: date | None = None
    category: str | None = Field(default=None, max_length=100)
    status: str = Field(default="Pending", max_length=50)


class ApplicationCreate(BaseModel):
    company_name: str = Field(min_length=1, max_length=200)
    role: str = Field(min_length=1, max_length=200)
    status: str = Field(default="Applied", max_length=50)
    applied_date: date | None = None
    notes: str | None = None


class ApplicationUpdate(BaseModel):
    company_name: str = Field(min_length=1, max_length=200)
    role: str = Field(min_length=1, max_length=200)
    status: str = Field(default="Applied", max_length=50)
    applied_date: date | None = None
    notes: str | None = None


class SkillCreate(BaseModel):
    skill_name: str = Field(min_length=1, max_length=100)
    proficiency_level: str | None = Field(default=None, max_length=50)
    target_role: str | None = Field(default=None, max_length=100)


class SkillUpdate(BaseModel):
    skill_name: str = Field(min_length=1, max_length=100)
    proficiency_level: str | None = Field(default=None, max_length=50)
    target_role: str | None = Field(default=None, max_length=100)
