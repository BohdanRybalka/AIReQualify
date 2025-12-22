"""
Mock Data for Intelligent Reskilling Pathfinding System.

This module contains realistic scenarios for thesis demonstration:
1. Manual QA → Automation QA Engineer
2. Java Backend Developer → Cloud Architect
3. Accountant → Data Analyst

Design philosophy:
- Real-world skill descriptions (not keywords)
- Logical prerequisites
- Realistic time estimates
- Industry-accurate complexity levels

Data sources:
- LinkedIn skill requirements
- Job postings analysis
- Industry career transition research
"""

from uuid import UUID, uuid4
from typing import List, Dict
from backend.core.domain.models import Skill, Profession
from backend.core.domain.value_objects import (
    SkillLevel,
    SkillCategory,
    ComplexityLevel,
)


# ============================================================================
# SCENARIO 1: Manual QA → Automation QA Engineer
# ============================================================================
# Rationale: Very common career transition in software testing
# Challenge: Requires learning programming from scratch
# ============================================================================

# Manual QA Skills
manual_testing_basics = Skill(
    id=UUID("00000000-0000-0000-0000-000000000001"),
    name="Manual Testing Fundamentals",
    description="Understanding of software testing principles, test case design, "
                "bug reporting, and quality assurance methodologies. "
                "Includes black-box testing, exploratory testing, and test planning.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.LOW,
    estimated_hours=40,
    prerequisites=[],
)

test_documentation = Skill(
    id=UUID("00000000-0000-0000-0000-000000000002"),
    name="Test Documentation",
    description="Creating comprehensive test plans, test cases, test scenarios, "
                "and defect reports. Understanding of test management tools like "
                "TestRail, Zephyr, or JIRA for test tracking.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.LOW,
    estimated_hours=30,
    prerequisites=[manual_testing_basics.id],
)

# Transition Skills
programming_basics = Skill(
    id=UUID("00000000-0000-0000-0000-000000000003"),
    name="Programming Fundamentals (Python)",
    description="Core programming concepts including variables, data types, "
                "control structures, functions, and basic object-oriented programming. "
                "Python syntax and standard library usage for test automation.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=80,
    prerequisites=[],
)

git_version_control = Skill(
    id=UUID("00000000-0000-0000-0000-000000000004"),
    name="Git and Version Control",
    description="Version control concepts, Git commands, branching strategies, "
                "pull requests, and collaboration workflows. Essential for "
                "maintaining test automation codebases.",
    category=SkillCategory.TOOLS,
    complexity=ComplexityLevel.LOW,
    estimated_hours=20,
    prerequisites=[programming_basics.id],
)

# Automation Skills
test_automation_fundamentals = Skill(
    id=UUID("00000000-0000-0000-0000-000000000005"),
    name="Test Automation Fundamentals",
    description="Introduction to test automation frameworks, automation strategies, "
                "test pyramid concepts, and understanding when to automate vs manual testing. "
                "Page Object Model design pattern and best practices.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[programming_basics.id, manual_testing_basics.id],
)

selenium_webdriver = Skill(
    id=UUID("00000000-0000-0000-0000-000000000006"),
    name="Selenium WebDriver",
    description="Web application automation using Selenium WebDriver with Python. "
                "Locator strategies, explicit and implicit waits, handling alerts, "
                "frames, and windows. Cross-browser testing capabilities.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=70,
    prerequisites=[test_automation_fundamentals.id, programming_basics.id],
)

api_testing = Skill(
    id=UUID("00000000-0000-0000-0000-000000000007"),
    name="API Testing (REST)",
    description="Testing RESTful APIs using tools like Postman and Python requests library. "
                "Understanding HTTP methods, status codes, JSON/XML parsing, "
                "and authentication mechanisms (OAuth, JWT).",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=50,
    prerequisites=[programming_basics.id],
)

pytest_framework = Skill(
    id=UUID("00000000-0000-0000-0000-000000000008"),
    name="PyTest Framework",
    description="Advanced test framework in Python for structuring test suites, "
                "fixtures, parameterized tests, and generating detailed reports. "
                "Integration with CI/CD pipelines.",
    category=SkillCategory.TESTING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=40,
    prerequisites=[programming_basics.id, test_automation_fundamentals.id],
)

