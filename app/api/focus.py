
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.focus import Focus
from app.crud import focus as crud

router = APIRouter(prefix="/focus", tags=["Focus"])

@router.get("/", response_model=list[Focus])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{id}", response_model=Focus)
def get_item(id: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, id)
    if not item:
        raise HTTPException(status_code=404, detail="Focus not found")
    return item
