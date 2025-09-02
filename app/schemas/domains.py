
from pydantic import BaseModel

class Domains(BaseModel):
    id: str | None = None
    label: str | None = None
    description: str | None = None
    uridomain: str | None = None
    parent_id: str | None = None

    class Config:
        from_attributes = True
