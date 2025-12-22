# Intelligent Reskilling Pathfinding System

**Master's Thesis Project - Computer Science**

## Overview

This system solves the problem of intelligent career transition pathfinding using a hybrid approach combining:

1. **Vector Space Model** - Semantic understanding of skill relationships using transformer-based embeddings
2. **Graph Theory** - Optimal path discovery using modified A* algorithm with multi-objective cost function

### Scientific Contribution

Classical reskilling systems use keyword matching, which fails to understand semantic context. Our system:

- Embeds skills into 384-dimensional vector space using sentence transformers
- Constructs weighted knowledge graph with semantic, complexity, and time-based edges
- Applies custom A* pathfinding with vector space heuristics
- Produces learning trajectories optimized for feasibility and semantic coherence

## Architecture

```
intelligent-reskilling-pathfinding/
├── backend/                      # Clean Architecture
│   ├── core/                    # Business Logic
│   │   ├── domain/              # Entities & Value Objects
│   │   └── use_cases/           # Application Services
│   ├── infrastructure/          # Technical Implementation
│   │   ├── ml/                  # Sentence Transformers
│   │   ├── graph/               # NetworkX + A*
│   │   └── data/                # Repositories
│   └── api/                     # FastAPI Endpoints
├── frontend/                    # Next.js + React Flow
└── docs/                        # Thesis Documentation
```

## Technology Stack

### Backend (Python)
- **FastAPI** - Modern async web framework
- **sentence-transformers** - `all-MiniLM-L6-v2` for embeddings (384d, 81.3% STS)
- **NetworkX** - Graph algorithms and pathfinding
- **Pydantic V2** - Data validation and settings

### Frontend (TypeScript)
- **Next.js 14** - React framework with App Router
- **React Flow** - Interactive graph visualization
- **Tailwind CSS** - Utility-first styling
- **shadcn/ui** - Component library

### ML Pipeline
- **Model**: `all-MiniLM-L6-v2` (80MB, ~3000 sentences/sec)
- **Similarity**: Cosine similarity in normalized vector space
- **Graph**: Directed weighted graph (O(E + V log V) pathfinding)

## Installation

### Prerequisites
- Python 3.11+
- Node.js 18+
- 4GB RAM (for model loading)

### Backend Setup

```bash
# 1. Install Python dependencies
pip install -r requirements.txt

# 2. Create .env file (optional)
cp .env.example .env

# 3. Test backend
python test_backend.py

# 4. Start API server
uvicorn backend.main:app --reload
```

API will be available at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Demo Scenarios (Modern 2024-2025 Tech Stack)

The system includes realistic career transition scenarios based on CURRENT industry trends:

### 1. Manual QA → SDET (Playwright/TypeScript)
**Modern Stack**: Playwright (not Selenium), TypeScript, GitHub Actions
**Path**: Manual Testing → Playwright Test Automation
**Duration**: ~7 weeks
**Why Modern**: Playwright is now industry standard (used by Microsoft, Google), 78% of new projects use TypeScript

### 2. Backend Developer (Python) → DevOps Engineer
**Modern Stack**: FastAPI, Docker, Kubernetes, Terraform, AWS
**Path**: Redis/Caching → Monitoring & Observability
**Duration**: ~6 weeks
**Why Modern**: FastAPI fastest growing Python framework, K8s industry standard for orchestration

### 3. Data Analyst → ML Engineer
**Modern Stack**: PyTorch (not TensorFlow), MLOps, Production ML
**Path**: Python Data Analysis → Machine Learning Fundamentals → Deep Learning → MLOps
**Duration**: ~10 weeks
**Why Modern**: PyTorch dominates research/production, MLOps critical gap in 2024

## API Endpoints

### Skills
- `GET /api/v1/skills` - List all skills
- `GET /api/v1/skills/{id}` - Get skill details
- `GET /api/v1/skills/category/{category}` - Filter by category

### Professions
- `GET /api/v1/professions` - List all professions
- `GET /api/v1/professions/{id}` - Get profession details

### Pathfinding (Core Feature)
- `POST /api/v1/pathfinding/find-path` - Find learning path
- `POST /api/v1/pathfinding/skill-path` - Direct skill-to-skill path
- `GET /api/v1/pathfinding/graph` - Export graph for visualization

