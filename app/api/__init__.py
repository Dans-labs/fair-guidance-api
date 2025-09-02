
from fastapi import APIRouter
from app.api import dimensions
from app.api import actors
from app.api import focus
from app.api import domains
from app.api import guidancetype
from app.api import sources
from app.api import motivations
from app.api import principles
from app.api import criteria
from app.api import metrics
from app.api import tests
from app.api import guidance_elements
from app.api import guidance_export

router = APIRouter(prefix="/v1/registry")
router.include_router(dimensions.router)
router.include_router(actors.router)
router.include_router(focus.router)
router.include_router(domains.router)
router.include_router(guidancetype.router)
router.include_router(sources.router)
router.include_router(motivations.router)
router.include_router(principles.router)
router.include_router(criteria.router)
router.include_router(metrics.router)
router.include_router(tests.router)
router.include_router(guidance_elements.router)
router.include_router(guidance_export.router)
