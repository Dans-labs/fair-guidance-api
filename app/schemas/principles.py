
from pydantic import BaseModel

class Principles(BaseModel):
    id: str | None = None
    label: str | None = None
    description: str | None = None
    motivationid: str | None = None


    class Config:
        from_attributes = True
