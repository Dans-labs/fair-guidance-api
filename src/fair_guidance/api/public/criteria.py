
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.fair_guidance.crud.criteria import get_all_principle, get_by_principleid, get_by_motivationid
from src.fair_guidance.database import get_db
from src.fair_guidance.schemas.criteria import CriteriaPrinciple, Criteria

router = APIRouter(prefix="/criteria", tags=["Criteria"])

@router.get("/principle", response_model=list[CriteriaPrinciple])
@router.get("/principle/{principleID}", response_model=list[CriteriaPrinciple])
def list_items(principleID: str = None, db: Session = Depends(get_db)):
    if principleID is None:
        return get_all_principle(db)
    item = get_by_principleid(db, principleID)
    if not item:
        raise HTTPException(status_code=404, detail="No Criteria found")
    return item

@router.get("/motivation/{motivationID}", response_model=list[Criteria])
def get_item(motivationID: str, db: Session = Depends(get_db)):
    item = get_by_motivationid(db, motivationID)
    if not item:
        raise HTTPException(status_code=404, detail="Criteria not found")
    return item
