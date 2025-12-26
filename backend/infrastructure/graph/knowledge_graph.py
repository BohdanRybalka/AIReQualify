import networkx as nx
from typing import Dict, List, Tuple, Optional, Set
from uuid import UUID
import numpy as np
import logging

from backend.core.domain.models import Skill, SkillTransition
from backend.infrastructure.ml.similarity_calculator import SimilarityCalculator
from backend.config import settings

logger = logging.getLogger(__name__)


class KnowledgeGraph:
    def __init__(self):
        self.graph = nx.DiGraph()
        self.skills: Dict[UUID, Skill] = {}
        logger.info("Knowledge graph initialized")

    def add_skill(self, skill: Skill) -> None:
        self.skills[skill.id] = skill
        self.graph.add_node(
            skill.id,
            name=skill.name,
            embedding=skill.embedding,
            complexity=skill.complexity,
            category=skill.category,
            estimated_hours=skill.estimated_hours,
        )
        logger.debug(f"Added skill node: {skill.name} (ID: {skill.id})")

    def add_skills_batch(self, skills: List[Skill]) -> None:
        for skill in skills:
            self.add_skill(skill)
        logger.info(f"Added {len(skills)} skills to graph")

    def build_edges_semantic(
        self,
        similarity_threshold: float = None,
        max_edges_per_node: int = 10,
    ) -> int:
        if similarity_threshold is None:
            similarity_threshold = settings.SIMILARITY_THRESHOLD

        edges_created = 0

        skill_ids = list(self.skills.keys())
        embeddings = np.array([
            self.skills[sid].embedding for sid in skill_ids
        ])

        similarity_matrix = SimilarityCalculator.similarity_matrix(embeddings)

        logger.info(
            f"Building semantic edges with threshold={similarity_threshold:.2f}"
        )

        for i, source_id in enumerate(skill_ids):
            source_skill = self.skills[source_id]

            similarities = similarity_matrix[i]

            candidate_indices = [
                j for j in range(len(skill_ids))
                if j != i and similarities[j] >= similarity_threshold
            ]

            candidate_indices.sort(key=lambda j: similarities[j], reverse=True)
            selected_indices = candidate_indices[:max_edges_per_node]

            for j in selected_indices:
                target_id = skill_ids[j]
                target_skill = self.skills[target_id]
                similarity = similarities[j]

                weight = self._calculate_edge_weight(
                    source_skill, target_skill, similarity
                )

                self.graph.add_edge(
                    source_id,
                    target_id,
                    weight=weight,
                    semantic_similarity=similarity,
                    semantic_distance=1.0 - similarity,
                )
                edges_created += 1

        logger.info(f"Created {edges_created} semantic edges")
        return edges_created

    def add_prerequisite_edges(self) -> int:
        edges_created = 0

        for skill_id, skill in self.skills.items():
            for prereq_id in skill.prerequisites:
                if prereq_id in self.skills:
                    weight = self._calculate_edge_weight(
                        self.skills[prereq_id],
                        skill,
                        similarity=0.9,
                    ) * 0.7

                    self.graph.add_edge(
                        prereq_id,
                        skill_id,
                        weight=weight,
                        is_prerequisite=True,
                        semantic_similarity=0.9,
                    )
                    edges_created += 1
                else:
                    logger.warning(
                        f"Prerequisite {prereq_id} not found for skill {skill.name}"
                    )

        logger.info(f"Added {edges_created} prerequisite edges")
        return edges_created

    def _calculate_edge_weight(
        self, source: Skill, target: Skill, similarity: float
    ) -> float:
        semantic_distance = 1.0 - similarity

        complexity_penalty = target.complexity.to_penalty_score()

        time_normalized = min(target.estimated_hours / 100.0, 2.0)

        weight = (
            settings.WEIGHT_SEMANTIC_DISTANCE * semantic_distance +
            settings.WEIGHT_COMPLEXITY_PENALTY * complexity_penalty +
            settings.WEIGHT_TIME_REQUIRED * time_normalized
        )

        logger.debug(
            f"Edge weight {source.name} → {target.name}: {weight:.3f} "
            f"(sem: {semantic_distance:.3f}, complex: {complexity_penalty:.3f}, "
            f"time: {time_normalized:.3f})"
        )

        return weight

    def get_neighbors(self, skill_id: UUID) -> List[Tuple[UUID, float]]:
        if skill_id not in self.graph:
            return []

        neighbors = [
            (neighbor, self.graph[skill_id][neighbor]['weight'])
            for neighbor in self.graph.neighbors(skill_id)
        ]
        return neighbors

    def get_graph_stats(self) -> Dict:
        stats = {
            "num_nodes": self.graph.number_of_nodes(),
            "num_edges": self.graph.number_of_edges(),
            "avg_degree": sum(dict(self.graph.degree()).values()) / max(self.graph.number_of_nodes(), 1),
            "is_connected": nx.is_weakly_connected(self.graph),
            "num_connected_components": nx.number_weakly_connected_components(self.graph),
        }

        if stats["num_nodes"] > 0:
            stats["density"] = nx.density(self.graph)

        logger.info(f"Graph statistics: {stats}")
        return stats

    def export_for_visualization(self) -> Dict:
        nodes = [
            {
                "id": str(skill_id),
                "label": skill.name,
                "category": skill.category.value,
                "complexity": skill.complexity.value,
            }
            for skill_id, skill in self.skills.items()
        ]

        edges = [
            {
                "source": str(source),
                "target": str(target),
                "weight": data['weight'],
                "similarity": data.get('semantic_similarity', 0),
            }
            for source, target, data in self.graph.edges(data=True)
        ]

        return {"nodes": nodes, "edges": edges}
