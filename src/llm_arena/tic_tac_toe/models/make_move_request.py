from pydantic import BaseModel

class MakeMoveRequest(BaseModel):
    opponent_player: str
    current_player: str
    board_state: list
    model: str