
from pydantic import BaseModel

class Criteria(BaseModel):
    id: str | None = None
    label: str | None = None
    description: str | None = None
    motivationid: str | None = None

    class Config:
        from_attributes = True

class CriteriaPrinciple(BaseModel):
    id: str | None = None
    label: str | None = None
    description: str | None = None
    uricriterion: str | None = None
    principleid: str | None = None
    principle: str | None = None
    motivationid: str | None = None

    class Config:
        from_attributes = True