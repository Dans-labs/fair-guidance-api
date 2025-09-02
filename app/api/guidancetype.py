
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.guidancetype import Guidancetype
from app.crud import guidancetype as crud

router = APIRouter(prefix="/guidancetype", tags=["Guidancetype"])

@router.get("/", response_model=list[Guidancetype])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{id}", response_model=Guidancetype)
def get_item(id: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, id)
    if not item:
        raise HTTPException(status_code=404, detail="guidancetype not found")
    return item
