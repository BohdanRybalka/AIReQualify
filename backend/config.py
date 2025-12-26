from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    API_V1_PREFIX: str = "/api/v1"
    PROJECT_NAME: str = "Intelligent Reskilling Pathfinding"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = (
        "A hybrid system combining Vector Space Models and Graph Theory "
        "for intelligent career reskilling path discovery"
    )

    SENTENCE_TRANSFORMER_MODEL: str = "all-MiniLM-L6-v2"
    EMBEDDING_DIMENSION: int = 384
    SIMILARITY_THRESHOLD: float = 0.3

    WEIGHT_SEMANTIC_DISTANCE: float = 0.5
    WEIGHT_COMPLEXITY_PENALTY: float = 0.3
    WEIGHT_TIME_REQUIRED: float = 0.2

    MAX_PATH_LENGTH: int = 10
    HEURISTIC_WEIGHT: float = 1.2

    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]

    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
