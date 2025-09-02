
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.dimensions import Dimension
from app.crud import dimensions as crud

router = APIRouter(prefix="/dimensions", tags=["Dimensions"])

@router.get("/", response_model=list[Dimension])
def list_items(db: Session = Depends(get_db)):
    return crud.get_all(db)

@router.get("/{id}", response_model=Dimension)
def get_item(id: str, db: Session = Depends(get_db)):
    item = crud.get_by_id(db, id)
    if not item:
        raise HTTPException(status_code=404, detail="dimension not found")
    return item
