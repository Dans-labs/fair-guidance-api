
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.principles import Principles
from app.crud import principles as crud

router = APIRouter(prefix="/principles", tags=["Principles"])

@router.get("/", response_model=list[Principles])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{motivationid}", response_model=list[Principles])
def get_item(motivationid: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, motivationid)
    if not item:
        raise HTTPException(status_code=404, detail="No principles found")
    return item
