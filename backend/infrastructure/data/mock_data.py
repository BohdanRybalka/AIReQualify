"""
Modern Mock Data for Intelligent Reskilling Pathfinding System (2024-2025 Edition).

This dataset reflects ACTUAL industry trends as of 2024-2025:
- Modern test automation (Playwright > Selenium)
- TypeScript dominance in frontend/testing
- Cloud-native architectures
- AI/ML production systems
- Modern data stacks

Sources: LinkedIn Jobs, Stack Overflow Survey 2024, GitHub Trends,
         Tech Company Job Postings (Google, Meta, Amazon, etc.)
"""

from uuid import UUID, uuid4
from typing import List
from backend.core.domain.models import Skill, Profession
from backend.core.domain.value_objects import (
    SkillLevel,
    SkillCategory,
    ComplexityLevel,
)

# ============================================================================
# TESTING & QA SKILLS (Modern 2024-2025)
# ============================================================================

manual_testing = Skill(
    id=UUID("10000000-0000-0000-0001-000000000001"),
    name="Manual Testing & QA Fundamentals",
    description="Software testing principles, test case design, exploratory testing, "
                "bug tracking with Jira/Linear, understanding of SDLC and Agile methodologies. "
                "API testing with Postman, basic SQL for data validation.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.LOW,
    estimated_hours=40,
    prerequisites=[],
)

typescript_basics = Skill(
    id=UUID("10000000-0000-0000-0001-000000000002"),
    name="TypeScript Programming",
    description="Modern JavaScript with TypeScript for type-safe development. "
                "Understanding of types, interfaces, generics, async/await, ES6+ features. "
                "Used in 78% of new web projects (Stack Overflow 2024).",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[],
)

playwright_automation = Skill(
    id=UUID("10000000-0000-0000-0001-000000000003"),
    name="Playwright Test Automation",
    description="Modern end-to-end testing framework by Microsoft. Cross-browser testing "
                "(Chrome, Firefox, Safari, Edge), auto-waiting, parallel execution, "
                "screenshot/video recording, API testing capabilities. Industry leader in 2024.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=70,
    prerequisites=[typescript_basics.id, manual_testing.id],
)

cypress_testing = Skill(
    id=UUID("10000000-0000-0000-0001-000000000004"),
    name="Cypress E2E Testing",
    description="Developer-friendly test automation framework with real-time reloading, "
                "time-travel debugging, automatic waiting. Popular for React/Vue applications. "
                "Component testing support.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=50,
    prerequisites=[typescript_basics.id],
)

github_actions_ci = Skill(
    id=UUID("10000000-0000-0000-0001-000000000005"),
    name="GitHub Actions CI/CD",
    description="Modern CI/CD with GitHub Actions. Workflow automation, test execution, "
                "deployment pipelines, matrix builds, caching strategies. "
                "Most popular CI/CD in 2024 (60% of projects).",
    category=SkillCategory.DEVOPS,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=45,
    prerequisites=[],
)

test_automation_architecture = Skill(
    id=UUID("10000000-0000-0000-0001-000000000006"),
    name="Test Automation Architecture",
    description="Designing scalable test frameworks: Page Object Model, screenplay pattern, "
                "test data management, parallel execution strategies, reporting with Allure/Report Portal. "
                "Docker for test environments.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=80,
    prerequisites=[playwright_automation.id, github_actions_ci.id],
)

api_testing_modern = Skill(
    id=UUID("10000000-0000-0000-0001-000000000007"),
    name="API Testing (REST & GraphQL)",
    description="Testing RESTful and GraphQL APIs using Postman, Insomnia, and automated tools. "
                "Contract testing with Pact, performance testing with k6, "
                "authentication (OAuth2, JWT), OpenAPI/Swagger validation.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=55,
    prerequisites=[typescript_basics.id],
)

# ============================================================================
# FRONTEND DEVELOPMENT (Modern Stack)
# ============================================================================

