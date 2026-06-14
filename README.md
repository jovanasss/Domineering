<div align="center">

# Domineering AI

### A console implementation of the game **Domineering**, with an AI opponent powered by Minimax + Alpha-Beta pruning

Play against the computer on a board of any size — the AI searches ahead and chooses its move with adversarial game-tree search.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Algorithm](https://img.shields.io/badge/AI-Minimax%20%2B%20Alpha--Beta-success)](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning)
[![Course](https://img.shields.io/badge/Course-Artificial%20Intelligence-blue)](#)
[![No dependencies](https://img.shields.io/badge/Dependencies-none%20(stdlib)-lightgrey)](#)

</div>

---

## 🎮 About the game

**Domineering** is a two-player abstract strategy game played on a rectangular grid. Players take turns placing dominoes (each covering two adjacent cells):

- **Player 1 — Vertical** places dominoes that occupy a cell and the one **below** it (shown as `X`).
- **Player 2 — Horizontal** places dominoes that occupy a cell and the one to its **right** (shown as `O`).

Dominoes may never overlap. The **first player who cannot make a legal move loses** (normal play convention). Because the two players are restricted to different orientations, the game becomes a battle for space.

```
     A   B   C   D
  +---+---+---+---+
4 | O | O |   |   | 4
  +---+---+---+---+
3 |   | X |   |   | 3
  +---+---+---+---+
2 |   | X | O | O | 2
  +---+---+---+---+
1 |   |   |   |   | 1
  +---+---+---+---+
     A   B   C   D
```

---

## 🤖 How the AI works

The computer opponent chooses its move using **Minimax search with Alpha-Beta pruning**:

- **Game-tree search** — explores possible future states for both players up to a fixed depth (default: **3 plies**).
- **Alpha-Beta pruning** — skips branches that cannot influence the final decision, dramatically reducing the number of states evaluated compared to plain minimax.
- **Heuristic evaluation** — when the search depth limit is reached, a position is scored as:

  ```
  score = (number of moves available to me) − (number of moves available to the opponent)
  ```

  Maximising your own mobility while minimising the opponent's is a strong proxy for winning in Domineering, since the loser is whoever runs out of moves first.
- **Terminal detection** — positions where the side to move has no legal move are scored as decisive wins/losses (±100).

---

## ✨ Features

- 🧠 AI opponent using Minimax + Alpha-Beta pruning
- 📐 **Configurable board size** — choose any `m × n` dimensions at startup
- 🔀 **Choose who moves first** — play first yourself, or let the computer open
- ♟️ Full legal-move validation and automatic turn switching
- 🖥️ Clean ASCII board rendering with row/column coordinates
- 🐍 Pure Python — **no external libraries**, runs anywhere

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **AI / algorithms:** Minimax, Alpha-Beta pruning, heuristic evaluation, adversarial game-tree search
- **Dependencies:** none (Python standard library only)

---

## 🚀 Getting Started

### Prerequisites
- [Python 3](https://www.python.org/downloads/)

### Run the game
```bash
git clone https://github.com/jovanasss/Domineering.git
cd Domineering
python interfejs.py
```

### How to play
1. Enter the board dimensions when prompted (`n`, then `m`).
2. Choose whether you want to move first (`da` = yes, `ne` = no).
3. On your turn, type the **coordinate of a cell** as `<row><column>`, e.g. `1A`, `2C`.
   - The vertical player's domino fills that cell **and the one above** it; the horizontal player's fills that cell **and the one to its right**.
4. The board is reprinted after every move. The game ends when a player has no legal move — the other player wins.

---

## 📁 Project Structure

```
Domineering/
├── interfejs.py      # Game logic, board rendering, and the Minimax + Alpha-Beta AI
└── README.md
```

Key functions inside `interfejs.py`:

| Function | Role |
|----------|------|
| `minimax_alpha_beta` / `max_value` / `min_value` | Adversarial search with alpha-beta pruning |
| `heuristika` | Position evaluation (mobility difference) |
| `VratiMogucePoteze` / `VratiMogucaStanja` | Generate legal moves / resulting states |
| `ValidanPotez`, `odigrajPotez` | Move validation and application |
| `Kraj` | Terminal-state (game over) detection |
| `prikaz` | ASCII board rendering |

---

## 👥 Authors

Team project for the **Artificial Intelligence** course.

- **Jovana Stojković** — [GitHub](https://github.com/jovanasss) · [LinkedIn](https://www.linkedin.com/in/jovana-stojkovi%C4%87-543590359/)
- **Nikola Jovanović**

---

<div align="center">
<sub>Built in Python · Minimax with Alpha-Beta pruning</sub>
</div>
