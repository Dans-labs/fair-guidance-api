from typing import List

from sqlalchemy import text
from sqlalchemy.orm import Session

from src.fair_guidance.schemas.guidance_export import GuidanceExport


def get_all_guidance_exports(db: Session) -> List[GuidanceExport]:
    print('eko get_all_guidance_exports')
    query = text("""
        SELECT "lodGDE", "labelGuidanceElement", "descGuidanceElement", "Actor", "Criterion", "Domain",
               "Guidance Focus", "Motivation", "Guidance Type", "Guidance Source", "Test", "Principle", "Metric"
        FROM cat_fair.api_resolved_export
        WHERE "labelGuidanceElement" IS NOT NULL
    """)
    result = db.execute(query)
    return [
        GuidanceExport(
            Title=row._mapping["labelGuidanceElement"],
            IRI=row._mapping["lodGDE"],
            Description=row._mapping["descGuidanceElement"],
            UserView="",  # Provide appropriate mapping or default
            Actor=row._mapping.get("Actor"),
            Criterion=row._mapping.get("Criterion"),
            Domain=row._mapping.get("Domain"),
            Focus=row._mapping.get("Guidance Focus"),
            Motivation=row._mapping.get("Motivation"),
            Test=row._mapping.get("Test"),
            Type=row._mapping.get("Guidance Type"),
            Source=row._mapping.get("Guidance Source"),
        )
        for row in result
    ]
