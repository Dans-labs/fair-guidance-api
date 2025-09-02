from typing import List
from app.schemas.guidance_export import GuidanceExport
from sqlalchemy.orm import Session


def get_all_guidance_exports(db: Session) -> List[GuidanceExport]:
    # Stub implementation: Replace with actual database query logic
    return [
        GuidanceExport(
            Title="Sample Title",
            IRI="http://example.com/iri",
            Description="Sample description",
            UserView="Sample view",
            Actor="Sample actor",
            Criterion="Sample criterion",
            Domain="Sample domain",
            Focus="Sample focus",
            Motivation="Sample motivation",
            Test="Sample test",
            Type="Sample type",
            Source="Sample source",
        )
    ]