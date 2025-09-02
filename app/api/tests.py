
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.tests import Tests
from app.crud import tests as crud

router = APIRouter(prefix="/tests", tags=["Tests"])

@router.get("/", response_model=list[Tests])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{motivationid}", response_model=list[Tests])
def get_item(motivationid: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, motivationid)
    if not item:
        raise HTTPException(status_code=404, detail="tests not found")
    return item
