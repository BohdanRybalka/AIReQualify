from typing import List, Optional, Dict
from uuid import UUID
from abc import ABC, abstractmethod

from backend.core.domain.models import Skill, Profession
from backend.infrastructure.data import mock_data


class SkillRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[Skill]:
        pass

    @abstractmethod
    def get_by_id(self, skill_id: UUID) -> Optional[Skill]:
        pass

    @abstractmethod
    def get_by_category(self, category: str) -> List[Skill]:
        pass

    @abstractmethod
    def save(self, skill: Skill) -> Skill:
        pass


class ProfessionRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[Profession]:
        pass

    @abstractmethod
    def get_by_id(self, profession_id: UUID) -> Optional[Profession]:
        pass

    @abstractmethod
    def save(self, profession: Profession) -> Profession:
        pass


class InMemorySkillRepository(SkillRepository):
    def __init__(self):
        self._skills: Dict[UUID, Skill] = {}
        self._load_mock_data()

    def _load_mock_data(self):
        skills = mock_data.get_all_skills()
        self._skills = {skill.id: skill for skill in skills}

    def get_all(self) -> List[Skill]:
        return list(self._skills.values())

    def get_by_id(self, skill_id: UUID) -> Optional[Skill]:
        return self._skills.get(skill_id)

    def get_by_category(self, category: str) -> List[Skill]:
        return [
            skill for skill in self._skills.values()
            if skill.category.value == category
        ]

    def save(self, skill: Skill) -> Skill:
        self._skills[skill.id] = skill
        return skill


class InMemoryProfessionRepository(ProfessionRepository):
    def __init__(self):
        self._professions: Dict[UUID, Profession] = {}
        self._load_mock_data()

    def _load_mock_data(self):
        professions = mock_data.get_all_professions()
        self._professions = {prof.id: prof for prof in professions}

    def get_all(self) -> List[Profession]:
        return list(self._professions.values())

    def get_by_id(self, profession_id: UUID) -> Optional[Profession]:
        return self._professions.get(profession_id)

    def save(self, profession: Profession) -> Profession:
        self._professions[profession.id] = profession
        return profession


_skill_repository: Optional[SkillRepository] = None
_profession_repository: Optional[ProfessionRepository] = None


def get_skill_repository() -> SkillRepository:
    global _skill_repository
    if _skill_repository is None:
        _skill_repository = InMemorySkillRepository()
    return _skill_repository


def get_profession_repository() -> ProfessionRepository:
    global _profession_repository
    if _profession_repository is None:
        _profession_repository = InMemoryProfessionRepository()
    return _profession_repository
