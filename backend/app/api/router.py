"""Top-level `/api` router."""

from fastapi import APIRouter

from app.api.catalog import router as catalog_router
from app.api.health import router as health_router
from app.api.projects import router as projects_router

api_router = APIRouter(prefix="/api")
api_router.include_router(health_router)
api_router.include_router(projects_router)
api_router.include_router(catalog_router)