ci_cd_integration = Skill(
    id=UUID("00000000-0000-0000-0000-000000000009"),
    name="CI/CD Integration for Tests",
    description="Integrating automated tests into continuous integration pipelines "
                "using Jenkins, GitLab CI, or GitHub Actions. Automated test execution, "
                "reporting, and failure notifications.",
    category=SkillCategory.DEVOPS,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=60,
    prerequisites=[pytest_framework.id, git_version_control.id],
)

# ============================================================================
# SCENARIO 2: Java Backend Developer → Cloud Architect
# ============================================================================
# Rationale: Natural progression for developers moving to infrastructure
# Challenge: Paradigm shift from code to architecture
# ============================================================================

# Java Backend Skills
java_programming = Skill(
    id=UUID("00000000-0000-0000-0000-000000000010"),
    name="Java Programming",
    description="Object-oriented programming with Java, including core concepts like "
                "inheritance, polymorphism, interfaces, generics, and collections framework. "
                "Java 11+ features and best practices.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=100,
    prerequisites=[],
)

spring_boot = Skill(
    id=UUID("00000000-0000-0000-0000-000000000011"),
    name="Spring Boot Framework",
    description="Building RESTful microservices with Spring Boot, including dependency injection, "
                "Spring Data JPA, Spring Security, and Spring Cloud components. "
                "Application configuration and deployment.",
    category=SkillCategory.PROGRAMMING,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=120,
    prerequisites=[java_programming.id],
)

sql_databases = Skill(
    id=UUID("00000000-0000-0000-0000-000000000012"),
    name="SQL and Relational Databases",
    description="Database design, SQL queries, indexing, transactions, and normalization. "
                "Working with PostgreSQL or MySQL for application data persistence. "
                "Performance optimization and query tuning.",
    category=SkillCategory.DATABASES,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[],
)

# Containerization
docker_basics = Skill(
    id=UUID("00000000-0000-0000-0000-000000000013"),
    name="Docker Containerization",
    description="Container concepts, creating Dockerfiles, building and managing images, "
                "docker-compose for multi-container applications. Container networking "
                "and volume management for stateful applications.",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=50,
    prerequisites=[],
)

# Orchestration
kubernetes_fundamentals = Skill(
    id=UUID("00000000-0000-0000-0000-000000000014"),
    name="Kubernetes Fundamentals",
    description="Container orchestration with Kubernetes: pods, deployments, services, "
                "ConfigMaps, secrets, and persistent volumes. Understanding cluster architecture, "
                "kubectl commands, and basic troubleshooting.",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=100,
    prerequisites=[docker_basics.id],
)

# Cloud Platforms
aws_cloud_services = Skill(
    id=UUID("00000000-0000-0000-0000-000000000015"),
    name="AWS Cloud Services",
    description="Amazon Web Services fundamentals: EC2, S3, RDS, VPC, IAM, Lambda, "
                "API Gateway, and CloudFormation. Understanding cloud architecture patterns, "
                "security best practices, and cost optimization.",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=120,
    prerequisites=[],
)

# Infrastructure as Code
terraform_iac = Skill(
    id=UUID("00000000-0000-0000-0000-000000000016"),
    name="Terraform (Infrastructure as Code)",
    description="Declarative infrastructure provisioning with Terraform. Writing HCL configuration, "
                "managing state, modules, workspaces, and best practices for multi-environment deployments. "
                "Integration with cloud providers (AWS, Azure, GCP).",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.HIGH,
    estimated_hours=80,
    prerequisites=[aws_cloud_services.id],
)

# Architecture Skills
cloud_architecture_patterns = Skill(
    id=UUID("00000000-0000-0000-0000-000000000017"),
    name="Cloud Architecture Patterns",
    description="Designing scalable, resilient, and cost-effective cloud architectures. "
                "Patterns like microservices, serverless, event-driven architecture, "
                "CQRS, and API gateway. High availability and disaster recovery strategies.",
    category=SkillCategory.CLOUD_INFRASTRUCTURE,
    complexity=ComplexityLevel.VERY_HIGH,
    estimated_hours=100,
    prerequisites=[aws_cloud_services.id, kubernetes_fundamentals.id],
)

monitoring_observability = Skill(
    id=UUID("00000000-0000-0000-0000-000000000018"),
    name="Monitoring and Observability",
    description="Application and infrastructure monitoring using Prometheus, Grafana, "
                "ELK stack, or CloudWatch. Implementing logging, metrics, and distributed tracing. "
                "Setting up alerts and SLAs.",
    category=SkillCategory.DEVOPS,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[kubernetes_fundamentals.id],
)