html_css_modern = Skill(
    id=UUID("10000000-0000-0000-0002-000000000001"),
    name="Modern HTML/CSS",
    description="Semantic HTML5, CSS Grid, Flexbox, CSS Variables, responsive design, "
                "accessibility (WCAG), CSS preprocessors (SCSS), modern layout techniques.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.LOW,
    estimated_hours=50,
    prerequisites=[],
)

javascript_es6 = Skill(
    id=UUID("10000000-0000-0000-0002-000000000002"),
    name="Modern JavaScript (ES6+)",
    description="JavaScript fundamentals with ES6+ features: arrow functions, destructuring, "
                "modules, promises, async/await, spread operator, template literals. "
                "DOM manipulation, event handling, fetch API.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=70,
    prerequisites=[html_css_modern.id],
)

react_development = Skill(
    id=UUID("10000000-0000-0000-0002-000000000003"),
    name="React Development",
    description="Modern React with Hooks: useState, useEffect, useContext, custom hooks. "
                "Component composition, props, state management, React Router. "
                "Most popular frontend framework (40% market share).",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=90,
    prerequisites=[javascript_es6.id, typescript_basics.id],
)

nextjs_framework = Skill(
    id=UUID("10000000-0000-0000-0002-000000000004"),
    name="Next.js Framework",
    description="Production-ready React framework with Server Components, App Router, "
                "SSR/SSG/ISR, API routes, image optimization, middleware. "
                "Used by Vercel, Netflix, TikTok. Fastest growing in 2024.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=80,
    prerequisites=[react_development.id],
)

tailwind_css = Skill(
    id=UUID("10000000-0000-0000-0002-000000000005"),
    name="Tailwind CSS",
    description="Utility-first CSS framework for rapid UI development. "
                "Responsive design, dark mode, custom theming, JIT compilation. "
                "85% adoption in new React projects (2024).",
    category=SkillCategory.TOOLS,
    complexity=ComplexityLevel.LOW,
    estimated_hours=30,
    prerequisites=[html_css_modern.id],
)

state_management_modern = Skill(
    id=UUID("10000000-0000-0000-0002-000000000006"),
    name="Modern State Management",
    description="State management with Zustand, Jotai, or Redux Toolkit. "
                "React Context API, server state with TanStack Query (React Query), "
                "optimistic updates, caching strategies.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=50,
    prerequisites=[react_development.id],
)

# ============================================================================
# BACKEND DEVELOPMENT (Modern Stacks)
# ============================================================================

python_backend = Skill(
    id=UUID("10000000-0000-0000-0003-000000000001"),
    name="Python for Backend Development",
    description="Python 3.11+ for backend: type hints, dataclasses, async/await, "
                "context managers, decorators. Understanding of WSGI/ASGI, "
                "virtual environments, package management with Poetry/uv.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=80,
    prerequisites=[],
)

fastapi_framework = Skill(
    id=UUID("10000000-0000-0000-0003-000000000002"),
    name="FastAPI Framework",
    description="Modern async Python web framework. Automatic API documentation, "
                "Pydantic validation, dependency injection, WebSocket support. "
                "Fastest Python framework, used by Netflix, Uber. 300% growth in 2024.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=70,
    prerequisites=[python_backend.id],
)

nodejs_backend = Skill(
    id=UUID("10000000-0000-0000-0003-000000000003"),
    name="Node.js Backend Development",
    description="Server-side JavaScript with Node.js: Express/Fastify, async programming, "
                "streams, event emitters, middleware, error handling, security best practices.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=75,
    prerequisites=[javascript_es6.id, typescript_basics.id],
)

postgresql_database = Skill(
    id=UUID("10000000-0000-0000-0003-000000000004"),
    name="PostgreSQL Database",
    description="Advanced SQL with PostgreSQL: complex queries, joins, indexes, transactions, "
                "JSONB support, full-text search, partitioning, replication. "
                "Most loved database (Stack Overflow 2024).",
    category=SkillCategory.DATABASES,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=70,
    prerequisites=[],
)

redis_caching = Skill(
    id=UUID("10000000-0000-0000-0003-000000000005"),
    name="Redis Caching & Pub/Sub",
    description="In-memory data store for caching, session management, real-time features. "
                "Pub/Sub messaging, rate limiting, distributed locks, Redis Streams.",
    category=SkillCategory.DATABASES,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=40,
    prerequisites=[],
)

