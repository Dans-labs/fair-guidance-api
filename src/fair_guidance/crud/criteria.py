
from sqlalchemy import text
from sqlalchemy.orm import Session


def get_all_principle(db: Session):
    query = text("""SELECT distinct b.lodcri as id, b.labelcriterion as label,  b.desccriterion as description,  b.urlcriterion as uricriterion, a.lodpri as principleid, a.labelprinciple as principle, a.lodmtv as motivationid FROM cat_fair.p_principle_criterion ab JOIN cat_fair.p_principle a ON a.lodpri::text = ab.principle_lodpri::text JOIN cat_fair.p_criterion b ON b.lodcri::text = ab.criterion_lodcri::text""")
    result = db.execute(query)
    return [dict(row._mapping) for row in result] if result else None

def get_by_motivationid(db: Session, id: str):
    query = text("""SELECT lodcri as id, labelcriterion as label, desccriterion as description, lodmtv as motivationID FROM cat_fair.p_criterion WHERE lodmtv = :id""")
    result = db.execute(query, { "id": id })
    return [dict(row._mapping) for row in result] if result else None

def get_by_principleid(db: Session, id: str):
    query = text("""SELECT distinct b.lodcri as id, b.labelcriterion as label,  b.desccriterion as description,  b.urlcriterion as uricriterion, a.lodpri as principleid, a.labelprinciple as principle, a.lodmtv as motivationid FROM cat_fair.p_principle_criterion ab JOIN cat_fair.p_principle a ON a.lodpri::text = ab.principle_lodpri::text JOIN cat_fair.p_criterion b ON b.lodcri::text = ab.criterion_lodcri::text WHERE a.lodpri = :id""")
    result = db.execute(query, { "id": id })
    return [dict(row._mapping) for row in result] if result else None



