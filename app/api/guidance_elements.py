
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.guidance_elements import GuidanceElements
from app.crud import guidance_elements as crud

router = APIRouter(prefix="/guidance_elements", tags=["Guidance Elements"])

@router.get("/", response_model=list[GuidanceElements])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{motivationid}", response_model=list[GuidanceElements])
def get_item(motivationid: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, motivationid)
    if not item:
        raise HTTPException(status_code=404, detail="guidance_elements not found")
    return item
