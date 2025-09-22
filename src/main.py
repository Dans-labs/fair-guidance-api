import logging
import os

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.fair_guidance.api import public, protected
from src.fair_guidance.commons import get_project_details, app_settings

APP_NAME = os.environ.get("APP_NAME", "Guidance API Service")
EXPOSE_PORT = os.environ.get("EXPOSE_PORT", 41210)
build_date = os.environ.get("BUILD_DATE", "unknown")
app = FastAPI(
    title=get_project_details(os.getenv("BASE_DIR"), ["name"])["name"],
    version=f"{get_project_details(os.getenv('BASE_DIR'), ["version"])["version"]} (Build Date: {build_date})",
     description=get_project_details(os.getenv("BASE_DIR"), ["description"])["description"],
    # openapi_url=settings.openapi_url,
    # docs_url=settings.docs_url,
    # redoc_url=settings.redoc_url,
    swagger_ui_parameters={"defaultModelsExpandDepth": -1},
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=app_settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# @src.get("/openapi.yaml", include_in_schema=False)
# def get_openapi_yaml():
#     """Return OpenAPI schema as YAML"""
#     openapi_schema = get_openapi(
#         title=src.title,
#         version="1.0.0",
#         description="FAIR Guidance API",
#         routes=src.routes,
#     )
#     return Response(content=yaml.dump(openapi_schema), media_type="application/yaml")
app.include_router(public.public_router)
app.include_router(protected.protected_router)


if __name__ == "__main__":
    num_workers = max(1, os.cpu_count() or 1)
    logging.info(f"=====Starting server with {num_workers} workers on port {EXPOSE_PORT} =====")
    print(f"Starting server with {num_workers} workers on port {EXPOSE_PORT}")
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=int(EXPOSE_PORT),
        workers=1,
        factory=False,
    )