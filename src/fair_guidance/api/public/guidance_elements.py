
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.fair_guidance.crud.dimensions import get_all, get_by_id
from src.fair_guidance.database import get_db
from src.fair_guidance.schemas.guidance_elements import GuidanceElements

router = APIRouter(prefix="/guidance_elements", tags=["Guidance Elements"])

@router.get("/", response_model=list[GuidanceElements])
def list_items(db: Session = Depends(get_db)):
    return get_all(db)

@router.get("/{motivationid}", response_model=list[GuidanceElements])
def get_item(motivationid: str, db: Session = Depends(get_db)):
    item = get_by_id(db, motivationid)
    if not item:
        raise HTTPException(status_code=404, detail="guidance_elements not found")
    return item
