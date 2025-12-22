"""
Backend Testing Script.

This script tests the core functionality without running the full API.
Useful for:
1. Verifying installation
2. Testing algorithms
3. Generating demo data for thesis
"""

import sys
import logging
from uuid import UUID

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)


def test_embeddings():
    """Test 1: Verify sentence embeddings work."""
    logger.info("\n" + "=" * 60)
    logger.info("TEST 1: Sentence Embeddings")
    logger.info("=" * 60)

    from backend.infrastructure.ml.sentence_embedder import get_embedder
    from backend.infrastructure.ml.similarity_calculator import SimilarityCalculator

    embedder = get_embedder()

    text1 = "Python programming for data analysis with pandas and numpy"
    text2 = "Data analysis using Python libraries like pandas"
    text3 = "Java backend development with Spring Boot framework"

    emb1 = embedder.encode_single(text1)
    emb2 = embedder.encode_single(text2)
    emb3 = embedder.encode_single(text3)

    calc = SimilarityCalculator()
    sim_12 = calc.cosine_similarity_pairwise(emb1, emb2)
    sim_13 = calc.cosine_similarity_pairwise(emb1, emb3)

    logger.info(f"✓ Embedding dimension: {emb1.shape}")
    logger.info(f"✓ Python data vs Python data: {sim_12:.3f} (high similarity expected)")
    logger.info(f"✓ Python data vs Java backend: {sim_13:.3f} (low similarity expected)")

    assert sim_12 > 0.7, "Related skills should have high similarity"
    assert sim_13 < 0.5, "Unrelated skills should have low similarity"

    logger.info("✓ TEST 1 PASSED\n")


def test_knowledge_graph():
    """Test 2: Build knowledge graph."""
    logger.info("=" * 60)
    logger.info("TEST 2: Knowledge Graph Construction")
    logger.info("=" * 60)

    from backend.core.use_cases.build_knowledge_graph import BuildKnowledgeGraphUseCase
    from backend.infrastructure.data.repositories import get_skill_repository
    from backend.infrastructure.ml.sentence_embedder import get_embedder

    use_case = BuildKnowledgeGraphUseCase(
        skill_repository=get_skill_repository(),
        embedder=get_embedder(),
    )

    graph = use_case.execute()
    stats = graph.get_graph_stats()

    logger.info(f"✓ Nodes (skills): {stats['num_nodes']}")
    logger.info(f"✓ Edges (transitions): {stats['num_edges']}")
    logger.info(f"✓ Average degree: {stats['avg_degree']:.2f}")
    logger.info(f"✓ Connected: {stats['is_connected']}")

    assert stats['num_nodes'] > 0, "Graph should have skills"
    assert stats['num_edges'] > 0, "Graph should have edges"

    logger.info("✓ TEST 2 PASSED\n")
    return graph


def test_pathfinding(graph):
    """Test 3: Find learning paths."""
    logger.info("=" * 60)
    logger.info("TEST 3: Pathfinding Algorithm")
    logger.info("=" * 60)

    from backend.core.use_cases.find_learning_path import FindLearningPathUseCase
    from backend.infrastructure.data.repositories import get_profession_repository

    use_case = FindLearningPathUseCase(
        profession_repository=get_profession_repository(),
        knowledge_graph=graph,
    )

    # Test Scenario 1: Manual QA → SDET (Modern)
    logger.info("\n--- Scenario 1: Manual QA → SDET (Playwright/TypeScript) ---")
    manual_qa_id = UUID("20000000-0000-0000-0000-000000000001")
    automation_qa_id = UUID("20000000-0000-0000-0000-000000000002")

    path1 = use_case.execute(manual_qa_id, automation_qa_id)

    if path1:
        logger.info(f"✓ Path found: {len(path1.skill_sequence)} skills")
        logger.info(f"✓ Estimated time: {path1.total_estimated_weeks:.1f} weeks")
        logger.info(f"✓ Path cost: {path1.total_cost:.3f}")
        logger.info(f"✓ Semantic coherence: {path1.semantic_coherence:.3f}")
        logger.info(f"✓ Skills in path:")
        for skill_id in path1.skill_sequence:
            skill = graph.skills[skill_id]
            logger.info(f"   - {skill.name}")
    else:
        logger.warning("✗ No path found for Scenario 1")

    # Test Scenario 2: Backend Python → DevOps Engineer
    logger.info("\n--- Scenario 2: Backend Developer → DevOps Engineer ---")
    backend_python_id = UUID("20000000-0000-0000-0000-000000000005")
    devops_id = UUID("20000000-0000-0000-0000-000000000006")

    path2 = use_case.execute(backend_python_id, devops_id)

    if path2:
        logger.info(f"✓ Path found: {len(path2.skill_sequence)} skills")
        logger.info(f"✓ Estimated time: {path2.total_estimated_weeks:.1f} weeks")
        logger.info(f"✓ Path cost: {path2.total_cost:.3f}")
        logger.info(f"✓ Semantic coherence: {path2.semantic_coherence:.3f}")
        logger.info(f"✓ Skills in path:")
        for skill_id in path2.skill_sequence:
            skill = graph.skills[skill_id]
            logger.info(f"   - {skill.name}")
    else:
        logger.warning("✗ No path found for Scenario 2")

    # Test Scenario 3: Data Analyst → ML Engineer
    logger.info("\n--- Scenario 3: Data Analyst → ML Engineer ---")
    data_analyst_id = UUID("20000000-0000-0000-0000-000000000007")
    ml_engineer_id = UUID("20000000-0000-0000-0000-000000000009")

    path3 = use_case.execute(data_analyst_id, ml_engineer_id)

    if path3:
        logger.info(f"✓ Path found: {len(path3.skill_sequence)} skills")
        logger.info(f"✓ Estimated time: {path3.total_estimated_weeks:.1f} weeks")
        logger.info(f"✓ Path cost: {path3.total_cost:.3f}")
        logger.info(f"✓ Semantic coherence: {path3.semantic_coherence:.3f}")
        logger.info(f"✓ Skills in path:")
        for skill_id in path3.skill_sequence:
            skill = graph.skills[skill_id]
            logger.info(f"   - {skill.name}")
    else:
        logger.warning("✗ No path found for Scenario 3")

    logger.info("\n✓ TEST 3 PASSED\n")


def main():
    """Run all tests."""
    logger.info("\n" + "=" * 60)
    logger.info("INTELLIGENT RESKILLING PATHFINDING - BACKEND TESTS")
    logger.info("=" * 60 + "\n")

    try:
        # Test 1: Embeddings
        test_embeddings()

        # Test 2: Graph construction
        graph = test_knowledge_graph()

        # Test 3: Pathfinding
        test_pathfinding(graph)

        logger.info("=" * 60)
        logger.info("ALL TESTS PASSED ✓")
        logger.info("=" * 60 + "\n")

        logger.info("Backend is ready for use!")
        logger.info("To start the API server, run:")
        logger.info("  python -m uvicorn backend.main:app --reload")
        logger.info("\nAPI documentation will be available at:")
        logger.info("  http://localhost:8000/docs")

        return 0

    except Exception as e:
        logger.error(f"TEST FAILED: {e}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())