# ============================================================================
# SCENARIO 3: Accountant → Data Analyst
# ============================================================================
# Rationale: Leveraging domain knowledge while adding technical skills
# Challenge: Learning programming and statistics from non-technical background
# ============================================================================

# Accounting Skills
financial_accounting = Skill(
    id=UUID("00000000-0000-0000-0000-000000000020"),
    name="Financial Accounting",
    description="Understanding financial statements, general ledger, accounts payable/receivable, "
                "reconciliation processes, and compliance with accounting standards (GAAP/IFRS). "
                "Experience with accounting software like QuickBooks or SAP.",
    category=SkillCategory.DOMAIN_KNOWLEDGE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=200,  # Assumed already mastered
    prerequisites=[],
)

excel_advanced = Skill(
    id=UUID("00000000-0000-0000-0000-000000000021"),
    name="Advanced Excel for Analysis",
    description="Expert-level Excel including pivot tables, VLOOKUP/XLOOKUP, Power Query, "
                "macros, and financial modeling. Data cleaning, transformation, and "
                "visualization using Excel charts and conditional formatting.",
    category=SkillCategory.TOOLS,
    complexity=ComplexityLevel.LOW,
    estimated_hours=40,
    prerequisites=[financial_accounting.id],
)

# Data Transition Skills
python_for_data = Skill(
    id=UUID("00000000-0000-0000-0000-000000000022"),
    name="Python for Data Analysis",
    description="Python programming focused on data manipulation with pandas, "
                "data cleaning, handling missing values, merging datasets, and "
                "time series analysis. Introduction to Jupyter notebooks for exploratory analysis.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=80,
    prerequisites=[],
)

sql_for_analysts = Skill(
    id=UUID("00000000-0000-0000-0000-000000000023"),
    name="SQL for Data Analysis",
    description="Writing complex SQL queries for data extraction and analysis. "
                "Joins, subqueries, window functions, CTEs, and aggregations. "
                "Understanding database schemas and query optimization.",
    category=SkillCategory.DATABASES,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[],
)

# Data Visualization
data_visualization = Skill(
    id=UUID("00000000-0000-0000-0000-000000000024"),
    name="Data Visualization",
    description="Creating effective visualizations using Matplotlib, Seaborn, and Plotly in Python. "
                "Understanding visualization best practices, choosing appropriate chart types, "
                "and storytelling with data. Dashboard creation fundamentals.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.LOW,
    estimated_hours=40,
    prerequisites=[python_for_data.id],
)

# BI Tools
power_bi = Skill(
    id=UUID("00000000-0000-0000-0000-000000000025"),
    name="Power BI",
    description="Business intelligence and reporting with Microsoft Power BI. "
                "Data modeling, DAX formulas, creating interactive dashboards, "
                "and publishing reports. Power Query for data transformation.",
    category=SkillCategory.TOOLS,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=60,
    prerequisites=[excel_advanced.id, sql_for_analysts.id],
)

# Statistics
statistics_fundamentals = Skill(
    id=UUID("00000000-0000-0000-0000-000000000026"),
    name="Statistics for Data Analysis",
    description="Descriptive statistics, probability distributions, hypothesis testing, "
                "correlation and regression analysis. Understanding statistical significance "
                "and confidence intervals for data-driven decision making.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=70,
    prerequisites=[python_for_data.id],
)

# Advanced Analytics
financial_data_analysis = Skill(
    id=UUID("00000000-0000-0000-0000-000000000027"),
    name="Financial Data Analysis",
    description="Applying data analysis techniques to financial data: revenue forecasting, "
                "budget variance analysis, KPI tracking, and profitability analysis. "
                "Combining domain knowledge with analytical tools.",
    category=SkillCategory.DATA_SCIENCE,
    complexity=ComplexityLevel.MEDIUM,
    estimated_hours=50,
    prerequisites=[financial_accounting.id, python_for_data.id, statistics_fundamentals.id],
)


# ============================================================================
# Profession Definitions
# ============================================================================

profession_manual_qa = Profession(
    id=UUID("10000000-0000-0000-0000-000000000001"),
    name="Manual QA Engineer",
    description="Quality assurance professional focused on manual testing of software applications",
    required_skills={
        manual_testing_basics.id: SkillLevel.ADVANCED,
        test_documentation.id: SkillLevel.INTERMEDIATE,
    },
    industry="Software Development",
)

