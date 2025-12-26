from enum import Enum
from typing import Optional


class SkillLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    EXPERT = "expert"

    def to_numeric(self) -> int:
        mapping = {
            SkillLevel.BEGINNER: 1,
            SkillLevel.INTERMEDIATE: 2,
            SkillLevel.ADVANCED: 3,
            SkillLevel.EXPERT: 4,
        }
        return mapping[self]

    @classmethod
    def from_numeric(cls, value: int) -> "SkillLevel":
        mapping = {1: cls.BEGINNER, 2: cls.INTERMEDIATE, 3: cls.ADVANCED, 4: cls.EXPERT}
        return mapping.get(value, cls.BEGINNER)


class SkillCategory(str, Enum):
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
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    VERY_HIGH = "very_high"

    def to_penalty_score(self) -> float:
        mapping = {
            ComplexityLevel.LOW: 0.5,
            ComplexityLevel.MEDIUM: 1.0,
            ComplexityLevel.HIGH: 1.5,
            ComplexityLevel.VERY_HIGH: 2.0,
        }
        return mapping[self]


class LearningResource(str, Enum):
    COURSE = "course"
    BOOK = "book"
    DOCUMENTATION = "documentation"
    PRACTICE_PROJECT = "practice_project"
    BOOTCAMP = "bootcamp"
    CERTIFICATION = "certification"
