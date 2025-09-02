
from pydantic import BaseModel

class GuidanceElements(BaseModel):
    id: str | None = None
    label: str | None = None
    description: str | None = None
    body: str | None = None
    motivationid: str | None = None

    class Config:
        from_attributes = True
