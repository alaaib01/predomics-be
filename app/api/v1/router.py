"""
Main API Router
Aggregates all API endpoints
"""
from fastapi import APIRouter

from app.api.v1.endpoints import health, example


api_router = APIRouter()

# Include all endpoint routers
api_router.include_router(health.router, tags=["Health"])
api_router.include_router(example.router, prefix="/example", tags=["Example"])

# Add more routers here as you build features
# api_router.include_router(users.router, prefix="/users", tags=["Users"])
# api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])
