"""
Domain models for the Intelligent Reskilling Pathfinding system.

These models represent the core business entities and follow Clean Architecture
principles: they are independent of frameworks, UI, and databases.

Key entities:
- Skill: Atomic unit of knowledge/competency
- Profession: Collection of skills with level requirements
- LearningPath: Ordered sequence of skills to transition between professions
"""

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
    """
    Represents a single skill or competency.

    Design decisions:
    1. Immutable ID (UUID) for consistent graph node identification
    2. Rich description for semantic embedding generation
    3. Metadata for filtering and complexity calculation
    """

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

    # Cached embedding (populated by infrastructure layer)
    embedding: Optional[np.ndarray] = Field(
        default=None,
        exclude=True,
        description="384-dimensional vector representation from sentence-transformers",
    )

    class Config:
        arbitrary_types_allowed = True  # For numpy arrays

    @validator("description")
    def description_must_be_meaningful(cls, v):
        """Ensure description is detailed enough for good embeddings."""
        if len(v.split()) < 5:
            raise ValueError("Description must contain at least 5 words for semantic analysis")
        return v

    def get_embedding_text(self) -> str:
        """
        Generate text for embedding.

        Combines name, description, and category for richer semantic representation.
        This improves the quality of skill similarity calculations.
        """
        return f"{self.category.value}: {self.name}. {self.description}"


class Profession(BaseModel):
    """
    Represents a job role with required skills and proficiency levels.

    A profession is essentially a "skill profile" - it defines what competencies
    are needed and at what level to successfully perform the role.
    """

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
        """Ensure profession has at least one required skill."""
        if not v:
            raise ValueError("Profession must require at least one skill")
        return v


class SkillTransition(BaseModel):
    """
    Represents a weighted edge in the knowledge graph.

    Scientific contribution: Multi-objective edge weight combining:
    1. Semantic distance (from vector space model)
    2. Complexity penalty (learning difficulty)
    3. Time requirement (practical constraint)

    Weight formula:
    w = α × semantic_distance + β × complexity_penalty + γ × time_normalized
    where α + β + γ = 1
    """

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
    """
    Represents the output of the pathfinding algorithm.

    This is the main deliverable to the user: an ordered sequence of skills
    to learn for transitioning from current role to target role.
    """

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
        """Ensure path has at least one skill."""
        if not v:
            raise ValueError("Learning path must contain at least one skill")
        return v


class UserProfile(BaseModel):
    """
    User state for personalized pathfinding.

    For MVP: simple skill inventory
    For future: learning preferences, time constraints, budget, etc.
    """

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
