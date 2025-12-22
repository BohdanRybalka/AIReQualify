"""
Knowledge Graph Builder for Skill Relationships.

Graph Theory Foundation:
We model the skill space as a directed weighted graph G = (V, E, W) where:
- V (vertices): Set of all skills
- E (edges): Valid learning transitions between skills
- W (weights): Cost function for each transition

Edge Creation Strategy:
1. Semantic edges: Create edges between semantically similar skills
2. Prerequisite edges: Hard dependencies (e.g., "Basics" → "Advanced")
3. Domain edges: Skills within same category with lower weights

Weight Function (Multi-objective):
    w(s_i → s_j) = α × semantic_distance(s_i, s_j) +
                   β × complexity_penalty(s_j) +
                   γ × time_normalized(s_i → s_j)

    where α + β + γ = 1 (from config)

Scientific Rationale:
- Pure semantic similarity → may suggest impractical jumps
- Pure complexity → ignores semantic relevance
- Our hybrid → balances feasibility with semantic coherence
"""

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
    """
    Manages the skill knowledge graph using NetworkX.

    NetworkX choice rationale:
    - Industry standard for graph algorithms in Python
    - Efficient implementations of A*, Dijkstra, etc.
    - Rich visualization support (for thesis diagrams)
    - Used in 1000+ academic papers

    Graph properties:
    - Directed: Learning has direction (A→B ≠ B→A)
    - Weighted: Different transition costs
    - Potentially cyclic: Can revisit skills at higher levels
    """

    def __init__(self):
        """Initialize empty directed graph."""
        self.graph = nx.DiGraph()
        self.skills: Dict[UUID, Skill] = {}
        logger.info("Knowledge graph initialized")

    def add_skill(self, skill: Skill) -> None:
        """
        Add a skill as a node in the graph.

        Node attributes stored:
        - embedding: For similarity calculations
        - complexity: For weight calculation
        - category: For visualization grouping

        Args:
            skill: Skill domain model with embedding
        """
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
        """Add multiple skills efficiently."""
        for skill in skills:
            self.add_skill(skill)
        logger.info(f"Added {len(skills)} skills to graph")

    def build_edges_semantic(
        self,
        similarity_threshold: float = None,
        max_edges_per_node: int = 10,
    ) -> int:
        """
        Create edges based on semantic similarity.

        Algorithm:
        1. For each skill, find k most similar skills
        2. Create directed edges if similarity > threshold
        3. Calculate weights using multi-objective function

        Complexity: O(n² × d) where n = skills, d = embedding dimension
        Optimization: Use similarity_matrix for batch computation

        Args:
            similarity_threshold: Minimum similarity to create edge
                                 (default from config)
            max_edges_per_node: Limit outgoing edges to prevent dense graph

        Returns:
            int: Number of edges created

        Design decision:
        Why not create edges between ALL pairs?
        - Graph would be fully connected → O(n²) edges
        - Pathfinding becomes slower
        - Weak connections add noise
        Solution: Only keep strong semantic relationships
        """
        if similarity_threshold is None:
            similarity_threshold = settings.SIMILARITY_THRESHOLD

        edges_created = 0

        # Get all embeddings as matrix for efficient computation
        skill_ids = list(self.skills.keys())
        embeddings = np.array([
            self.skills[sid].embedding for sid in skill_ids
        ])

        # Compute pairwise similarity matrix
        similarity_matrix = SimilarityCalculator.similarity_matrix(embeddings)

        logger.info(
            f"Building semantic edges with threshold={similarity_threshold:.2f}"
        )

        for i, source_id in enumerate(skill_ids):
            source_skill = self.skills[source_id]

            # Get similarities for this skill (row i)
            similarities = similarity_matrix[i]

            # Find indices above threshold (excluding self)
            candidate_indices = [
                j for j in range(len(skill_ids))
                if j != i and similarities[j] >= similarity_threshold
            ]

            # Sort by similarity and take top k
            candidate_indices.sort(key=lambda j: similarities[j], reverse=True)
            selected_indices = candidate_indices[:max_edges_per_node]

            # Create edges
            for j in selected_indices:
                target_id = skill_ids[j]
                target_skill = self.skills[target_id]
                similarity = similarities[j]

                # Calculate edge weight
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
        """
        Add edges based on explicit prerequisites.

        These are "hard" dependencies with lower weights
        (preferred paths in learning).

        Returns:
            int: Number of prerequisite edges added
        """
        edges_created = 0

        for skill_id, skill in self.skills.items():
            for prereq_id in skill.prerequisites:
                if prereq_id in self.skills:
                    # Prerequisite edges have lower weight (preferred)
                    # Use high similarity (0.9) to indicate strong relationship
                    weight = self._calculate_edge_weight(
                        self.skills[prereq_id],
                        skill,
                        similarity=0.9,  # Strong relationship
                    ) * 0.7  # 30% discount for explicit prerequisites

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
        """
        Calculate edge weight using multi-objective cost function.

        This is the CORE SCIENTIFIC CONTRIBUTION of the system.

        Formula:
            w = α × d_semantic + β × p_complexity + γ × t_normalized

        Where:
            d_semantic = 1 - cosine_similarity(source, target)
                Range: [0, 2], lower is better

            p_complexity = complexity_penalty(target)
                Range: [0.5, 2.0], based on learning difficulty

            t_normalized = estimated_hours / 100
                Normalized time requirement

        Coefficients (from config):
            α = WEIGHT_SEMANTIC_DISTANCE (default: 0.5)
            β = WEIGHT_COMPLEXITY_PENALTY (default: 0.3)
            γ = WEIGHT_TIME_REQUIRED (default: 0.2)

        Args:
            source: Source skill
            target: Target skill
            similarity: Pre-computed cosine similarity

        Returns:
            float: Combined edge weight (lower = better path)

        Example:
            Python Basics → Python Advanced:
                - High similarity (0.85) → low semantic distance (0.15)
                - Medium complexity (1.0) → moderate penalty
                - 40 hours → 0.4 normalized
                Weight = 0.5×0.15 + 0.3×1.0 + 0.2×0.4 = 0.455

            Python → Java:
                - Low similarity (0.3) → high semantic distance (0.7)
                - Medium complexity (1.0)
                - 60 hours → 0.6 normalized
                Weight = 0.5×0.7 + 0.3×1.0 + 0.2×0.6 = 0.89
        """
        # Component 1: Semantic distance
        semantic_distance = 1.0 - similarity

        # Component 2: Complexity penalty
        complexity_penalty = target.complexity.to_penalty_score()

        # Component 3: Time requirement (normalized to [0, 2] range)
        # Assume max 200 hours for any single skill
        time_normalized = min(target.estimated_hours / 100.0, 2.0)

        # Multi-objective combination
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
        """
        Get all skills reachable from given skill with their weights.

        Args:
            skill_id: Source skill ID

        Returns:
            List of (neighbor_id, edge_weight) tuples
        """
        if skill_id not in self.graph:
            return []

        neighbors = [
            (neighbor, self.graph[skill_id][neighbor]['weight'])
            for neighbor in self.graph.neighbors(skill_id)
        ]
        return neighbors

    def get_graph_stats(self) -> Dict:
        """
        Get statistical information about the graph.

        Useful for thesis evaluation section.

        Returns:
            Dict with graph metrics
        """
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
        """
        Export graph in format suitable for frontend visualization.

        Returns:
            Dict with nodes and edges for React Flow
        """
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
