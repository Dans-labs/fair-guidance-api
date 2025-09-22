
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all(db: Session):
    query = text("""SELECT "lodDOM" as id, "labelDomain" as label, "descDomain" as description, "uriDomain" as uridomain, "lodDOM_P" as parent_id FROM cat_fair.t_domain ORDER BY "labelDomain" """)



    result = db.execute(query)
    return [dict(row._mapping) for row in result]

def get_by_id(db: Session, id: str):
    query = text("""SELECT "lodDOM" as id, "labelDomain" as label, "descDomain" as description, "uriDomain" as uridomain, "lodDOM_P" as parent_id FROM cat_fair.t_domain WHERE "lodDOM" = :id""")
    result = db.execute(query, { "id": id }).fetchone()
    return dict(result._mapping) if result else None
