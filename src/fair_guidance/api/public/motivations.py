
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.fair_guidance.crud.dimensions import get_all, get_by_id
from src.fair_guidance.database import get_db
from src.fair_guidance.schemas.motivations import Motivations

router = APIRouter(prefix="/motivations", tags=["Motivations"])

@router.get("/", response_model=list[Motivations])
def list_items(db: Session = Depends(get_db)):
    return get_all(db)

@router.get("/{parentid}", response_model=Motivations)
def get_item(parentid: str, db: Session = Depends(get_db)):
    item = get_by_id(db, parentid)
    if not item:
        raise HTTPException(status_code=404, detail="motivations not found")
    return item
