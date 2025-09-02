
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.domains import Domains
from app.crud import domains as crud

router = APIRouter(prefix="/domains", tags=["Domains"])

@router.get("/", response_model=list[Domains])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{id}", response_model=Domains)
def get_item(id: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, id)
    if not item:
        raise HTTPException(status_code=404, detail="domains not found")
    return item
