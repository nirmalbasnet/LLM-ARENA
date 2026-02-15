import src.llm_arena.utils.load_env  # noqa: F401
from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates

from src.llm_arena.tic_tac_toe.invoke_llm import make_move
from src.llm_arena.tic_tac_toe.models.make_move_request import MakeMoveRequest
from src.llm_arena.tic_tac_toe.models.select_players import SelectPlayersRequest
from src.llm_arena.tic_tac_toe.models.make_move_response import MakeMoveResponse

app = FastAPI()
template_directory = Jinja2Templates(directory="src/llm_arena/tic_tac_toe/templates")

@app.get("/tic-tac-toe")
def tic_tac_toe(request: Request):
    return template_directory.TemplateResponse("index.html", {"request": request})

@app.post("/tic-tac-toe/play")
def tic_tac_toe_players(select_request: SelectPlayersRequest, request: Request):
    return template_directory.TemplateResponse("board.html", {
        "request": request,
        "opponent1": select_request.opponent1,
        "opponent2": select_request.opponent2
    })

@app.post("/tic-tac-toe/make_move")
def make_move_endpoint(request: MakeMoveRequest) -> MakeMoveResponse:
    move = make_move(request)
    return {"move": move}
