
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT "lodTGE" as id, "labelTypeGuidanceElement" as label, "descTypeGuidanceElement" as description FROM cat_fair."k_Type_GuidanceElement" ORDER BY "labelTypeGuidanceElement" """)
    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, id: str):
    query = text("""SELECT "lodTGE" as id, "labelTypeGuidanceElement" as label, "descTypeGuidanceElement" as description FROM cat_fair."k_Type_GuidanceElement" WHERE "lodTGE" = :id""")
    result = db.execute(query, { "id": id }).fetchone()
    return dict(result._mapping) if result else None

