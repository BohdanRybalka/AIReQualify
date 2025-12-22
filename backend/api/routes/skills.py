"""
API Routes for Skills.

Endpoints:
- GET /skills: List all skills
- GET /skills/{id}: Get specific skill
- GET /skills/category/{category}: Filter by category
"""

from fastapi import APIRouter, HTTPException, Depends
from typing import List
from uuid import UUID

from backend.api.schemas import SkillResponse, SkillListResponse, ErrorResponse
from backend.infrastructure.data.repositories import (
    SkillRepository,
    get_skill_repository,
)
from backend.core.domain.models import Skill

router = APIRouter(prefix="/skills", tags=["Skills"])


def skill_to_response(skill: Skill) -> SkillResponse:
    """Convert domain model to API response."""
    return SkillResponse(
        id=str(skill.id),
        name=skill.name,
        description=skill.description,
        category=skill.category.value,
        complexity=skill.complexity.value,
        estimated_hours=skill.estimated_hours,
        prerequisites=[str(pid) for pid in skill.prerequisites],
    )


@router.get(
    "",
    response_model=SkillListResponse,
    summary="List all skills",
    description="Retrieve all available skills in the knowledge base",
)
def list_skills(
    repository: SkillRepository = Depends(get_skill_repository),
) -> SkillListResponse:
    """
    Get all skills.

    Returns:
        SkillListResponse: List of all skills with metadata
    """
    skills = repository.get_all()
    skill_responses = [skill_to_response(skill) for skill in skills]

    return SkillListResponse(
        skills=skill_responses,
        total=len(skill_responses),
    )


@router.get(
    "/{skill_id}",
    response_model=SkillResponse,
    responses={404: {"model": ErrorResponse}},
    summary="Get skill by ID",
)
def get_skill(
    skill_id: str,
    repository: SkillRepository = Depends(get_skill_repository),
) -> SkillResponse:
    """
    Get specific skill by ID.

    Args:
        skill_id: UUID of the skill

    Returns:
        SkillResponse: Skill details

    Raises:
        HTTPException: 404 if skill not found
    """
    try:
        skill_uuid = UUID(skill_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")

    skill = repository.get_by_id(skill_uuid)

    if not skill:
        raise HTTPException(
            status_code=404,
            detail=f"Skill with ID {skill_id} not found",
        )

    return skill_to_response(skill)


@router.get(
    "/category/{category}",
    response_model=SkillListResponse,
    summary="Filter skills by category",
)
def get_skills_by_category(
    category: str,
    repository: SkillRepository = Depends(get_skill_repository),
) -> SkillListResponse:
    """
    Get skills filtered by category.

    Args:
        category: Category name (e.g., 'programming', 'testing')

    Returns:
        SkillListResponse: Filtered skill list
    """
    skills = repository.get_by_category(category)
    skill_responses = [skill_to_response(skill) for skill in skills]

    return SkillListResponse(
        skills=skill_responses,
        total=len(skill_responses),
    )
