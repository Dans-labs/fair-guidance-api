
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.actors import Actor
from app.crud import actors as crud

router = APIRouter(prefix="/actors", tags=["Actors"])

@router.get("/", response_model=list[Actor])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{motivationid}", response_model=Actor)
def get_item(motivationid: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, motivationid)
    if not item:
        raise HTTPException(status_code=404, detail="actors not found")
    return item
