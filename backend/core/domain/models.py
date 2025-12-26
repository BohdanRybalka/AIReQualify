from pydantic import BaseModel, Field, validator
from typing import Optional, List
from uuid import UUID, uuid4
import numpy as np

from .value_objects import (
    SkillLevel,
    SkillCategory,
    ComplexityLevel,
    LearningResource,
)


class Skill(BaseModel):
    id: UUID = Field(default_factory=uuid4, description="Unique identifier")
    name: str = Field(..., min_length=1, description="Skill name (e.g., 'Python Programming')")
    description: str = Field(
        ...,
        min_length=10,
        description="Detailed description for semantic embedding. "
        "Example: 'Python programming for data analysis, including pandas, numpy, and visualization libraries'",
    )
    category: SkillCategory = Field(..., description="Domain category")
    complexity: ComplexityLevel = Field(
        default=ComplexityLevel.MEDIUM,
        description="Intrinsic learning complexity",
    )
    estimated_hours: int = Field(
        default=40,
        ge=1,
        description="Estimated learning time in hours",
    )
    prerequisites: List[UUID] = Field(
        default_factory=list,
        description="Required skills before learning this one (hard dependencies)",
    )

    embedding: Optional[np.ndarray] = Field(
        default=None,
        exclude=True,
        description="384-dimensional vector representation from sentence-transformers",
    )

    class Config:
        arbitrary_types_allowed = True

    @validator("description")
    def description_must_be_meaningful(cls, v):
        if len(v.split()) < 5:
            raise ValueError("Description must contain at least 5 words for semantic analysis")
        return v

    def get_embedding_text(self) -> str:
        return f"{self.category.value}: {self.name}. {self.description}"


class Profession(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    name: str = Field(..., description="Job title (e.g., 'Senior Data Analyst')")
    description: str = Field(..., description="Role overview and responsibilities")
    required_skills: dict[UUID, SkillLevel] = Field(
        ...,
        description="Map of skill_id -> required proficiency level",
    )
    nice_to_have_skills: List[UUID] = Field(
        default_factory=list,
        description="Optional skills that enhance performance",
    )
    industry: str = Field(default="General", description="Industry context (e.g., 'FinTech', 'Healthcare')")

    @validator("required_skills")
    def must_have_skills(cls, v):
        if not v:
            raise ValueError("Profession must require at least one skill")
        return v


class SkillTransition(BaseModel):
    from_skill_id: UUID
    to_skill_id: UUID
    semantic_distance: float = Field(
        ...,
        ge=0.0,
        le=2.0,
        description="1 - cosine_similarity(embedding_from, embedding_to)",
    )
    complexity_penalty: float = Field(
        ...,
        ge=0.0,
        description="Penalty based on target skill complexity",
    )
    estimated_time_weeks: float = Field(
        ...,
        ge=0.1,
        description="Estimated learning time in weeks",
    )
    combined_weight: float = Field(
        ...,
        ge=0.0,
        description="Final edge weight for pathfinding algorithm",
    )
    explanation: Optional[str] = Field(
        default=None,
        description="Human-readable explanation of why this transition makes sense",
    )


class LearningPath(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    from_profession_id: UUID
    to_profession_id: UUID
    skill_sequence: List[UUID] = Field(
        ...,
        min_items=1,
        description="Ordered list of skill IDs to learn",
    )
    transitions: List[SkillTransition] = Field(
        default_factory=list,
        description="Detailed edge information for each step",
    )
    total_estimated_weeks: float = Field(..., ge=0.0)
    total_cost: float = Field(
        ...,
        ge=0.0,
        description="Sum of all edge weights (lower = better path)",
    )
    semantic_coherence: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Average cosine similarity between consecutive skills (higher = smoother learning curve)",
    )
    milestones: List[dict] = Field(
        default_factory=list,
        description="Key checkpoints in the learning journey",
    )

    @validator("skill_sequence")
    def path_not_empty(cls, v):
        if not v:
            raise ValueError("Learning path must contain at least one skill")
        return v


class UserProfile(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    current_profession_id: Optional[UUID] = None
    target_profession_id: Optional[UUID] = None
    acquired_skills: dict[UUID, SkillLevel] = Field(
        default_factory=dict,
        description="Skills user already has with proficiency levels",
    )
    in_progress_skills: List[UUID] = Field(
        default_factory=list,
        description="Skills currently being learned",
    )
    available_hours_per_week: float = Field(
        default=10.0,
        ge=1.0,
        le=168.0,
        description="Time commitment for learning",
    )
