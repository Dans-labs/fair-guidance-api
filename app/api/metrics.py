
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.metrics import Metrics
from app.crud import metrics as crud

router = APIRouter(prefix="/metrics", tags=["Metrics"])

@router.get("/", response_model=list[Metrics])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{motivationid}", response_model=list[Metrics])
def get_item(motivationid: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, motivationid)
    if not item:
        raise HTTPException(status_code=404, detail="metrics not found")
    return item
