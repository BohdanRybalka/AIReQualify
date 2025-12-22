"""
FastAPI Application Entry Point.

This is the main application file that:
1. Initializes FastAPI
2. Configures middleware (CORS)
3. Registers API routes
4. Provides OpenAPI documentation
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging

from backend.config import settings
from backend.api.routes import skills, professions, pathfinding

# Configure logging
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title=settings.PROJECT_NAME,
    description=settings.DESCRIPTION,
    version=settings.VERSION,
    docs_url="/docs",  # Swagger UI
    redoc_url="/redoc",  # ReDoc
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Health check endpoint
@app.get("/health", tags=["System"])
def health_check():
    """
    Health check endpoint for monitoring.

    Returns:
        dict: System status
    """
    return {
        "status": "healthy",
        "version": settings.VERSION,
        "service": settings.PROJECT_NAME,
    }


# Root endpoint
@app.get("/", tags=["System"])
def root():
    """
    Root endpoint with API information.

    Returns:
        dict: API metadata
    """
    return {
        "name": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "description": settings.DESCRIPTION,
        "docs_url": "/docs",
        "redoc_url": "/redoc",
        "endpoints": {
            "skills": f"{settings.API_V1_PREFIX}/skills",
            "professions": f"{settings.API_V1_PREFIX}/professions",
            "pathfinding": f"{settings.API_V1_PREFIX}/pathfinding",
        },
    }


# Include routers
app.include_router(skills.router, prefix=settings.API_V1_PREFIX)
app.include_router(professions.router, prefix=settings.API_V1_PREFIX)
app.include_router(pathfinding.router, prefix=settings.API_V1_PREFIX)


# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """
    Catch-all exception handler for unhandled errors.

    Logs error and returns generic message to client.
    """
    logger.error(f"Unhandled exception: {exc}", exc_info=True)

    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": "An unexpected error occurred. Please try again later.",
        },
    )


# Startup event
@app.on_event("startup")
async def startup_event():
    """
    Application startup tasks.

    Pre-loads models and builds knowledge graph for faster first request.
    """
    logger.info(f"Starting {settings.PROJECT_NAME} v{settings.VERSION}")
    logger.info("Warming up ML models...")

    try:
        # Preload embedder (lazy initialization)
        from backend.infrastructure.ml.sentence_embedder import get_embedder
        embedder = get_embedder()
        logger.info("✓ Sentence embedder loaded")

        # Pre-build knowledge graph
        from backend.api.routes.pathfinding import get_knowledge_graph
        graph = get_knowledge_graph()
        stats = graph.get_graph_stats()
        logger.info(f"✓ Knowledge graph built: {stats}")

        logger.info("Application ready!")

    except Exception as e:
        logger.error(f"Startup failed: {e}", exc_info=True)
        raise


# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown tasks."""
    logger.info("Shutting down application...")


if __name__ == "__main__":
    import uvicorn

    # Run with uvicorn
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,  # Auto-reload on code changes (development only)
        log_level="info",
    )
