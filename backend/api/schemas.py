"""
API Schemas (Request/Response models).

These Pydantic models define the API contract for the frontend.
They are separate from domain models to allow independent evolution
of API and business logic.

Benefits:
1. API versioning without changing domain
2. Automatic validation and documentation
3. Clear API contracts
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from uuid import UUID


# ============================================================================
# Skill Schemas
# ============================================================================

class SkillResponse(BaseModel):
    """Skill data returned to clients."""

    id: str  # UUID as string for JSON compatibility
    name: str
    description: str
    category: str
    complexity: str
    estimated_hours: int
    prerequisites: List[str] = []  # List of skill IDs

    class Config:
        json_schema_extra = {
            "example": {
                "id": "00000000-0000-0000-0000-000000000001",
                "name": "Python Programming",
                "description": "Core Python for data analysis...",
                "category": "programming",
                "complexity": "medium",
                "estimated_hours": 80,
                "prerequisites": [],
            }
        }


class SkillListResponse(BaseModel):
    """List of skills."""

    skills: List[SkillResponse]
    total: int


# ============================================================================
# Profession Schemas
# ============================================================================

class ProfessionResponse(BaseModel):
    """Profession data returned to clients."""

    id: str
    name: str
    description: str
    required_skills: dict[str, str]  # skill_id -> skill_level
    nice_to_have_skills: List[str]
    industry: str

    class Config:
        json_schema_extra = {
            "example": {
                "id": "10000000-0000-0000-0000-000000000001",
                "name": "Data Analyst",
                "description": "Analyzes data to provide insights...",
                "required_skills": {
                    "00000000-0000-0000-0000-000000000022": "advanced",
                    "00000000-0000-0000-0000-000000000023": "intermediate",
                },
                "nice_to_have_skills": [],
                "industry": "Data & Analytics",
            }
        }


class ProfessionListResponse(BaseModel):
    """List of professions."""

    professions: List[ProfessionResponse]
    total: int


# ============================================================================
# Learning Path Schemas
# ============================================================================

class SkillTransitionResponse(BaseModel):
    """Details of a single transition in the path."""

    from_skill_id: str
    from_skill_name: str
    to_skill_id: str
    to_skill_name: str
    semantic_distance: float = Field(..., description="0-2 scale, lower is better")
    complexity_penalty: float
    estimated_time_weeks: float
    combined_weight: float
    explanation: Optional[str] = None


class MilestoneResponse(BaseModel):
    """Progress milestone in learning path."""

    position: int
    skills: List[str]  # Skill IDs
    description: str


class LearningPathResponse(BaseModel):
    """Complete learning path with all details."""

    id: str
    from_profession_id: str
    from_profession_name: str
    to_profession_id: str
    to_profession_name: str
    skill_sequence: List[str]  # Skill IDs in order
    skill_details: List[SkillResponse]  # Full skill objects for display
    transitions: List[SkillTransitionResponse]
    total_estimated_weeks: float
    total_cost: float = Field(..., description="Lower is better")
    semantic_coherence: float = Field(
        ..., ge=0.0, le=1.0, description="0-1 scale, higher is better"
    )
    milestones: List[MilestoneResponse]

    class Config:
        json_schema_extra = {
            "example": {
                "id": "path-123",
                "from_profession_id": "prof-1",
                "from_profession_name": "Manual QA Engineer",
                "to_profession_id": "prof-2",
                "to_profession_name": "Automation QA Engineer",
                "skill_sequence": ["skill-1", "skill-2", "skill-3"],
                "total_estimated_weeks": 24.5,
                "total_cost": 3.45,
                "semantic_coherence": 0.78,
            }
        }


# ============================================================================
# Request Schemas
# ============================================================================

class FindPathRequest(BaseModel):
    """Request to find learning path between professions."""

    from_profession_id: str = Field(..., description="Current profession UUID")
    to_profession_id: str = Field(..., description="Target profession UUID")
    max_path_length: Optional[int] = Field(
        None, ge=2, le=20, description="Maximum number of skills in path"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "from_profession_id": "10000000-0000-0000-0000-000000000001",
                "to_profession_id": "10000000-0000-0000-0000-000000000002",
                "max_path_length": 10,
            }
        }


class FindSkillPathRequest(BaseModel):
    """Request to find path between two skills."""

    from_skill_id: str = Field(..., description="Starting skill UUID")
    to_skill_id: str = Field(..., description="Target skill UUID")
    max_path_length: Optional[int] = Field(None, ge=2, le=15)


# ============================================================================
# Graph Visualization Schemas
# ============================================================================

class GraphNodeResponse(BaseModel):
    """Node in knowledge graph for visualization."""

    id: str
    label: str  # Skill name
    category: str
    complexity: str


class GraphEdgeResponse(BaseModel):
    """Edge in knowledge graph for visualization."""

    source: str  # Source skill ID
    target: str  # Target skill ID
    weight: float
    similarity: float


class KnowledgeGraphResponse(BaseModel):
    """Full graph for visualization."""

    nodes: List[GraphNodeResponse]
    edges: List[GraphEdgeResponse]
    stats: dict

    class Config:
        json_schema_extra = {
            "example": {
                "nodes": [
                    {"id": "1", "label": "Python", "category": "programming", "complexity": "medium"}
                ],
                "edges": [
                    {"source": "1", "target": "2", "weight": 0.5, "similarity": 0.8}
                ],
                "stats": {"num_nodes": 28, "num_edges": 156},
            }
        }


# ============================================================================
# Error Schemas
# ============================================================================

class ErrorResponse(BaseModel):
    """Standard error response."""

    error: str
    detail: Optional[str] = None
    code: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "error": "Resource not found",
                "detail": "Profession with ID xyz not found",
                "code": "NOT_FOUND",
            }
        }
