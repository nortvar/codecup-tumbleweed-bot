# CodeCup 2027 — Tumbleweed Bot & CLI 🤖
### Interactive terminal version of Tumbleweed featuring a heuristic AI bot based on my [CodeCup 2027](https://www.codecup.nl/intro.php) competition algorithm.
## Structure 📁
- **tumbleweed_cli.py** - full console version of the game with ASCII hexagonal board rendering, move validation, setup phase, and automatic final score counting.
## How the bot scores moves 🧠
On every turn, the bot checks all legal moves and calculates a score for each one based on several rules:

- **Captures 🚩:** Big bonus for capturing an opponent's tower (bigger towers give more points) or taking the neutral `N2` tower in the center.
- **New territory 🗺️:** Counts how many previously tied empty cells along the 6 sightlines switch to our control after this move.
- **Line-of-sight advantage 👀:** Gives extra points when more of our own towers see the target cell compared to the opponent's towers.
- **Safety check 🛡️:** Subtracts points if the opponent has equal or greater visibility on that cell and can immediately recapture it on the next turn.

## Tournament Progress 🏆

| Event | Date | Score | Notes |
| :--- | :--- | :--- | :--- |
| **Test Competition 1** | Dec 26, 2026 | **2,688 pts** | 0 illegal moves, 0 timeouts across 18 games |
