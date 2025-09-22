import logging
import os
from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, HTTPException, UploadFile, File, Request, Depends
from fastapi.responses import JSONResponse
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette import status

from src.fair_guidance.commons import app_settings
from src.fair_guidance.elastics.elastic import es_client
from src.fair_guidance.elastics.export_to_elastics import index_json, index

from sqlalchemy.orm import Session

from src.fair_guidance.crud.guidance_export import get_all_guidance_exports
from src.fair_guidance.database import get_db

protected_router = APIRouter(prefix="/guidance_export", tags=["Guidance Export"])

api_keys = [app_settings.FAIR_GUIDANCE_API_KEY]
security = HTTPBearer()



def auth_header(
    request: Request,
    auth_cred: Annotated[HTTPAuthorizationCredentials, Depends(security)],
):
    if not auth_cred or auth_cred.credentials not in api_keys:
        logging.error(f"Invalid credentials: {auth_cred}")

        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Forbidden"
        )


@protected_router.post("/upload_tsv", include_in_schema=False, dependencies=[Depends(auth_header)])
async def upload_tsv_file(file: UploadFile = File(...)):
    if not (file.filename.endswith(".tsv") and file.content_type in ["text/tab-separated-values", "text/plain"]):
        raise HTTPException(status_code=400, detail="Uploaded file is not a TSV file.")

    content = await file.read()
    try:
        lines = content.decode("utf-8").splitlines()
        for line in lines:
            if "\t" not in line:
                raise HTTPException(status_code=422, detail="File content is not valid TSV format.")
        # Process TSV content here as needed
        save_dir = Path(app_settings.SAVED_TSV_DIR)
        save_dir.mkdir(parents=True, exist_ok=True)
        save_path = save_dir / file.filename
        if not save_path.exists():
            save_path.touch()
        with open(save_path, "wb") as f:
            f.write(content)

        msg_result = index_json(str(save_path))

        return {"message": "TSV file uploaded and processed successfully.", "indexing_result": msg_result}
    except Exception:
        raise HTTPException(status_code=422, detail="Error processing TSV file.")


@protected_router.get("/elastic_indexes", include_in_schema=True, dependencies=[Depends(auth_header)])
def get_elastic_indexes():
    try:
        indices = es_client.cat.indices(format="json")
        index_names = [idx["index"] for idx in indices]
        return {"indexes": index_names}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})



@protected_router.post("/to_elastic", include_in_schema=True, dependencies=[Depends(auth_header)])
def export_to_elastic(db: Session = Depends(get_db)):
    try:
        guidance_exports = get_all_guidance_exports(db)
        data = [export.dict() for export in guidance_exports]
        if not data:
            raise HTTPException(status_code=404, detail="No guidance data found to export.")

        msg_result = index(data)

        return {"message": "Data exported to Elasticsearch successfully.", "indexing_result": msg_result}
    except HTTPException as he:
        raise he
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