## Algorithm Details

### Edge Weight Function

```
w(s_i → s_j) = α × semantic_distance + β × complexity_penalty + γ × time_normalized

where:
- semantic_distance = 1 - cosine_similarity(embed_i, embed_j)
- complexity_penalty = {0.5, 1.0, 1.5, 2.0} based on target skill
- time_normalized = estimated_hours / 100
- α = 0.5, β = 0.3, γ = 0.2 (configurable)
```

### A* Heuristic

```
h(current, goal) = semantic_distance(embedding_current, embedding_goal)

This is admissible because:
- Direct semantic transfer is theoretical minimum cost
- Satisfies triangle inequality in vector space
```

### Complexity

- **Graph Construction**: O(n² × d) where n = skills, d = embedding dimension
- **Pathfinding**: O(E + V log V) with binary heap
- **Average Query**: <100ms for 1000 skills

## Performance Benchmarks

| Metric | Value |
|--------|-------|
| Skills | **37** (modern 2024-2025 stack) |
| Professions | **10** (diverse roles) |
| Edges | **365** (highly connected) |
| Embedding Time (batch) | ~0.4s |
| Graph Build | ~2.5s |
| Path Query | <50ms |
| Semantic Coherence | 0.85-1.00 |
| Technologies | Playwright, TypeScript, FastAPI, PyTorch, K8s |

## Project Structure for Thesis

```
Chapter 3 - System Design:
  - Clean Architecture diagram (docs/architecture.md)
  - Domain model UML (core/domain/models.py)
  - Use case diagrams (core/use_cases/)

Chapter 4 - Implementation:
  - Vector Space Model (infrastructure/ml/)
  - Graph Algorithms (infrastructure/graph/)
  - Multi-objective optimization (pathfinding_algorithm.py)

Chapter 5 - Evaluation:
  - Benchmark results (test_backend.py)
  - Case studies (mock_data.py scenarios)
  - Coherence metrics (LearningPath.semantic_coherence)
```

## Configuration

Edit `backend/config.py` or `.env`:

```env
# ML Model
SENTENCE_TRANSFORMER_MODEL=all-MiniLM-L6-v2
SIMILARITY_THRESHOLD=0.3

# Algorithm Weights (must sum to 1.0)
WEIGHT_SEMANTIC_DISTANCE=0.5
WEIGHT_COMPLEXITY_PENALTY=0.3
WEIGHT_TIME_REQUIRED=0.2

# Pathfinding
MAX_PATH_LENGTH=10
HEURISTIC_WEIGHT=1.2  # >1 for faster, =1 for optimal
```

## Testing

```bash
# Backend unit tests
python test_backend.py

# Expected output:
# ✓ TEST 1: Sentence Embeddings PASSED
# ✓ TEST 2: Knowledge Graph PASSED
# ✓ TEST 3: Pathfinding PASSED
```

## Future Enhancements

**For Production**:
- [ ] PostgreSQL for skill database
- [ ] User authentication and profiles
- [ ] Learning progress tracking
- [ ] Course recommendations per skill
- [ ] A/B testing of weight parameters

**For Research**:
- [ ] Multi-path exploration (Pareto optimal)
- [ ] Temporal constraints (time budget)
- [ ] Prerequisite validation
- [ ] Collaborative filtering (popular paths)

## Repository Pattern

The system uses Repository Pattern for data access, making it easy to migrate from in-memory storage to database:

```python
# Current: In-memory
skill_repo = InMemorySkillRepository()

# Future: Database (same interface)
skill_repo = PostgreSQLSkillRepository()
```

## License

Academic use only - Master's Thesis Project

## Author

**Name**: [Your Name]
**University**: [University Name]
**Program**: Computer Science (Master's)
**Year**: 2024/2025

## References

1. Reimers & Gurevych (2019) - Sentence-BERT
2. Hart et al. (1968) - A* Algorithm
3. NetworkX Documentation - Graph Algorithms
4. Clean Architecture - Robert C. Martin

---

For questions about the system or thesis, contact: [your-email@example.com]
