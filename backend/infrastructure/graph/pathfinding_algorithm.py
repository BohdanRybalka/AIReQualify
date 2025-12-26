import heapq
from typing import Dict, List, Optional, Tuple, Set
from uuid import UUID
import numpy as np
import logging
from dataclasses import dataclass, field

from backend.core.domain.models import Skill, LearningPath, SkillTransition
from backend.infrastructure.ml.similarity_calculator import SimilarityCalculator
from backend.infrastructure.graph.knowledge_graph import KnowledgeGraph
from backend.config import settings

logger = logging.getLogger(__name__)


@dataclass(order=True)
class PriorityNode:
    f_score: float
    skill_id: UUID = field(compare=False)


class LearningPathfinder:
    def __init__(self, knowledge_graph: KnowledgeGraph):
        self.graph = knowledge_graph
        self.calculator = SimilarityCalculator()
        logger.info("Learning pathfinder initialized")

    def find_path(
        self,
        start_skill_id: UUID,
        goal_skill_id: UUID,
        max_length: int = None,
    ) -> Optional[LearningPath]:
        if max_length is None:
            max_length = settings.MAX_PATH_LENGTH

        if start_skill_id not in self.graph.skills:
            raise ValueError(f"Start skill {start_skill_id} not found in graph")
        if goal_skill_id not in self.graph.skills:
            raise ValueError(f"Goal skill {goal_skill_id} not found in graph")

        logger.info(
            f"Finding path: {self.graph.skills[start_skill_id].name} → "
            f"{self.graph.skills[goal_skill_id].name}"
        )

        path_ids, total_cost = self._a_star_search(
            start_skill_id, goal_skill_id, max_length
        )

        if path_ids is None:
            logger.warning("No path found between skills")
            return None

        learning_path = self._build_learning_path(
            path_ids, start_skill_id, goal_skill_id, total_cost
        )

        logger.info(
            f"Path found: {len(path_ids)} skills, "
            f"cost: {total_cost:.3f}, "
            f"coherence: {learning_path.semantic_coherence:.3f}"
        )

        return learning_path

    def _a_star_search(
        self,
        start: UUID,
        goal: UUID,
        max_length: int,
    ) -> Tuple[Optional[List[UUID]], float]:
        open_set: List[PriorityNode] = []
        closed_set: Set[UUID] = set()
        came_from: Dict[UUID, UUID] = {}
        g_score: Dict[UUID, float] = {start: 0.0}
        f_score: Dict[UUID, float] = {}

        start_heuristic = self._heuristic(start, goal)
        f_score[start] = start_heuristic

        heapq.heappush(open_set, PriorityNode(f_score[start], start))

        iterations = 0
        max_iterations = 10000

        while open_set and iterations < max_iterations:
            iterations += 1

            current_node = heapq.heappop(open_set)
            current = current_node.skill_id

            if current == goal:
                path = self._reconstruct_path(came_from, current, start)
                logger.debug(f"Path found in {iterations} iterations")
                return path, g_score[current]

            closed_set.add(current)

            for neighbor, edge_weight in self.graph.get_neighbors(current):
                if neighbor in closed_set:
                    continue

                tentative_g_score = g_score[current] + edge_weight

                path_length = self._get_path_length(came_from, current) + 1
                if path_length >= max_length:
                    continue

                if neighbor in g_score and tentative_g_score >= g_score[neighbor]:
                    continue

                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score

                h_score = self._heuristic(neighbor, goal)
                f_score[neighbor] = (
                    g_score[neighbor] +
                    settings.HEURISTIC_WEIGHT * h_score
                )

                heapq.heappush(open_set, PriorityNode(f_score[neighbor], neighbor))

        logger.warning(
            f"No path found after {iterations} iterations "
            f"(max_length: {max_length})"
        )
        return None, 0.0

    def _heuristic(self, current_id: UUID, goal_id: UUID) -> float:
        current_skill = self.graph.skills[current_id]
        goal_skill = self.graph.skills[goal_id]

        if current_skill.embedding is None or goal_skill.embedding is None:
            logger.warning("Embeddings not available, using zero heuristic")
            return 0.0

        heuristic_value = self.calculator.semantic_distance(
            current_skill.embedding,
            goal_skill.embedding,
        )

        return heuristic_value

    def _reconstruct_path(
        self, came_from: Dict[UUID, UUID], current: UUID, start: UUID
    ) -> List[UUID]:
        path = [current]
        while current in came_from:
            current = came_from[current]
            path.append(current)

        path.reverse()
        return path

    def _get_path_length(self, came_from: Dict[UUID, UUID], current: UUID) -> int:
        length = 0
        while current in came_from:
            current = came_from[current]
            length += 1
        return length

    def _build_learning_path(
        self,
        path_ids: List[UUID],
        start_id: UUID,
        goal_id: UUID,
        total_cost: float,
    ) -> LearningPath:
        transitions = []
        total_weeks = 0.0
        embeddings = []

        for i in range(len(path_ids) - 1):
            from_id = path_ids[i]
            to_id = path_ids[i + 1]

            from_skill = self.graph.skills[from_id]
            to_skill = self.graph.skills[to_id]

            edge_data = self.graph.graph[from_id][to_id]

            semantic_dist = self.calculator.semantic_distance(
                from_skill.embedding, to_skill.embedding
            )

            weeks = to_skill.estimated_hours / 10.0
            total_weeks += weeks

            transition = SkillTransition(
                from_skill_id=from_id,
                to_skill_id=to_id,
                semantic_distance=semantic_dist,
                complexity_penalty=to_skill.complexity.to_penalty_score(),
                estimated_time_weeks=weeks,
                combined_weight=edge_data['weight'],
                explanation=f"Learn {to_skill.name} (builds on {from_skill.name})",
            )
            transitions.append(transition)
            embeddings.append(to_skill.embedding)

        coherence = self.calculator.calculate_coherence(embeddings)

        milestones = self._create_milestones(path_ids)

        learning_path = LearningPath(
            from_profession_id=start_id,
            to_profession_id=goal_id,
            skill_sequence=path_ids,
            transitions=transitions,
            total_estimated_weeks=total_weeks,
            total_cost=total_cost,
            semantic_coherence=coherence,
            milestones=milestones,
        )

        return learning_path

    def _create_milestones(self, path_ids: List[UUID]) -> List[dict]:
        milestones = []
        milestone_interval = 3

        for i in range(0, len(path_ids), milestone_interval):
            end_idx = min(i + milestone_interval, len(path_ids))
            milestone_skills = path_ids[i:end_idx]

            milestone = {
                "position": i,
                "skills": [str(sid) for sid in milestone_skills],
                "description": f"Milestone {len(milestones) + 1}: "
                              f"{self.graph.skills[milestone_skills[0]].name} → "
                              f"{self.graph.skills[milestone_skills[-1]].name}",
            }
            milestones.append(milestone)

        return milestones


def find_multi_skill_path(
    pathfinder: LearningPathfinder,
    start_skills: List[UUID],
    goal_skills: List[UUID],
) -> Optional[LearningPath]:
    best_path = None
    best_cost = float('inf')

    for start_id in start_skills:
        for goal_id in goal_skills:
            path = pathfinder.find_path(start_id, goal_id)
            if path and path.total_cost < best_cost:
                best_path = path
                best_cost = path.total_cost

    return best_path
