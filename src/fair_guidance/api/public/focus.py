
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.fair_guidance.crud.dimensions import get_all, get_by_id
from src.fair_guidance.database import get_db
from src.fair_guidance.schemas.focus import Focus

router = APIRouter(prefix="/focus", tags=["Focus"])

@router.get("/", response_model=list[Focus])
def list_items(db: Session = Depends(get_db)):
    return get_all(db)

@router.get("/{id}", response_model=Focus)
def get_item(id: str, db: Session = Depends(get_db)):
    item = get_by_id(db, id)
    if not item:
        raise HTTPException(status_code=404, detail="Focus not found")
    return item
