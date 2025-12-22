"""
API Routes for Pathfinding (Core Feature).

Endpoints:
- POST /pathfinding/find-path: Find learning path between professions
- POST /pathfinding/skill-path: Find path between specific skills
- GET /pathfinding/graph: Get knowledge graph for visualization
"""

from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from uuid import UUID
import logging

from backend.api.schemas import (
    FindPathRequest,
    FindSkillPathRequest,
    LearningPathResponse,
    SkillTransitionResponse,
    MilestoneResponse,
    KnowledgeGraphResponse,
    GraphNodeResponse,
    GraphEdgeResponse,
    ErrorResponse,
)
from backend.infrastructure.data.repositories import (
    get_skill_repository,
    get_profession_repository,
)
from backend.infrastructure.ml.sentence_embedder import get_embedder
from backend.infrastructure.graph.knowledge_graph import KnowledgeGraph
from backend.core.use_cases.build_knowledge_graph import BuildKnowledgeGraphUseCase
from backend.core.use_cases.find_learning_path import FindLearningPathUseCase

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/pathfinding", tags=["Pathfinding"])

# Global knowledge graph (built once at startup)
_knowledge_graph: KnowledgeGraph = None


def get_knowledge_graph() -> KnowledgeGraph:
    """
    Get or build knowledge graph (singleton).

    Graph is built once and cached for performance.
    In production, this could be:
    - Pre-built and loaded from disk
    - Refreshed periodically via background task
    - Rebuilt when skills are updated
    """
    global _knowledge_graph

    if _knowledge_graph is None:
        logger.info("Building knowledge graph (first request)...")

        # Build graph using use case
        use_case = BuildKnowledgeGraphUseCase(
            skill_repository=get_skill_repository(),
            embedder=get_embedder(),
        )
        _knowledge_graph = use_case.execute()

        logger.info("Knowledge graph ready")

    return _knowledge_graph


