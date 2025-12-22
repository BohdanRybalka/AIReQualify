"""
Use Case: Find Optimal Learning Path.

Core business logic for the system:
Given current profession and target profession, find the optimal
sequence of skills to learn for career transition.

This use case demonstrates the hybrid approach:
- Vector Space Model: Skill embeddings for similarity
- Graph Theory: A* pathfinding for optimal trajectory
"""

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
    """
    Finds optimal learning path between two professions.

    Algorithm:
    1. Load profession definitions (skill requirements)
    2. Identify skill gaps (target skills not in current skills)
    3. Find shortest path in knowledge graph
    4. Return detailed learning trajectory
    """

    def __init__(
        self,
        profession_repository: ProfessionRepository,
        knowledge_graph: KnowledgeGraph,
    ):
        """
        Initialize use case with dependencies.

        Args:
            profession_repository: Data access for professions
            knowledge_graph: Pre-built graph for pathfinding
        """
        self.profession_repository = profession_repository
        self.knowledge_graph = knowledge_graph
        self.pathfinder = LearningPathfinder(knowledge_graph)

    def execute(
        self,
        from_profession_id: UUID,
        to_profession_id: UUID,
    ) -> Optional[LearningPath]:
        """
        Find learning path between professions.

        Args:
            from_profession_id: Current profession
            to_profession_id: Target profession

        Returns:
            LearningPath with detailed trajectory, or None if no path exists

        Raises:
            ValueError: If professions not found
        """
        logger.info(
            f"Finding learning path: {from_profession_id} → {to_profession_id}"
        )

        # Step 1: Load professions
        from_profession = self.profession_repository.get_by_id(from_profession_id)
        to_profession = self.profession_repository.get_by_id(to_profession_id)

        if not from_profession:
            raise ValueError(f"Profession {from_profession_id} not found")
        if not to_profession:
            raise ValueError(f"Profession {to_profession_id} not found")

        logger.info(
            f"Transition: {from_profession.name} → {to_profession.name}"
        )

        # Step 2: Identify skill gaps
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

        # Step 3: Find path
        # Strategy: Find best path from any current skill to any missing skill
        learning_path = find_multi_skill_path(
            self.pathfinder,
            current_skill_ids,
            missing_skills if missing_skills else target_skill_ids,
        )

        if not learning_path:
            logger.warning("No learning path found")
            return None

        # Update profession IDs in path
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
        """
        Find direct path between two skills.

        Useful for micro-transitions or exploring skill relationships.

        Args:
            from_skill_id: Starting skill
            to_skill_id: Target skill

        Returns:
            LearningPath or None
        """
        logger.info(f"Finding skill path: {from_skill_id} → {to_skill_id}")

        path = self.pathfinder.find_path(from_skill_id, to_skill_id)

        return path
