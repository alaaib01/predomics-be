"""
Health Check Endpoints
"""
from fastapi import APIRouter
from datetime import datetime
from app.core.config import settings

router = APIRouter()


@router.get("/health")
async def health_check():
    """
    Health check endpoint for monitoring
    """
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "version": settings.VERSION,
        "service": settings.PROJECT_NAME,
    }


@router.get("/ready")
async def readiness_check():
    """
    Readiness check for Kubernetes/container orchestration
    """
    # TODO: Add checks for database, cache, external services, etc.
    return {
        "status": "ready",
        "checks": {
            "database": "ok",  # TODO: Implement actual check
            "cache": "ok",     # TODO: Implement actual check
        }
    }
