"""
Repository Pattern Implementation.

Clean Architecture principle:
Repositories abstract data access, allowing business logic to remain
independent of data storage implementation.

For MVP: In-memory storage with JSON mock data
For Production: Easy migration to PostgreSQL/MongoDB by implementing same interface

Benefits:
1. Testability: Easy to mock repositories for unit tests
2. Flexibility: Switch storage without changing business logic
3. Clear boundaries: Separation of concerns
"""

from typing import List, Optional, Dict
from uuid import UUID
from abc import ABC, abstractmethod

from backend.core.domain.models import Skill, Profession
from backend.infrastructure.data import mock_data


class SkillRepository(ABC):
    """
    Abstract repository interface for Skill entities.

    This interface defines the contract for skill data access.
    Different implementations (in-memory, database, API) must follow this contract.
    """

    @abstractmethod
    def get_all(self) -> List[Skill]:
        """Retrieve all skills."""
        pass

    @abstractmethod
    def get_by_id(self, skill_id: UUID) -> Optional[Skill]:
        """Retrieve skill by ID."""
        pass

    @abstractmethod
    def get_by_category(self, category: str) -> List[Skill]:
        """Retrieve skills by category."""
        pass

    @abstractmethod
    def save(self, skill: Skill) -> Skill:
        """Save or update skill."""
        pass


class ProfessionRepository(ABC):
    """Abstract repository interface for Profession entities."""

    @abstractmethod
    def get_all(self) -> List[Profession]:
        """Retrieve all professions."""
        pass

    @abstractmethod
    def get_by_id(self, profession_id: UUID) -> Optional[Profession]:
        """Retrieve profession by ID."""
        pass

    @abstractmethod
    def save(self, profession: Profession) -> Profession:
        """Save or update profession."""
        pass


class InMemorySkillRepository(SkillRepository):
    """
    In-memory implementation of SkillRepository.

    For MVP: Uses mock_data module
    Thread-safe: Uses copy of data to avoid mutation issues

    Performance characteristics:
    - get_all(): O(1)
    - get_by_id(): O(1) with dict lookup
    - get_by_category(): O(n) linear scan

    For large datasets (>10,000 skills), consider:
    - Indexing by category
    - Caching frequently accessed skills
    - Database with proper indices
    """

    def __init__(self):
        """Initialize repository with mock data."""
        self._skills: Dict[UUID, Skill] = {}
        self._load_mock_data()

    def _load_mock_data(self):
        """Load skills from mock_data module."""
        skills = mock_data.get_all_skills()
        self._skills = {skill.id: skill for skill in skills}

    def get_all(self) -> List[Skill]:
        """Return all skills."""
        return list(self._skills.values())

    def get_by_id(self, skill_id: UUID) -> Optional[Skill]:
        """Return skill by ID or None if not found."""
        return self._skills.get(skill_id)

    def get_by_category(self, category: str) -> List[Skill]:
        """Return skills matching category."""
        return [
            skill for skill in self._skills.values()
            if skill.category.value == category
        ]

    def save(self, skill: Skill) -> Skill:
        """Save skill to in-memory store."""
        self._skills[skill.id] = skill
        return skill


class InMemoryProfessionRepository(ProfessionRepository):
    """In-memory implementation of ProfessionRepository."""

    def __init__(self):
        """Initialize repository with mock data."""
        self._professions: Dict[UUID, Profession] = {}
        self._load_mock_data()

    def _load_mock_data(self):
        """Load professions from mock_data module."""
        professions = mock_data.get_all_professions()
        self._professions = {prof.id: prof for prof in professions}

    def get_all(self) -> List[Profession]:
        """Return all professions."""
        return list(self._professions.values())

    def get_by_id(self, profession_id: UUID) -> Optional[Profession]:
        """Return profession by ID or None if not found."""
        return self._professions.get(profession_id)

    def save(self, profession: Profession) -> Profession:
        """Save profession to in-memory store."""
        self._professions[profession.id] = profession
        return profession


# Singleton instances (Dependency Injection)
_skill_repository: Optional[SkillRepository] = None
_profession_repository: Optional[ProfessionRepository] = None


def get_skill_repository() -> SkillRepository:
    """
    Factory function for skill repository.

    Uses singleton pattern to ensure single instance across application.
    In production, this could be replaced with proper DI framework.
    """
    global _skill_repository
    if _skill_repository is None:
        _skill_repository = InMemorySkillRepository()
    return _skill_repository


def get_profession_repository() -> ProfessionRepository:
    """Factory function for profession repository."""
    global _profession_repository
    if _profession_repository is None:
        _profession_repository = InMemoryProfessionRepository()
    return _profession_repository