@router.post(
    "/find-path",
    response_model=LearningPathResponse,
    responses={
        404: {"model": ErrorResponse},
        400: {"model": ErrorResponse},
    },
    summary="Find learning path between professions",
    description="Calculate optimal learning trajectory from current to target profession using hybrid Vector Space + Graph algorithm",
)
def find_learning_path(
    request: FindPathRequest,
    graph: KnowledgeGraph = Depends(get_knowledge_graph),
) -> LearningPathResponse:
    """
    Find optimal learning path.

    This is the MAIN ENDPOINT demonstrating the scientific contribution.

    Process:
    1. Load profession definitions
    2. Build knowledge graph (Vector Space Model)
    3. Run A* pathfinding (Graph Theory)
    4. Return detailed trajectory

    Args:
        request: Profession IDs and constraints

    Returns:
        LearningPathResponse: Complete learning path with metrics
    """
    try:
        from_uuid = UUID(request.from_profession_id)
        to_uuid = UUID(request.to_profession_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")

    # Execute use case
    use_case = FindLearningPathUseCase(
        profession_repository=get_profession_repository(),
        knowledge_graph=graph,
    )

    try:
        learning_path = use_case.execute(from_uuid, to_uuid)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    if not learning_path:
        raise HTTPException(
            status_code=404,
            detail="No learning path found between these professions. "
                   "Try different professions or check skill compatibility.",
        )

    # Convert to API response
    skill_repo = get_skill_repository()
    profession_repo = get_profession_repository()

    from_profession = profession_repo.get_by_id(from_uuid)
    to_profession = profession_repo.get_by_id(to_uuid)

    # Get skill details for frontend
    skill_details = []
    for skill_id in learning_path.skill_sequence:
        skill = skill_repo.get_by_id(skill_id)
        if skill:
            from backend.api.routes.skills import skill_to_response
            skill_details.append(skill_to_response(skill))

    # Build transition responses
    transition_responses = []
    for transition in learning_path.transitions:
        from_skill = skill_repo.get_by_id(transition.from_skill_id)
        to_skill = skill_repo.get_by_id(transition.to_skill_id)

        transition_responses.append(
            SkillTransitionResponse(
                from_skill_id=str(transition.from_skill_id),
                from_skill_name=from_skill.name if from_skill else "Unknown",
                to_skill_id=str(transition.to_skill_id),
                to_skill_name=to_skill.name if to_skill else "Unknown",
                semantic_distance=transition.semantic_distance,
                complexity_penalty=transition.complexity_penalty,
                estimated_time_weeks=transition.estimated_time_weeks,
                combined_weight=transition.combined_weight,
                explanation=transition.explanation,
            )
        )

    # Build milestone responses
    milestone_responses = [
        MilestoneResponse(**milestone)
        for milestone in learning_path.milestones
    ]

    return LearningPathResponse(
        id=str(learning_path.id),
        from_profession_id=str(learning_path.from_profession_id),
        from_profession_name=from_profession.name,
        to_profession_id=str(learning_path.to_profession_id),
        to_profession_name=to_profession.name,
        skill_sequence=[str(sid) for sid in learning_path.skill_sequence],
        skill_details=skill_details,
        transitions=transition_responses,
        total_estimated_weeks=learning_path.total_estimated_weeks,
        total_cost=learning_path.total_cost,
        semantic_coherence=learning_path.semantic_coherence,
        milestones=milestone_responses,
    )


@router.post(
    "/skill-path",
    response_model=LearningPathResponse,
    summary="Find path between two skills",
)
def find_skill_path(
    request: FindSkillPathRequest,
    graph: KnowledgeGraph = Depends(get_knowledge_graph),
) -> LearningPathResponse:
    """
    Find path between specific skills (micro-transition).

    Useful for:
    - Exploring skill relationships
    - Understanding learning progression
    - Testing pathfinding algorithm
    """
    try:
        from_uuid = UUID(request.from_skill_id)
        to_uuid = UUID(request.to_skill_id)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid UUID format")

    use_case = FindLearningPathUseCase(
        profession_repository=get_profession_repository(),
        knowledge_graph=graph,
    )

    try:
        learning_path = use_case.find_skill_to_skill_path(from_uuid, to_uuid)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    if not learning_path:
        raise HTTPException(status_code=404, detail="No path found between skills")

    # Similar conversion as above (simplified for skills)
    skill_repo = get_skill_repository()

    from_skill = skill_repo.get_by_id(from_uuid)
    to_skill = skill_repo.get_by_id(to_uuid)

    from backend.api.routes.skills import skill_to_response

    skill_details = [
        skill_to_response(skill_repo.get_by_id(sid))
        for sid in learning_path.skill_sequence
        if skill_repo.get_by_id(sid)
    ]

    transition_responses = [
        SkillTransitionResponse(
            from_skill_id=str(t.from_skill_id),
            from_skill_name=skill_repo.get_by_id(t.from_skill_id).name,
            to_skill_id=str(t.to_skill_id),
            to_skill_name=skill_repo.get_by_id(t.to_skill_id).name,
            semantic_distance=t.semantic_distance,
            complexity_penalty=t.complexity_penalty,
            estimated_time_weeks=t.estimated_time_weeks,
            combined_weight=t.combined_weight,
            explanation=t.explanation,
        )
        for t in learning_path.transitions
    ]

    return LearningPathResponse(
        id=str(learning_path.id),
        from_profession_id=str(from_uuid),
        from_profession_name=from_skill.name if from_skill else "Unknown",
        to_profession_id=str(to_uuid),
        to_profession_name=to_skill.name if to_skill else "Unknown",
        skill_sequence=[str(sid) for sid in learning_path.skill_sequence],
        skill_details=skill_details,
        transitions=transition_responses,
        total_estimated_weeks=learning_path.total_estimated_weeks,
        total_cost=learning_path.total_cost,
        semantic_coherence=learning_path.semantic_coherence,
        milestones=[MilestoneResponse(**m) for m in learning_path.milestones],
    )


@router.get(
    "/graph",
    response_model=KnowledgeGraphResponse,
    summary="Get knowledge graph for visualization",
)
def get_graph_visualization(
    graph: KnowledgeGraph = Depends(get_knowledge_graph),
) -> KnowledgeGraphResponse:
    """
    Export knowledge graph for frontend visualization.

    Returns:
        KnowledgeGraphResponse: Nodes and edges for React Flow
    """
    graph_data = graph.export_for_visualization()
    stats = graph.get_graph_stats()

    nodes = [
        GraphNodeResponse(**node) for node in graph_data["nodes"]
    ]

    edges = [
        GraphEdgeResponse(**edge) for edge in graph_data["edges"]
    ]

    return KnowledgeGraphResponse(
        nodes=nodes,
        edges=edges,
        stats=stats,
    )
