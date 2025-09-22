
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT lodpri as id, labelprinciple as label, descprinciple as description, lodmtv as motivationid FROM cat_fair.p_principle ORDER BY labelPrinciple """)
    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, id: str):
    query = text("""SELECT lodpri as id, labelprinciple as label, descprinciple as description, lodmtv as motivationid FROM cat_fair.p_principle WHERE "lodmtv" = :id""")
    result = db.execute(query, { "id": id })
    return [dict(row._mapping) for row in result] if result else None
