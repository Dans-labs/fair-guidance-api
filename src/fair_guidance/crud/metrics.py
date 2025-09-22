
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT lodmtr as id, labelmetric as label, descrmetric as description, urlmetric as urimetric, lodmtv as motivationid FROM cat_fair.p_metric ORDER BY labelMetric""")
    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, id: str):
    query = text("""SELECT lodmtr as id, labelmetric as label, descrmetric as description, urlmetric as urimetric, lodmtv as motivationid FROM cat_fair.p_metric WHERE lodMTV = :id""")
    result = db.execute(query, { "id": id })
    return [dict(row._mapping) for row in result] if result else None
