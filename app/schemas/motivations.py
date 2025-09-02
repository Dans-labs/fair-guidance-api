
from pydantic import BaseModel

class Motivations(BaseModel):
    id: str | None = None
    label: str | None = None
    description: str | None = None
    parent_id: str | None = None
    previousVersion: str | None = None

    class Config:
        from_attributes = True
