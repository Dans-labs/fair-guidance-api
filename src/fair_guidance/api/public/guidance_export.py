from typing import List

from fastapi import APIRouter, Depends, HTTPException, Header
from fastapi.responses import JSONResponse, Response
from sqlalchemy.orm import Session

from src.fair_guidance.crud.guidance_export import get_all_guidance_exports
from src.fair_guidance.database import get_db
from src.fair_guidance.schemas.guidance_export import GuidanceExport

router = APIRouter(prefix="/guidance_export", tags=["Guidance Export"])

@router.get(
    "/",
    response_model=List[GuidanceExport],
    responses={
        200: {
            "description": "A dump of Guidance objects for export.",
            "content": {
                "application/json": {},
                "text/csv": {"schema": {"type": "string", "format": "binary"}}
            },
        },
        406: {"description": "Not Acceptable. The requested format is not supported."},
    },
)
async def get_guidance_export_list(
    accept: str = Header(default="application/json"),
    db: Session = Depends(get_db)
):
    if accept not in ["application/json", "text/csv"]:
        raise HTTPException(status_code=406, detail="Not Acceptable. The requested format is not supported.")

    guidance_exports = get_all_guidance_exports(db)

    if accept == "application/json":
        return JSONResponse(content=[export.dict() for export in guidance_exports])
    elif accept == "text/csv":
        csv_data = "Title,IRI,Description,UserView,Actor,Criterion,Domain,Focus,Motivation,Test,Type,Source\n"
        csv_data += "\n".join(
            ",".join([str(getattr(export, field, "")) for field in export.dict().keys()])
            for export in guidance_exports
        )
        return Response(content=csv_data, media_type="text/csv")