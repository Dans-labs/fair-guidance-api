
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT lodmtv as id, labelmotivation as label, decmotivation as description, lodmtv_p as parent_id, lodmtv_v as previousVersion FROM cat_fair.t_motivation ORDER BY "labelmotivation" """)
    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, id: str):
    query = text("""SELECT lodmtv as id, labelmotivation as label, decmotivation as description, lodmtv_p as parent_id, lodmtv_v as previousVersion FROM cat_fair.t_motivation WHERE "lodmtv_p" = :id""")
    result = db.execute(query, { "id": id }).fetchone()
    return dict(result._mapping) if result else None
