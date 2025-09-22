
from pydantic import BaseModel

# class Actors(BaseModel):
#     lodACT: str | None = None
#     labelActor: str | None = None
#     descActor: str | None = None
#     lodACT_V: str | None = None
#
#     class Config:
#         from_attributes = True

class Actor(BaseModel):
    id: str | None = None
    label: str | None = None
    motivationid: str | None = None

    class Config:
        from_attributes = True
