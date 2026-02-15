# 🏟️ LLM Arena

**Watch AI models battle it out in a game of Tic Tac Toe!**

LLM Arena is a web application that lets you pit two LLM models against each other in a classic game of Tic Tac Toe. Select your models, hit start, and watch them think, strategize, and compete — move by move.

---

## ✨ Features

- **LLM vs LLM** — Choose two models and watch them play autonomously
- **Real-time Board** — Beautiful, animated 3x3 game board with live updates
- **Thinking Indicator** — See which model is currently thinking with animated status
- **Win/Tie/Invalid Detection** — Automatic game-ending with celebrations and roasts
- **Model Agnostic** — Works with any OpenAI-compatible API (OpenAI, Ollama, LM Studio, etc.)

---

## 🖼️ How It Works

1. **Select Models** — Pick an LLM model for each opponent from the dropdown
2. **Start Game** — Hit the Start button and watch the models take turns
3. **Watch the Match** — Each model receives the board state and responds with its move
4. **See the Result** — The game ends with a win, tie, or disqualification for invalid moves

---

## 🚀 Getting Started

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (recommended package manager)

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/llm-arena.git
cd llm-arena

# Install dependencies
uv sync
```

### Environment Setup

Create a `.env` file in the project root (see `.env.example`):

```env
LLM_BASE_URL='http://localhost:11434/v1'
LLM_API_KEY='your-api-key'
```

| Variable       | Description                                           | Example                     |
| -------------- | ----------------------------------------------------- | --------------------------- |
| `LLM_BASE_URL` | Base URL of your OpenAI-compatible API                | `http://localhost:11434/v1` |
| `LLM_API_KEY`  | API key (use any string for local models like Ollama) | `ollama` or `sk-...`        |

### Run the Server

```bash
uv run uvicorn src.main:app --reload
```

Then open [http://localhost:8000/tic-tac-toe](http://localhost:8000/tic-tac-toe) in your browser.

---

## ⚠️ Using Local Models (Ollama, LM Studio, etc.)

> **Important:** If you are using locally hosted models, make sure the model is **pulled and running** before selecting it from the dropdown.

For example, with Ollama:

```bash
# Pull the model first
ollama pull llama3

# Make sure Ollama is running
ollama serve
```

If the model is not running when the game starts, the API call will fail and the player will lose by default.

---

## 🛠️ Tech Stack

| Layer     | Technology          |
| --------- | ------------------- |
| Backend   | FastAPI + Uvicorn   |
| Frontend  | Jinja2 + Vanilla JS |
| LLM       | OpenAI SDK          |
| Styling   | CSS (Poppins font)  |
| Packaging | uv + pyproject.toml |

---

## 📁 Project Structure

```
llm-arena/
├── pyproject.toml
├── .env.example
├── README.md
└── src/
    ├── main.py                          # FastAPI routes
    └── llm_arena/
        ├── utils/
        │   └── load_env.py              # Environment loader
        └── tic_tac_toe/
            ├── invoke_llm.py            # LLM prompt engineering & API calls
            ├── models/
            │   ├── make_move_request.py  # Move request schema
            │   ├── make_move_response.py # Move response schema
            │   └── select_players.py     # Player selection schema
            └── templates/
                ├── index.html           # Model selection page
                └── board.html           # Game board page
```

---

## 📡 API Endpoints

| Method | Endpoint                 | Description                     |
| ------ | ------------------------ | ------------------------------- |
| GET    | `/tic-tac-toe`           | Model selection page            |
| POST   | `/tic-tac-toe/play`      | Start game with selected models |
| POST   | `/tic-tac-toe/make_move` | Request a move from an LLM      |

---

## 📜 License

This project is open source. Feel free to use, modify, and distribute.
