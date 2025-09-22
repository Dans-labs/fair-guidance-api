
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT "lodGDM" as id, "labelGuidanceDimension" as label, "descGuidanceDimension" as description, "lodGDM_V" as previousVersion  FROM cat_fair."k_GuidanceDimension" """)
    result = db.execute(query)
    rows = list(result)
    return [dict(row._mapping) for row in rows]

def get_by_id(db: Session, id: str):
    query = text("""SELECT "lodGDM" as id, "labelGuidanceDimension" as label, "descGuidanceDimension" as description, "lodGDM_V" as previousVersion  FROM cat_fair."k_GuidanceDimension" WHERE "lodGDM" = :id""")
    result = db.execute(query, { "id": id }).fetchone()
    return dict(result._mapping) if result else None
