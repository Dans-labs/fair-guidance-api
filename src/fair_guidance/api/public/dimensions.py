
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.fair_guidance.crud.dimensions import get_all
from src.fair_guidance.crud.dimensions import get_by_id
from src.fair_guidance.crud.tests import get_all
from src.fair_guidance.database import get_db
from src.fair_guidance.schemas.dimensions import Dimension

router = APIRouter(prefix="/dimensions", tags=["Dimensions"])

@router.get("/", response_model=list[Dimension])
def list_items(db: Session = Depends(get_db)):
    return get_all(db)

@router.get("/{id}", response_model=Dimension)
def get_item(id: str, db: Session = Depends(get_db)):
    item = get_by_id(db, id)
    if not item:
        raise HTTPException(status_code=404, detail="dimension not found")
    return item
