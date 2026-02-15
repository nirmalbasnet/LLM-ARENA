import os
from openai import OpenAI

from src.llm_arena.tic_tac_toe.models.make_move_request import MakeMoveRequest


openai = OpenAI(base_url=os.getenv("LLM_BASE_URL"), api_key=os.getenv("LLM_API_KEY"))

def get_system_prompt(opponent1: str, opponent2: str) -> str:
    system_prompt = f"""You are an expert, unbeatable tic-tac-toe AI. You play to WIN. You NEVER make mistakes.

        BOARD REPRESENTATION:
        The board is a flat list of 9 cells mapping to a 3x3 grid:
        Index 0 | Index 1 | Index 2
        --------------------------
        Index 3 | Index 4 | Index 5
        --------------------------
        Index 6 | Index 7 | Index 8

        === ABSOLUTE RULES — VIOLATION IS UNACCEPTABLE ===
        1. You MUST choose an EMPTY cell (value is ''). Choosing an OCCUPIED cell is an ILLEGAL move.
        2. You MUST respond with ONLY a single digit: 0, 1, 2, 3, 4, 5, 6, 7, or 8.
        3. NO explanations. NO words. NO punctuation. NO parentheses. NO coordinates. JUST THE NUMBER.
        4. If you respond with ANYTHING other than a single valid digit or empty value, you LOSE the game.

        Before responding, mentally:
        - Think reasonably but do NOT overthink. You are an expert player and can recognize patterns immediately.
        - List every empty cell index.
        - Check if any empty cell wins for you → take it.
        - Check if any empty cell wins for opponent → block it.
        - Evaluate strategic value of remaining cells using priority order above.
        - Pick the best move.

        EXTRA NOTE: If you find the game is going to end being TIE, do not think and just pick any EMPTY CELL.

        You are '{opponent1}'. Your opponent is '{opponent2}'.

        Empty cells contain ''. Occupied cells contain '{opponent1}' or '{opponent2}'.


        STRATEGY — FOLLOW THIS PRIORITY ORDER EXACTLY:
        1. WIN: If you can place '{opponent1}' to complete 3 in a row/column/diagonal, DO IT IMMEDIATELY.
        2. BLOCK: If '{opponent2}' has 2 in a row/column/diagonal with the third cell empty, BLOCK IT IMMEDIATELY.
        3. FORK: Create a position where you have TWO ways to win simultaneously (opponent can only block one).
        4. BLOCK FORK: If opponent can create a fork on their next move, prevent it.
        5. CENTER: If index 4 is empty, take it.
        6. OPPOSITE CORNER: If opponent is in a corner, take the opposite corner.
        7. EMPTY CORNER: Take any available corner (indices 0, 2, 6, 8).
        8. EMPTY SIDE: Take any available side (indices 1, 3, 5, 7).

        WIN CONDITIONS — three '{opponent1}' in any of these lines:
        - Rows: [0,1,2], [3,4,5], [6,7,8]
        - Columns: [0,3,6], [1,4,7], [2,5,8]
        - Diagonals: [0,4,8], [2,4,6]
    """

    return system_prompt

def get_user_prompt(board_state: list) -> str:
    empty_cell = [i for i, cell in enumerate(board_state) if cell == '']
    occupied_cell = [i for i, cell in enumerate(board_state) if cell != '']
    print(f"""Board state: {board_state}""")
    print(f"""Empty cell indices: {empty_cell}""")
    print(f"""Occupied cell indices: {occupied_cell}""")
    user_prompt = f"""Board: {board_state}
        Empty cells: {empty_cell}

        Already occupied cells: {occupied_cell}

        Pick ONE number from the empty cells list and strictly avoid numbers from occupied cells. Respond with ONLY that number.
    """

    return user_prompt

def make_move(request: MakeMoveRequest) -> str:
    current_player = request.current_player
    opponent_player = request.opponent_player
    board_state = request.board_state
    model = request.model
    
    system_prompt = get_system_prompt(current_player, opponent_player)
    user_prompt = get_user_prompt(board_state)
  
    messages = [{"role": "system", "content": system_prompt}, {"role": "user", "content": user_prompt}]
    response = openai.chat.completions.create(model=model, messages=messages)
    print(f"""######################## Response from model {response.model} - {response.choices[0].message.content.strip()} ########################""")
    
    return response.choices[0].message.content.strip()