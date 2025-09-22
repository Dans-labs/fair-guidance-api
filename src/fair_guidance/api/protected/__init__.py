from fastapi import APIRouter

from src.fair_guidance.api.protected import guidance_import

protected_router = APIRouter(prefix="/v1/registry")

protected_router.include_router(guidance_import.protected_router)