graphql_api = Skill(
    id=UUID("10000000-0000-0000-0003-000000000006"),
    name="GraphQL API Design",
    description="Modern API design with GraphQL: schema definition, resolvers, "
                "queries/mutations, subscriptions, DataLoader for N+1 prevention. "
                "Tools: Apollo Server, Hasura, GraphQL Yoga.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=60,
    prerequisites=[nodejs_backend.id],
)

# ============================================================================
# CLOUD & DEVOPS (Modern Infrastructure)
# ============================================================================

docker_containers = Skill(
    id=UUID("10000000-0000-0000-0004-000000000001"),
    name="Docker & Containerization",
    description="Container technology: Dockerfile best practices, multi-stage builds, "
                "docker-compose for local development, image optimization, security scanning. "
                "Essential for modern deployment (95% adoption).",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=50,
    prerequisites=[],
)

kubernetes_orchestration = Skill(
    id=UUID("10000000-0000-0000-0004-000000000002"),
    name="Kubernetes Orchestration",
    description="Container orchestration at scale: Pods, Deployments, Services, ConfigMaps, "
                "Secrets, Ingress, Helm charts, kubectl, monitoring with Prometheus/Grafana. "
                "Industry standard for container orchestration.",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.VERY_HIGH,
    estimated_hours=120,
    prerequisites=[docker_containers.id],
)

aws_cloud = Skill(
    id=UUID("10000000-0000-0000-0004-000000000003"),
    name="AWS Cloud Platform",
    description="Amazon Web Services: EC2, S3, RDS, Lambda, API Gateway, CloudFormation, "
                "IAM, VPC, CloudWatch. Serverless architectures, cost optimization. "
                "Market leader with 32% cloud share.",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=100,
    prerequisites=[],
)

terraform_iac = Skill(
    id=UUID("10000000-0000-0000-0004-000000000004"),
    name="Terraform Infrastructure as Code",
    description="Declarative infrastructure with Terraform: HCL syntax, state management, "
                "modules, workspaces, remote backends, Terraform Cloud. "
                "Multi-cloud support (AWS, Azure, GCP). 80% IaC market share.",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=70,
    prerequisites=[aws_cloud.id],
)

monitoring_observability = Skill(
    id=UUID("10000000-0000-0000-0004-000000000005"),
    name="Monitoring & Observability",
    description="Modern observability stack: Prometheus metrics, Grafana dashboards, "
                "distributed tracing with Jaeger/Tempo, log aggregation with Loki/ELK, "
                "SLOs/SLIs, alerting strategies.",
    category=SkillCategory.DEVOPS,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[kubernetes_orchestration.id],
)

# ============================================================================
# DATA & ANALYTICS (Modern Stack)
# ============================================================================

sql_analytics = Skill(
    id=UUID("10000000-0000-0000-0005-000000000001"),
    name="SQL for Data Analysis",
    description="Advanced SQL for analytics: window functions, CTEs, pivoting, "
                "date/time manipulation, query optimization, understanding execution plans. "
                "Works with PostgreSQL, Snowflake, BigQuery.",
    category=SkillCategory.DATABASES,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[],
)

python_data_analysis = Skill(
    id=UUID("10000000-0000-0000-0005-000000000002"),
    name="Python for Data Analysis",
    description="Data manipulation with pandas, NumPy for numerical computing, "
                "data cleaning, merging datasets, time series analysis, "
                "Jupyter notebooks for exploratory analysis. Industry standard in 2024.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=80,
    prerequisites=[python_backend.id],
)

data_visualization_modern = Skill(
    id=UUID("10000000-0000-0000-0005-000000000003"),
    name="Modern Data Visualization",
    description="Creating impactful visualizations: Plotly for interactive charts, "
                "Matplotlib/Seaborn for statistical plots, dashboard design principles, "
                "storytelling with data, choosing right chart types.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.LOW,
    estimated_hours=45,
    prerequisites=[python_data_analysis.id],
)

