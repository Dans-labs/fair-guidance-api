
from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi

from app.api import router as api_router
from app.config import settings
import yaml

app = FastAPI(
    title=settings.project_name,
    openapi_url=settings.openapi_url,
    docs_url=settings.docs_url,
    redoc_url=settings.redoc_url,
    swagger_ui_parameters={"defaultModelsExpandDepth": -1},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# @app.get("/openapi.yaml", include_in_schema=False)
# def get_openapi_yaml():
#     """Return OpenAPI schema as YAML"""
#     openapi_schema = get_openapi(
#         title=app.title,
#         version="1.0.0",
#         description="FAIR Guidance API",
#         routes=app.routes,
#     )
#     return Response(content=yaml.dump(openapi_schema), media_type="application/yaml")
app.include_router(api_router)
