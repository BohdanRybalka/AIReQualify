"""
Configuration module for the Intelligent Reskilling Pathfinding system.

This module centralizes all configuration parameters, following the
12-factor app methodology for clean architecture.
"""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """
    Application settings with validation through Pydantic.

    This approach allows easy configuration switching between environments
    (dev/staging/prod) and validates configuration at startup.
    """

    # API Configuration
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Intelligent Reskilling Pathfinding"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = (
        "A hybrid system combining Vector Space Models and Graph Theory "
        "for intelligent career reskilling path discovery"
    )

    # ML Model Configuration
    SENTENCE_TRANSFORMER_MODEL: str = "all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384
    SIMILARITY_THRESHOLD: float = 0.3  # Minimum similarity to create edge

    # Graph Algorithm Configuration
    # Weights for multi-objective cost function: α, β, γ
    WEIGHT_SEMANTIC_DISTANCE: float = 0.5
    WEIGHT_COMPLEXITY_PENALTY: float = 0.3
    WEIGHT_TIME_REQUIRED: float = 0.2

    # Pathfinding Configuration
    MAX_PATH_LENGTH: int = 10  # Maximum number of skills in learning path
    HEURISTIC_WEIGHT: float = 1.2  # Weight for A* heuristic (>1 = faster, <1 = optimal)

    # CORS Configuration
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]

    # Logging
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = True


# Singleton instance
settings = Settings()
