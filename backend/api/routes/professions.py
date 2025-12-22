"""
API Routes for Professions.

Endpoints:
- GET /professions: List all professions
- GET /professions/{id}: Get specific profession
"""

from fastapi import APIRouter, HTTPException, Depends
from uuid import UUID

from backend.api.schemas import (
    ProfessionResponse,
    ProfessionListResponse,
    ErrorResponse,
)
from backend.infrastructure.data.repositories import (
    ProfessionRepository,
    get_profession_repository,
)
from backend.core.domain.models import Profession

router = APIRouter(prefix="/professions", tags=["Professions"])


def profession_to_response(profession: Profession) -> ProfessionResponse:
    """Convert domain model to API response."""
    return ProfessionResponse(
        id=str(profession.id),
        name=profession.name,
        description=profession.description,
        required_skills={
            str(skill_id): level.value
            for skill_id, level in profession.required_skills.items()
        },
        nice_to_have_skills=[str(sid) for sid in profession.nice_to_have_skills],
        industry=profession.industry,
    )


@router.get(
    "",
    response_model=ProfessionListResponse,
    summary="List all professions",
)
def list_professions(
    repository: ProfessionRepository = Depends(get_profession_repository),
) -> ProfessionListResponse:
    """
    Get all professions.

    Returns:
        ProfessionListResponse: List of all professions
    """
    professions = repository.get_all()
    profession_responses = [profession_to_response(p) for p in professions]

    return ProfessionListResponse(
        professions=profession_responses,
        total=len(profession_responses),
    )


@router.get(
    "/{profession_id}",
    response_model=ProfessionResponse,
    responses={404: {"model": ErrorResponse}},
    summary="Get profession by ID",
)
def get_profession(
    profession_id: str,
    repository: ProfessionRepository = Depends(get_profession_repository),
) -> ProfessionResponse:
    """
    Get specific profession by ID.

    Args:
        profession_id: UUID of the profession

    Returns:
        ProfessionResponse: Profession details

    Raises:
        HTTPException: 404 if profession not found
    """
    try:
        profession_uuid = UUID(profession_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")

    profession = repository.get_by_id(profession_uuid)

    if not profession:
        raise HTTPException(
            status_code=404,
            detail=f"Profession with ID {profession_id} not found",
        )

    return profession_to_response(profession)
