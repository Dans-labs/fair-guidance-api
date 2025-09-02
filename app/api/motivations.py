
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.motivations import Motivations
from app.crud import motivations as crud

router = APIRouter(prefix="/motivations", tags=["Motivations"])

@router.get("/", response_model=list[Motivations])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{parentid}", response_model=Motivations)
def get_item(parentid: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, parentid)
    if not item:
        raise HTTPException(status_code=404, detail="motivations not found")
    return item
