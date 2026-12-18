# 2D Shooting Game

A 2D arcade-style shooter built with Python and Pygame, featuring enemy spawning, projectile mechanics, collision detection, dynamic difficulty, and a life and scoring system.

Originally developed as a university software engineering project, the game was later revisited to improve gameplay responsiveness, code structure, and reliability.

![Gameplay Screenshot](gameplay.png)

## Features

- Smooth player movement with acceleration and deceleration
- Frame-rate-independent gameplay using fixed-step simulation
- Continuous shooting with a non-blocking cooldown system
- Enemy and allied-unit spawning
- Projectile management and collision detection
- Life management and scoring system
- Adjustable enemy speed
- Pause, resume, restart, and game-over states
- Customizable visual and audio assets
- Separation of game logic and rendering
- Automated gameplay testing

## Gameplay

The objective is to survive as long as possible while eliminating enemies and protecting allied units.

The player starts with five lives. Destroying an enemy rewards 100 coins, while colliding with an enemy costs one life. Allied ships grant an additional life when they safely reach the bottom of the screen.

Enemies continue to respawn throughout the game, and the player can adjust their movement speed to increase or decrease the difficulty.

The game ends when the player runs out of lives.

## Controls

| Key | Action |
|---|---|
| Left / Right Arrow or A / D | Move |
| Space (Hold) | Shoot |
| + / - | Adjust enemy speed |
| P | Pause / Resume |
| R | Restart after game over |
| Esc | Quit |

## Technologies Used

- **Python** — Core programming language
- **Pygame** — Game loop, rendering, input handling, and audio
- **unittest** — Automated gameplay testing

## Technical Implementation

The project separates gameplay logic from rendering and input handling, making the code easier to maintain, extend, and test.

### Game Loop

A fixed-step simulation provides consistent gameplay behaviour across different frame rates.

### Movement System

Player movement uses acceleration and deceleration rather than immediate changes in velocity, resulting in smoother and more responsive controls.

### Shooting System

Projectiles are managed through a non-blocking cooldown system, allowing continuous shooting without interrupting movement or other gameplay events.

### Collision Detection

Collision handling manages interactions between projectiles, enemies, and the player, updating scores, lives, and game states accordingly.

### Asset Management

The game supports external image and audio assets while providing built-in fallback graphics. This allows it to run without requiring additional asset downloads.

## Getting Started

### Requirements

- Python 3.10 or later
- Pygame

### Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment:

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the game:

```bash
python game.py
```

## Repository Structure

| File | Description |
|---|---|
| `game.py` | Game loop, rendering, input handling, and asset management |
| `game_logic.py` | Core gameplay mechanics and simulation |
| `test_game_logic.py` | Automated gameplay tests |
| `requirements.txt` | Project dependencies |
| `gameplay.png` | Gameplay screenshot |
| `2D shooting game.py` | Original implementation |
| Project PDFs | Original software engineering documentation |

## Custom Assets

The game runs with built-in graphics by default. Custom assets can be added to an `assets/` directory or the repository root.

Supported files:

- `player.png`
- `enemy.png`
- `army.png`
- `background.png`
- `heart.png`
- `coin.png`
- `shoot.wav`

Missing or unreadable images are replaced with fallback graphics. Audio is optional.

Only use assets that you own or have permission to distribute.

## Testing

The project includes nine automated tests covering core gameplay mechanics, including:

- Player movement and boundaries
- Shooting cooldown
- Enemy and allied-unit spawning
- Collision detection
- Score and life management
- Game-over conditions
- Projectile cleanup
- Difficulty limits

Run the tests using:

```bash
python -m unittest -v test_game_logic.py
```

The game has also undergone headless rendering and startup testing to verify that it can run without external assets.

## Development Highlights

Revisiting this project provided an opportunity to improve both the gameplay experience and the underlying code.

Key improvements include replacing frame-dependent movement with fixed-step simulation, removing blocking shooting delays, separating gameplay logic from rendering, and introducing automated tests.

The project demonstrates practical experience in game programming, debugging, software design, and maintaining an existing codebase.

## Future Improvements

- Animated sprites and visual effects
- Additional enemy types and behaviours
- Wave-based progression
- Power-ups and weapon upgrades
- Main menu and settings interface
- High-score persistence
- Expanded sound effects and background music

## Author

**Maryam Mohammadi**

[GitHub](https://github.com/itsmarm0)
