import logging
from typing import List

from backend.core.domain.models import Skill
from backend.infrastructure.data.repositories import SkillRepository
from backend.infrastructure.ml.sentence_embedder import SkillEmbedder
from backend.infrastructure.graph.knowledge_graph import KnowledgeGraph

logger = logging.getLogger(__name__)


class BuildKnowledgeGraphUseCase:
    def __init__(
        self,
        skill_repository: SkillRepository,
        embedder: SkillEmbedder,
    ):
        self.skill_repository = skill_repository
        self.embedder = embedder

    def execute(self) -> KnowledgeGraph:
        logger.info("Building knowledge graph...")

        skills = self.skill_repository.get_all()
        if not skills:
            raise ValueError("No skills found in repository")

        logger.info(f"Loaded {len(skills)} skills from repository")

        skills_with_embeddings = self._generate_embeddings(skills)

        graph = KnowledgeGraph()
        graph.add_skills_batch(skills_with_embeddings)

        num_semantic_edges = graph.build_edges_semantic()
        logger.info(f"Created {num_semantic_edges} semantic edges")

        num_prereq_edges = graph.add_prerequisite_edges()
        logger.info(f"Created {num_prereq_edges} prerequisite edges")

        stats = graph.get_graph_stats()
        logger.info(f"Knowledge graph built successfully: {stats}")

        return graph

    def _generate_embeddings(self, skills: List[Skill]) -> List[Skill]:
        logger.info("Generating embeddings...")

        texts = [skill.get_embedding_text() for skill in skills]

        embeddings = self.embedder.encode_batch(texts, batch_size=32)

        for skill, embedding in zip(skills, embeddings):
            skill.embedding = embedding

        logger.info(f"Generated {len(embeddings)} embeddings")

        return skills
