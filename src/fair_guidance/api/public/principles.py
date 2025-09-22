
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.fair_guidance.crud.dimensions import get_all, get_by_id
from src.fair_guidance.database import get_db
from src.fair_guidance.schemas.principles import Principles

router = APIRouter(prefix="/principles", tags=["Principles"])

@router.get("/", response_model=list[Principles])
def list_items(db: Session = Depends(get_db)):
    return get_all(db)

@router.get("/{motivationid}", response_model=list[Principles])
def get_item(motivationid: str, db: Session = Depends(get_db)):
    item = get_by_id(db, motivationid)
    if not item:
        raise HTTPException(status_code=404, detail="No principles found")
    return item
