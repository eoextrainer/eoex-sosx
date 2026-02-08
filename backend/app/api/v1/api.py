from __future__ import annotations

from fastapi import APIRouter

from app.api.v1.endpoints import (
    auth,
    feature_requests,
    groups,
    health,
    modules,
    roles,
    users,
)

api_router = APIRouter()

api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(roles.router, prefix="/roles", tags=["roles"])
api_router.include_router(modules.router, prefix="/modules", tags=["modules"])
api_router.include_router(groups.router, prefix="/groups", tags=["groups"])
api_router.include_router(
    feature_requests.router, prefix="/feature-requests", tags=["feature-requests"]
)
