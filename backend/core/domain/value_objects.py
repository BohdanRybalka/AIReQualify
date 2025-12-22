"""
Value Objects for the domain model.

Value Objects are immutable objects that represent concepts in the domain
without identity. They are compared by their values, not by identity.

This follows Domain-Driven Design (DDD) principles for clean architecture.
"""

from enum import Enum
from typing import Optional


class SkillLevel(str, Enum):
    """
    Represents the proficiency level required for a skill.

    This enum is used to:
    1. Assess current user competency
    2. Define target competency for career transition
    3. Calculate learning complexity penalties in the pathfinding algorithm

    Scientific rationale: Based on Dreyfus model of skill acquisition
    (Novice → Advanced Beginner → Competent → Proficient → Expert)
    """

    BEGINNER = "beginner"  # 0-6 months experience
    INTERMEDIATE = "intermediate"  # 6-18 months experience
    ADVANCED = "advanced"  # 18-36 months experience
    EXPERT = "expert"  # 36+ months experience

    def to_numeric(self) -> int:
        """
        Convert skill level to numeric value for mathematical operations.

        Returns:
            int: 1-4 scale for complexity calculations
        """
        mapping = {
            SkillLevel.BEGINNER: 1,
            SkillLevel.INTERMEDIATE: 2,
            SkillLevel.ADVANCED: 3,
            SkillLevel.EXPERT: 4,
        }
        return mapping[self]

    @classmethod
    def from_numeric(cls, value: int) -> "SkillLevel":
        """Create SkillLevel from numeric value."""
        mapping = {1: cls.BEGINNER, 2: cls.INTERMEDIATE, 3: cls.ADVANCED, 4: cls.EXPERT}
        return mapping.get(value, cls.BEGINNER)


class SkillCategory(str, Enum):
    """
    Categorization of skills by domain.

    Purpose:
    - Domain filtering for relevant skills
    - Visualization grouping in the knowledge graph
    - Contextual embeddings (skills in same category are semantically closer)
    """

    PROGRAMMING = "programming"
    DATA_SCIENCE = "data_science"
    CLOUD_INFRASTRUCTURE = "cloud_infrastructure"
    TESTING = "testing"
    DATABASES = "databases"
    DEVOPS = "devops"
    SOFT_SKILLS = "soft_skills"
    DOMAIN_KNOWLEDGE = "domain_knowledge"
    TOOLS = "tools"


class ComplexityLevel(str, Enum):
    """
    Learning complexity independent of current skill level.

    Example: "Kubernetes" has HIGH complexity even for intermediate developers
             "HTML Basics" has LOW complexity for anyone

    Used in: Complexity penalty calculation in edge weights
    """

    LOW = "low"  # 1-2 weeks to learn
    MEDIUM = "medium"  # 1-2 months to learn
    HIGH = "high"  # 3-6 months to learn
    VERY_HIGH = "very_high"  # 6+ months to learn

    def to_penalty_score(self) -> float:
        """
        Convert complexity to penalty score for graph edge weights.

        Higher complexity = higher penalty = less preferred path
        (unless it's necessary for the goal)

        Returns:
            float: Penalty multiplier (0.5 to 2.0)
        """
        mapping = {
            ComplexityLevel.LOW: 0.5,
            ComplexityLevel.MEDIUM: 1.0,
            ComplexityLevel.HIGH: 1.5,
            ComplexityLevel.VERY_HIGH: 2.0,
        }
        return mapping[self]


class LearningResource(str, Enum):
    """
    Types of learning resources available.

    For MVP: informational only
    For future: can be used to filter/recommend specific course types
    """

    COURSE = "course"
    BOOK = "book"
    DOCUMENTATION = "documentation"
    PRACTICE_PROJECT = "practice_project"
    BOOTCAMP = "bootcamp"
    CERTIFICATION = "certification"
