from pydantic import BaseModel

class MakeMoveResponse(BaseModel):
    move: str