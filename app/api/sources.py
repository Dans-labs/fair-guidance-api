
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.sources import Sources
from app.crud import sources as crud

router = APIRouter(prefix="/sources", tags=["Sources"])

@router.get("/", response_model=list[Sources])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{id}", response_model=Sources)
def get_item(id: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, id)
    if not item:
        raise HTTPException(status_code=404, detail="sources not found")
    return item
