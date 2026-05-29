# Tic-Tac-Toe AI

A simple command-line Tic-Tac-Toe game written in Python. You play as `X`, and the computer plays as `O`.

The AI uses the minimax algorithm, so it always chooses the best available move.

## Features

- Play Tic-Tac-Toe in the terminal
- Human player uses `X`
- AI player uses `O`
- Input validation for invalid or occupied positions
- Minimax-based AI for optimal gameplay
- Detects wins, losses, and draws

## Requirements

- Python 3

No external packages are required.

## How to Run

From this project folder, run:

```bash
python tictactoe.py
```

If your system uses `python3`, run:

```bash
python3 tictactoe.py
```

## How to Play

When prompted, enter a number from `1` to `9` to place your move.

The board positions are:

```text
1 | 2 | 3
--+---+--
4 | 5 | 6
--+---+--
7 | 8 | 9
```

The game ends when either player gets three in a row, or when the board is full.

## Project Structure

```text
tic tac toe/
├── README.md
└── tictactoe.py
```

## File Overview

- `tictactoe.py`: Main game file containing the board, player input, winner checking, AI move logic, and game loop.

