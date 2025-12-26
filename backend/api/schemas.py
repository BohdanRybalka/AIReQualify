from pydantic import BaseModel, Field
from typing import List, Optional
from uuid import UUID


class SkillResponse(BaseModel):
    id: str
    name: str
    description: str
    category: str
    complexity: str
    estimated_hours: int
    prerequisites: List[str] = []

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
    skills: List[SkillResponse]
    total: int


class ProfessionResponse(BaseModel):
    id: str
    name: str
    description: str
    required_skills: dict[str, str]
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
    professions: List[ProfessionResponse]
    total: int


class SkillTransitionResponse(BaseModel):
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
    position: int
    skills: List[str]
    description: str


class LearningPathResponse(BaseModel):
    id: str
    from_profession_id: str
    from_profession_name: str
    to_profession_id: str
    to_profession_name: str
    skill_sequence: List[str]
    skill_details: List[SkillResponse]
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


class FindPathRequest(BaseModel):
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
    from_skill_id: str = Field(..., description="Starting skill UUID")
    to_skill_id: str = Field(..., description="Target skill UUID")
    max_path_length: Optional[int] = Field(None, ge=2, le=15)


class GraphNodeResponse(BaseModel):
    id: str
    label: str
    category: str
    complexity: str


class GraphEdgeResponse(BaseModel):
    source: str
    target: str
    weight: float
    similarity: float


class KnowledgeGraphResponse(BaseModel):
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


class ErrorResponse(BaseModel):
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
