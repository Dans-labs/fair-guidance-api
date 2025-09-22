
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT "lodGDE" as id, "labelGuidanceElement" as label, "descGuidanceElement" as description, "bodyGuidanceElement" as body, "lodMTV" as motivationid FROM cat_fair."k_GuidanceElement" ORDER BY "labelGuidanceElement" """)
    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, id: str):
    query = text("""SELECT "lodGDE" as id, "labelGuidanceElement" as label, "descGuidanceElement" as description, "bodyGuidanceElement" as body, "lodMTV" as motivationid FROM cat_fair."k_GuidanceElement" WHERE "lodMTV" = :id""")
    result = db.execute(query, { "id": id })
    return [dict(row._mapping) for row in result] if result else None
