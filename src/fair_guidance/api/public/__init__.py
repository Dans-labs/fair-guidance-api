
from fastapi import APIRouter

from src.fair_guidance.api.public import actors
from src.fair_guidance.api.public import criteria
from src.fair_guidance.api.public import (dimensions)
from src.fair_guidance.api.public import domains
from src.fair_guidance.api.public import focus
from src.fair_guidance.api.public import guidance_elements
from src.fair_guidance.api.public import guidance_export
from src.fair_guidance.api.public import guidancetype
from src.fair_guidance.api.public import metrics
from src.fair_guidance.api.public import motivations
from src.fair_guidance.api.public import principles
from src.fair_guidance.api.public import sources
from src.fair_guidance.api.public import tests

public_router = APIRouter(prefix="/v1/registry")
public_router.include_router(dimensions.router)
public_router.include_router(actors.router)
public_router.include_router(focus.router)
public_router.include_router(domains.router)
public_router.include_router(guidancetype.router)
public_router.include_router(sources.router)
public_router.include_router(motivations.router)
public_router.include_router(principles.router)
public_router.include_router(criteria.router)
public_router.include_router(metrics.router)
public_router.include_router(tests.router)
public_router.include_router(guidance_elements.router)
public_router.include_router(guidance_export.router)