profession_automation_qa = Profession(
    id=UUID("10000000-0000-0000-0000-000000000002"),
    name="Automation QA Engineer",
    description="QA engineer specializing in automated testing frameworks and CI/CD integration",
    required_skills={
        programming_basics.id: SkillLevel.INTERMEDIATE,
        test_automation_fundamentals.id: SkillLevel.ADVANCED,
        selenium_webdriver.id: SkillLevel.ADVANCED,
        pytest_framework.id: SkillLevel.INTERMEDIATE,
        api_testing.id: SkillLevel.INTERMEDIATE,
        ci_cd_integration.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[git_version_control.id],
    industry="Software Development",
)

profession_java_backend = Profession(
    id=UUID("10000000-0000-0000-0000-000000000003"),
    name="Java Backend Developer",
    description="Software engineer building server-side applications with Java and Spring",
    required_skills={
        java_programming.id: SkillLevel.ADVANCED,
        spring_boot.id: SkillLevel.ADVANCED,
        sql_databases.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[docker_basics.id],
    industry="Software Development",
)

profession_cloud_architect = Profession(
    id=UUID("10000000-0000-0000-0000-000000000004"),
    name="Cloud Architect",
    description="Architect designing and implementing scalable cloud infrastructure solutions",
    required_skills={
        aws_cloud_services.id: SkillLevel.EXPERT,
        kubernetes_fundamentals.id: SkillLevel.ADVANCED,
        terraform_iac.id: SkillLevel.ADVANCED,
        cloud_architecture_patterns.id: SkillLevel.EXPERT,
        docker_basics.id: SkillLevel.ADVANCED,
    },
    nice_to_have_skills=[spring_boot.id, monitoring_observability.id],
    industry="Cloud Computing",
)

profession_accountant = Profession(
    id=UUID("10000000-0000-0000-0000-000000000005"),
    name="Accountant",
    description="Financial professional managing accounting records and financial reporting",
    required_skills={
        financial_accounting.id: SkillLevel.EXPERT,
        excel_advanced.id: SkillLevel.ADVANCED,
    },
    industry="Finance",
)

profession_data_analyst = Profession(
    id=UUID("10000000-0000-0000-0000-000000000006"),
    name="Data Analyst",
    description="Analyst extracting insights from data using statistical methods and visualization",
    required_skills={
        python_for_data.id: SkillLevel.ADVANCED,
        sql_for_analysts.id: SkillLevel.ADVANCED,
        data_visualization.id: SkillLevel.INTERMEDIATE,
        statistics_fundamentals.id: SkillLevel.INTERMEDIATE,
        power_bi.id: SkillLevel.INTERMEDIATE,
    },
    nice_to_have_skills=[excel_advanced.id],
    industry="Data & Analytics",
)


# ============================================================================
# Data Access Functions
# ============================================================================

def get_all_skills() -> List[Skill]:
    """Return all skills across all scenarios."""
    return [
        # Scenario 1: QA
        manual_testing_basics,
        test_documentation,
        programming_basics,
        git_version_control,
        test_automation_fundamentals,
        selenium_webdriver,
        api_testing,
        pytest_framework,
        ci_cd_integration,
        # Scenario 2: Cloud
        java_programming,
        spring_boot,
        sql_databases,
        docker_basics,
        kubernetes_fundamentals,
        aws_cloud_services,
        terraform_iac,
        cloud_architecture_patterns,
        monitoring_observability,
        # Scenario 3: Data
        financial_accounting,
        excel_advanced,
        python_for_data,
        sql_for_analysts,
        data_visualization,
        power_bi,
        statistics_fundamentals,
        financial_data_analysis,
    ]


def get_all_professions() -> List[Profession]:
    """Return all profession definitions."""
    return [
        profession_manual_qa,
        profession_automation_qa,
        profession_java_backend,
        profession_cloud_architect,
        profession_accountant,
        profession_data_analyst,
    ]


def get_profession_by_id(profession_id: UUID) -> Profession:
    """Get specific profession by ID."""
    professions = {p.id: p for p in get_all_professions()}
    return professions.get(profession_id)


def get_skill_by_id(skill_id: UUID) -> Skill:
    """Get specific skill by ID."""
    skills = {s.id: s for s in get_all_skills()}
    return skills.get(skill_id)
