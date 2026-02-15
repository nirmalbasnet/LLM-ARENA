from pydantic import BaseModel

class SelectPlayersRequest(BaseModel):
    opponent1: str
    opponent2: str