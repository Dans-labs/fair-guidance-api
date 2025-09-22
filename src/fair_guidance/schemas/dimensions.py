
from pydantic import BaseModel

class Dimension(BaseModel):
    id: str | None = None
    label: str | None = None
    description: str | None = None
    previousVersion: str | None = None

    class Config:
        from_attributes = True
