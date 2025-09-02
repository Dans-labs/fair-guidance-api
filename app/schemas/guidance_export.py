from pydantic import BaseModel, Field


class GuidanceExport(BaseModel):
    Title: str = Field(..., description="The title of the guidance export")
    IRI: str = Field(..., description="The Internationalized Resource Identifier")
    Description: str = Field(..., description="A description of the guidance export")
    UserView: str = Field(..., description="The user view associated with the export")
    Actor: str | None = Field(None, description="The actor involved in the export")
    Criterion: str | None = Field(None, description="The criterion for the export")
    Domain: str | None = Field(None, description="The domain of the export")
    Focus: str | None = Field(None, description="The focus of the export")
    Motivation: str | None = Field(None, description="The motivation for the export")
    Test: str | None = Field(None, description="The test associated with the export")
    Type: str | None = Field(None, description="The type of the export")
    Source: str | None = Field(None, description="The source of the export")

    class Config:
        from_attributes = True