dbt_data_transformation = Skill(
    id=UUID("10000000-0000-0000-0005-000000000004"),
    name="dbt (Data Build Tool)",
    description="Modern data transformation: SQL-based transformations, version control, "
                "testing, documentation, lineage tracking. ELT over ETL approach. "
                "Used by 8000+ companies, fastest growing data tool.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=55,
    prerequisites=[sql_analytics.id],
)

tableau_powerbi = Skill(
    id=UUID("10000000-0000-0000-0005-000000000005"),
    name="Tableau / Power BI",
    description="Enterprise BI tools: creating interactive dashboards, DAX formulas (Power BI), "
                "calculated fields, data blending, sharing reports. "
                "Power BI has 97% growth, Tableau still dominant in enterprise.",
    category=SkillCategory.TOOLS,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[sql_analytics.id],
)

# ============================================================================
# MACHINE LEARNING & AI (Production-Ready)
# ============================================================================

statistics_ml = Skill(
    id=UUID("10000000-0000-0000-0006-000000000001"),
    name="Statistics for Machine Learning",
    description="Statistical foundations: probability distributions, hypothesis testing, "
                "regression analysis, A/B testing, Bayesian thinking, "
                "experimental design. Essential for ML interpretation.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=70,
    prerequisites=[python_data_analysis.id],
)

machine_learning_basics = Skill(
    id=UUID("10000000-0000-0000-0006-000000000002"),
    name="Machine Learning Fundamentals",
    description="ML algorithms with scikit-learn: supervised/unsupervised learning, "
                "classification, regression, clustering, model evaluation, "
                "feature engineering, hyperparameter tuning, cross-validation.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=100,
    prerequisites=[statistics_ml.id, python_data_analysis.id],
)

deep_learning_pytorch = Skill(
    id=UUID("10000000-0000-0000-0006-000000000003"),
    name="Deep Learning with PyTorch",
    description="Neural networks with PyTorch: CNNs, RNNs, Transformers, training loops, "
                "optimization, GPU acceleration, model architectures. "
                "More popular than TensorFlow in research (2024).",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.VERY_HIGH,
    estimated_hours=120,
    prerequisites=[machine_learning_basics.id],
)

mlops_production = Skill(
    id=UUID("10000000-0000-0000-0006-000000000004"),
    name="MLOps & Model Deployment",
    description="Production ML systems: MLflow for experiment tracking, model versioning, "
                "deployment with FastAPI/TorchServe, monitoring model drift, "
                "A/B testing models, CI/CD for ML. Critical gap in 2024.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.VERY_HIGH,
    estimated_hours=90,
    prerequisites=[deep_learning_pytorch.id, docker_containers.id],
)

llm_applications = Skill(
    id=UUID("10000000-0000-0000-0006-000000000005"),
    name="LLM Applications (GPT/Claude)",
    description="Building with Large Language Models: prompt engineering, "
                "RAG (Retrieval Augmented Generation), vector databases (Pinecone/Weaviate), "
                "LangChain/LlamaIndex frameworks, fine-tuning, OpenAI/Anthropic APIs. "
                "Hottest skill of 2024.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=80,
    prerequisites=[python_backend.id],
)

# ============================================================================
# SOFT SKILLS & LEADERSHIP
# ============================================================================

agile_scrum = Skill(
    id=UUID("10000000-0000-0000-0007-000000000001"),
    name="Agile & Scrum Methodologies",
    description="Agile principles, Scrum framework, sprint planning, daily standups, "
                "retrospectives, user stories, estimation, working with product managers. "
                "Used by 85% of software teams.",
    category=SkillCategory.SOFT_SKILLS,
    complexity=ComplexityLevel.LOW,
    estimated_hours=25,
    prerequisites=[],
)

technical_communication = Skill(
    id=UUID("10000000-0000-0000-0007-000000000002"),
    name="Technical Communication",
    description="Writing technical documentation, API documentation, RFCs, "
                "presenting to stakeholders, code reviews, mentoring junior developers. "
                "Critical for senior roles.",
    category=SkillCategory.SOFT_SKILLS,
    complexity=ComplexityLevel.LOW,
    estimated_hours=30,
    prerequisites=[],
)

