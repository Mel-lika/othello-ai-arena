# Othello AI Arena

An AI-powered Othello (Reversi) game developed in Python, featuring adversarial search algorithms and heuristic-based decision-making.

## Overview

This project implements AI agents for the classic Othello board game (8×8). Two AI players compete against each other, selecting moves through search algorithms and evaluating board positions using strategic heuristics.

The main focus of this project is implementing and exploring AI decision-making techniques for turn-based, two-player games.

## AI Techniques

The AI agents use the following techniques:

- **Minimax Search:** Evaluating possible future game states.
- **Alpha-Beta Pruning:** Reducing unnecessary search branches.
- **Iterative Deepening:** Increasing search depth while respecting the time limit.
- **Move Ordering:** Prioritizing promising moves using positional weights.
- **Heuristic Evaluation:** Evaluating positions based on:
  - Positional square weights
  - Player mobility
  - Corner and edge control
  - Stable edge discs
  - Disc count difference
- **Time Management:** Limiting the computation time for each move.

## Graphical User Interface (GUI)

**Important note:** The graphical user interface was provided as a ready-made component for the assignment. I did not design, develop, or implement the GUI myself.

The GUI is part of the provided project framework. My work focused on the AI player implementation and its decision-making logic.

The provided interface includes:
- An 8×8 Othello board
- Black and white player indicators
- Current score display
- Legal move indicators
- Last-move and flipped-disc highlights
- AI thinking timer
- New Match functionality
- AI vs. AI gameplay

## Project Structure

```text
othello-ai-arena/
│
├── base_ai.py
├── board.py
├── gui.py
├── main.py
├── players.py
├── student_ai.py
│
└── students/
    ├── player1.py
    └── player2.py
```

## Technologies

- Python
- Object-Oriented Programming
- Game Theory
- Artificial Intelligence
- Search Algorithms
- Tkinter (provided GUI framework)

## How to Run

### Requirements

- Python 3.9 or newer
- Tkinter

No additional third-party Python packages are required.

### Run the Game

Clone the repository:

```bash
git clone https://github.com/Mel-lika/othello-ai-arena.git
```

Navigate to the project directory:

```bash
cd othello-ai-arena
```

Start the application:

```bash
python main.py
```

The application loads both AI players and starts a new match.

## Contributors

- Melika Jalali
- AmirMohammad Biarson
- Alireza Khademi

---

**Note:** This project was developed as an academic assignment focused on artificial intelligence and adversarial search in board games.
