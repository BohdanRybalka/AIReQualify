import logging
from typing import Optional, List
from uuid import UUID

from backend.core.domain.models import LearningPath, Profession
from backend.infrastructure.data.repositories import ProfessionRepository
from backend.infrastructure.graph.knowledge_graph import KnowledgeGraph
from backend.infrastructure.graph.pathfinding_algorithm import (
    LearningPathfinder,
    find_multi_skill_path,
)

logger = logging.getLogger(__name__)


class FindLearningPathUseCase:
    def __init__(
        self,
        profession_repository: ProfessionRepository,
        knowledge_graph: KnowledgeGraph,
    ):
        self.profession_repository = profession_repository
        self.knowledge_graph = knowledge_graph
        self.pathfinder = LearningPathfinder(knowledge_graph)

    def execute(
        self,
        from_profession_id: UUID,
        to_profession_id: UUID,
    ) -> Optional[LearningPath]:
        logger.info(
            f"Finding learning path: {from_profession_id} → {to_profession_id}"
        )

        from_profession = self.profession_repository.get_by_id(from_profession_id)
        to_profession = self.profession_repository.get_by_id(to_profession_id)

        if not from_profession:
            raise ValueError(f"Profession {from_profession_id} not found")
        if not to_profession:
            raise ValueError(f"Profession {to_profession_id} not found")

        logger.info(
            f"Transition: {from_profession.name} → {to_profession.name}"
        )

        current_skill_ids = list(from_profession.required_skills.keys())
        target_skill_ids = list(to_profession.required_skills.keys())

        missing_skills = [
            sid for sid in target_skill_ids if sid not in current_skill_ids
        ]

        logger.info(
            f"Current skills: {len(current_skill_ids)}, "
            f"Target skills: {len(target_skill_ids)}, "
            f"Gap: {len(missing_skills)}"
        )

        learning_path = find_multi_skill_path(
            self.pathfinder,
            current_skill_ids,
            missing_skills if missing_skills else target_skill_ids,
        )

        if not learning_path:
            logger.warning("No learning path found")
            return None

        learning_path.from_profession_id = from_profession_id
        learning_path.to_profession_id = to_profession_id

        logger.info(
            f"Learning path found: {len(learning_path.skill_sequence)} skills, "
            f"{learning_path.total_estimated_weeks:.1f} weeks, "
            f"coherence: {learning_path.semantic_coherence:.3f}"
        )

        return learning_path

    def find_skill_to_skill_path(
        self,
        from_skill_id: UUID,
        to_skill_id: UUID,
    ) -> Optional[LearningPath]:
        logger.info(f"Finding skill path: {from_skill_id} → {to_skill_id}")

        path = self.pathfinder.find_path(from_skill_id, to_skill_id)

        return path
