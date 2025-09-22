
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT lodtes as id, labeltest as label, desctest as description, lodmtv as motivationid FROM cat_fair.p_test ORDER BY labelTest""")
    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, id: str):
    query = text("""SELECT lodtes as id, labeltest as label, desctest as description, lodmtv as motivationid FROM cat_fair.p_test WHERE lodMTV = :id""")
    result = db.execute(query, { "id": id })
    return [dict(row._mapping) for row in result] if result else None
