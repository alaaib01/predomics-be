"""
FastAPI Dependencies
Reusable dependency injection functions
"""
from typing import Generator
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials


# Example: Database session dependency
# async def get_db() -> Generator:
#     """Get database session"""
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()


# Example: Authentication dependency
security = HTTPBearer(auto_error=False)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    Validate JWT token and return current user
    TODO: Implement actual JWT validation
    """
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authentication credentials"
        )
    
    # TODO: Validate token and extract user
    # For now, just return a placeholder
    return {"username": "user"}


# Example: Optional authentication
async def get_current_user_optional(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    """
    Optional authentication - returns None if not authenticated
    """
    if credentials is None:
        return None
    
    # TODO: Validate token
    return {"username": "user"}
