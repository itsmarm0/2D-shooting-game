# 2D Shooting Game

An arcade-style 2D game developed in Python and Pygame as a university software engineering project. The player moves horizontally, fires projectiles, avoids descending enemies, and protects allied units to gain extra lives.

![Screenshot of the improved game with built-in fallback graphics](gameplay.png)

## Features

- Smooth acceleration, deceleration and frame-rate-independent movement
- Continuous shooting with a non-blocking cooldown
- Enemy and allied-unit spawning, collision detection, health and score tracking
- Adjustable enemy speed, pause, restart and game-over state
- Built-in original geometric graphics when external artwork is unavailable
- Separated game simulation and rendering; automated gameplay tests

## Gameplay

The player starts with five lives. Destroy an enemy to earn 100 coins. A collision with an enemy costs one life. An allied unit (green ship) grants one life if it reaches the bottom safely. Enemies that pass the bottom respawn, as in the original version. The game ends at zero lives.

| Key | Action |
|---|---|
| Left / Right arrows or A / D | Move horizontally |
| Space (hold) | Shoot |
| + / - | Increase / decrease enemy speed |
| P | Pause / resume |
| R | Restart after game over |
| Escape | Quit |

## Getting started

Use Python 3.10 or later.

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python game.py
```

No image or sound downloads are required. For optional original assets, put the following files in an `assets/` folder (or in the repository root). Missing or unreadable images use the built-in artwork; the game runs silently when shooting audio is unavailable.

- `player.png`, `enemy.png`, `army.png`
- `background.png`, `heart.png`, `coin.png`
- `shoot.wav` (optional)

Only use assets you own or are permitted to distribute.

## Technical structure

| File | Purpose |
|---|---|
| `game.py` | Pygame window, fixed-step game loop, keyboard input, rendering, optional assets |
| `game_logic.py` | Pure Python simulation, movement, spawning, collisions, scoring and life management |
| `test_game_logic.py` | Nine automated tests for gameplay rules |
| `requirements.txt` | Dependency declaration |
| `2D shooting game.py` | Original university implementation, preserved for reference |
| Existing project PDFs | Original proposal, documentation, report and requirements |

## Testing

```bash
python -m unittest -v test_game_logic.py
```

The gameplay tests exercise movement boundaries, movement deceleration, fire rate, spawning, scoring, duplicate hits, collision/game-over rules, ally rewards, projectile cleanup, and difficulty limits. The updated Pygame loop was also launched and rendered in a headless smoke test with no external assets.

## About this version

The improved implementation retains the original game's rules, replaces frame-dependent motion with fixed-step simulation, removes the blocking shot delay, and adds restart and pause controls. Enemy speeds were retuned for smooth motion and bounded difficulty. The first enemy appears immediately to reduce waiting. The new fallback artwork is intentionally minimal; original custom assets can replace it.

Original project by Maryam Mohammadi.
