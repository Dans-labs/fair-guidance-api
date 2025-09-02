
from pydantic import BaseModel

class Focus(BaseModel):
    id: str | None = None
    label: str | None = None
    description: str | None = None

    class Config:
        from_attributes = True
