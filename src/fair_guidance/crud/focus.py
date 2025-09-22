
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT "lodFKN" as id, "labelFocus" as label, "descFocus" as description FROM cat_fair."f_Guidance_Focus" ORDER BY "labelFocus" """)
    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, id: str):
    query = text("""SELECT "lodFKN" as id, "labelFocus" as label, "descFocus" as description FROM cat_fair."f_Guidance_Focus" WHERE "lodFKN" = :id""")
    result = db.execute(query, { "id": id }).fetchone()
    return dict(result._mapping) if result else None
