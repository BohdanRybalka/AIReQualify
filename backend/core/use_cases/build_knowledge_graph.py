"""
Use Case: Build Knowledge Graph from Skills.

This use case orchestrates:
1. Loading skills from repository
2. Generating embeddings for skills
3. Constructing knowledge graph with edges

Clean Architecture: Use cases contain application-specific business logic,
coordinating between entities (domain) and infrastructure.
"""

import logging
from typing import List

from backend.core.domain.models import Skill
from backend.infrastructure.data.repositories import SkillRepository
from backend.infrastructure.ml.sentence_embedder import SkillEmbedder
from backend.infrastructure.graph.knowledge_graph import KnowledgeGraph

logger = logging.getLogger(__name__)


class BuildKnowledgeGraphUseCase:
    """
    Builds the complete knowledge graph for pathfinding.

    Process:
    1. Retrieve all skills from repository
    2. Generate embeddings (Vector Space Model component)
    3. Add skills to graph as nodes
    4. Create edges based on semantic similarity (Graph Theory component)
    5. Add prerequisite edges
    """

    def __init__(
        self,
        skill_repository: SkillRepository,
        embedder: SkillEmbedder,
    ):
        """
        Initialize use case with dependencies.

        Args:
            skill_repository: Data access for skills
            embedder: ML model for generating embeddings
        """
        self.skill_repository = skill_repository
        self.embedder = embedder

    def execute(self) -> KnowledgeGraph:
        """
        Execute the use case.

        Returns:
            KnowledgeGraph: Fully constructed graph ready for pathfinding

        Raises:
            ValueError: If no skills found in repository
        """
        logger.info("Building knowledge graph...")

        # Step 1: Load skills
        skills = self.skill_repository.get_all()
        if not skills:
            raise ValueError("No skills found in repository")

        logger.info(f"Loaded {len(skills)} skills from repository")

        # Step 2: Generate embeddings
        skills_with_embeddings = self._generate_embeddings(skills)

        # Step 3: Build graph
        graph = KnowledgeGraph()
        graph.add_skills_batch(skills_with_embeddings)

        # Step 4: Create semantic edges
        num_semantic_edges = graph.build_edges_semantic()
        logger.info(f"Created {num_semantic_edges} semantic edges")

        # Step 5: Add prerequisite edges
        num_prereq_edges = graph.add_prerequisite_edges()
        logger.info(f"Created {num_prereq_edges} prerequisite edges")

        # Log statistics
        stats = graph.get_graph_stats()
        logger.info(f"Knowledge graph built successfully: {stats}")

        return graph

    def _generate_embeddings(self, skills: List[Skill]) -> List[Skill]:
        """
        Generate embeddings for all skills.

        Uses batch encoding for efficiency.

        Args:
            skills: List of skills without embeddings

        Returns:
            List of skills with populated embedding field
        """
        logger.info("Generating embeddings...")

        # Prepare texts for batch encoding
        texts = [skill.get_embedding_text() for skill in skills]

        # Batch encode (much faster than individual encoding)
        embeddings = self.embedder.encode_batch(texts, batch_size=32)

        # Attach embeddings to skills
        for skill, embedding in zip(skills, embeddings):
            skill.embedding = embedding

        logger.info(f"Generated {len(embeddings)} embeddings")

        return skills
