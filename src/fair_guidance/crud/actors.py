
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT "lodactor" as id, "labelactor" as label, "lodmtv" as motivationid FROM cat_fair.t_actor ORDER BY label """)
    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, motivationid: str):
    query = text("""SELECT "lodactor" as id, "labelactor" as label, "lodmtv" as motivationid FROM cat_fair.t_actor WHERE lodmtv = :id""")
    result = db.execute(query, { "id": motivationid }).fetchone()
    return dict(result._mapping) if result else None