system_design = Skill(
    id=UUID("10000000-0000-0000-0007-000000000003"),
    name="System Design & Architecture",
    description="Designing scalable systems: load balancing, caching strategies, "
                "database sharding, microservices vs monolith, CAP theorem, "
                "event-driven architecture, API design. Essential for senior+ roles.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.VERY_HIGH,
    estimated_hours=100,
    prerequisites=[],
)

# ============================================================================
# PROFESSION DEFINITIONS (Modern 2024-2025)
# ============================================================================

# QA & Testing
prof_manual_qa = Profession(
    id=UUID("20000000-0000-0000-0000-000000000001"),
    name="Manual QA Engineer",
    description="Quality assurance professional focused on manual testing, "
                "test case design, and bug tracking",
    required_skills={
        manual_testing.id: SkillLevel.ADVANCED,
        agile_scrum.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[sql_analytics.id],
    industry="Software Development",
)

prof_automation_qa = Profession(
    id=UUID("20000000-0000-0000-0000-000000000002"),
    name="SDET (Software Development Engineer in Test)",
    description="Modern test automation engineer using Playwright, TypeScript, and CI/CD. "
                "Not just automation - writes production-quality test code.",
    required_skills={
        typescript_basics.id: SkillLevel.ADVANCED,
        playwright_automation.id: SkillLevel.ADVANCED,
        github_actions_ci.id: SkillLevel.INTERMEDIATE,
        test_automation_architecture.id: SkillLevel.ADVANCED,
        api_testing_modern.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[docker_containers.id, cypress_testing.id],
    industry="Software Development",
)

# Frontend
prof_frontend_dev = Profession(
    id=UUID("20000000-0000-0000-0000-000000000003"),
    name="Frontend Developer (React)",
    description="Modern frontend developer building responsive web apps with React, TypeScript, and Next.js",
    required_skills={
        typescript_basics.id: SkillLevel.ADVANCED,
        react_development.id: SkillLevel.ADVANCED,
        tailwind_css.id: SkillLevel.INTERMEDIATE,
        state_management_modern.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[nextjs_framework.id, graphql_api.id],
    industry="Software Development",
)

prof_fullstack_dev = Profession(
    id=UUID("20000000-0000-0000-0000-000000000004"),
    name="Full Stack Developer",
    description="End-to-end developer: React frontend + Node.js/FastAPI backend + databases + deployment",
    required_skills={
        react_development.id: SkillLevel.ADVANCED,
        nextjs_framework.id: SkillLevel.INTERMEDIATE,
        nodejs_backend.id: SkillLevel.ADVANCED,
        postgresql_database.id: SkillLevel.INTERMEDIATE,
        docker_containers.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[kubernetes_orchestration.id, aws_cloud.id],
    industry="Software Development",
)

# Backend
prof_backend_python = Profession(
    id=UUID("20000000-0000-0000-0000-000000000005"),
    name="Backend Developer (Python)",
    description="Python backend engineer building APIs with FastAPI, working with databases and cloud services",
    required_skills={
        python_backend.id: SkillLevel.ADVANCED,
        fastapi_framework.id: SkillLevel.ADVANCED,
        postgresql_database.id: SkillLevel.ADVANCED,
        redis_caching.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[docker_containers.id, aws_cloud.id],
    industry="Software Development",
)

# DevOps
prof_devops_engineer = Profession(
    id=UUID("20000000-0000-0000-0000-000000000006"),
    name="DevOps Engineer",
    description="Infrastructure automation specialist: Kubernetes, Terraform, CI/CD, monitoring",
    required_skills={
        docker_containers.id: SkillLevel.ADVANCED,
        kubernetes_orchestration.id: SkillLevel.ADVANCED,
        aws_cloud.id: SkillLevel.ADVANCED,
        terraform_iac.id: SkillLevel.ADVANCED,
        github_actions_ci.id: SkillLevel.ADVANCED,
        monitoring_observability.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[python_backend.id],
    industry="Cloud & Infrastructure",
)

# Data
prof_data_analyst = Profession(
    id=UUID("20000000-0000-0000-0000-000000000007"),
    name="Data Analyst",
    description="Data professional extracting insights: SQL, Python, visualization, BI tools",
    required_skills={
        sql_analytics.id: SkillLevel.ADVANCED,
        python_data_analysis.id: SkillLevel.ADVANCED,
        data_visualization_modern.id: SkillLevel.INTERMEDIATE,
        tableau_powerbi.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[dbt_data_transformation.id, statistics_ml.id],
    industry="Data & Analytics",
)

prof_analytics_engineer = Profession(
    id=UUID("20000000-0000-0000-0000-000000000008"),
    name="Analytics Engineer",
    description="Modern data role: SQL + dbt for transformation, building data pipelines, "
                "working between data engineering and analysis",
    required_skills={
        sql_analytics.id: SkillLevel.EXPERT,
        dbt_data_transformation.id: SkillLevel.ADVANCED,
        python_data_analysis.id: SkillLevel.INTERMEDIATE,
        github_actions_ci.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[tableau_powerbi.id],
    industry="Data & Analytics",
)

prof_ml_engineer = Profession(
    id=UUID("20000000-0000-0000-0000-000000000009"),
    name="Machine Learning Engineer",
    description="Production ML systems: training models, deployment, MLOps, building ML pipelines",
    required_skills={
        python_backend.id: SkillLevel.ADVANCED,
        machine_learning_basics.id: SkillLevel.ADVANCED,
        deep_learning_pytorch.id: SkillLevel.ADVANCED,
        mlops_production.id: SkillLevel.ADVANCED,
        docker_containers.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[kubernetes_orchestration.id, llm_applications.id],
    industry="AI & Machine Learning",
)

# AI
prof_ai_engineer = Profession(
    id=UUID("20000000-0000-0000-0000-000000000010"),
    name="AI Engineer (LLM Focus)",
    description="Building AI applications with LLMs: RAG systems, prompt engineering, "
                "vector databases, AI product development",
    required_skills={
        python_backend.id: SkillLevel.ADVANCED,
        llm_applications.id: SkillLevel.ADVANCED,
        fastapi_framework.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[machine_learning_basics.id, deep_learning_pytorch.id],
    industry="AI & Machine Learning",
)

# ============================================================================
# Data Access Functions
# ============================================================================

def get_all_skills() -> List[Skill]:
    """Return all modern skills."""
    return [
        # Testing
        manual_testing, typescript_basics, playwright_automation,
        cypress_testing, github_actions_ci, test_automation_architecture,
        api_testing_modern,
        # Frontend
        html_css_modern, javascript_es6, react_development,
        nextjs_framework, tailwind_css, state_management_modern,
        # Backend
        python_backend, fastapi_framework, nodejs_backend,
        postgresql_database, redis_caching, graphql_api,
        # Cloud & DevOps
        docker_containers, kubernetes_orchestration, aws_cloud,
        terraform_iac, monitoring_observability,
        # Data & Analytics
        sql_analytics, python_data_analysis, data_visualization_modern,
        dbt_data_transformation, tableau_powerbi,
        # ML & AI
        statistics_ml, machine_learning_basics, deep_learning_pytorch,
        mlops_production, llm_applications,
        # Soft Skills
        agile_scrum, technical_communication, system_design,
    ]


def get_all_professions() -> List[Profession]:
    """Return all modern professions."""
    return [
        prof_manual_qa,
        prof_automation_qa,
        prof_frontend_dev,
        prof_fullstack_dev,
        prof_backend_python,
        prof_devops_engineer,
        prof_data_analyst,
        prof_analytics_engineer,
        prof_ml_engineer,
        prof_ai_engineer,
    ]


def get_profession_by_id(profession_id: UUID) -> Profession:
    """Get specific profession by ID."""
    professions = {p.id: p for p in get_all_professions()}
    return professions.get(profession_id)


def get_skill_by_id(skill_id: UUID) -> Skill:
    """Get specific skill by ID."""
    skills = {s.id: s for s in get_all_skills()}
    return skills.get(skill_id)
