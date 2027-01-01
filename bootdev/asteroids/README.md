# Asteroids

A retro-style arcade game where you pilot a ship, dodge asteroids, and shoot them into smaller pieces. Built with Pygame, converted to run in the browser with Pygbag, and deployed on GitHub Pages.

Feel free to check out the [project here](https://barronbytes.github.io/asteroids/)!

<!-- HTML image tag to control size -->
<img src="images/asteroids_game.PNG" alt="Asteroids Game Screenshot" width="80%">

## Tech Stack

- **Frontend:** Pygame, Pygbag (WebAssembly build)
- **Backend:** Python

## Project Structure

```text
asteroids/
├── build/                  # Pygbag web build output
├── images/                 # README screenshot
├── src/
│   ├── asteroid.py         # Asteroid movement and splitting
│   ├── asteroid_field.py   # Spawns asteroids at screen edges
│   ├── circle_shape.py     # Abstract base class with collision detection
│   ├── constants.py        # Screen, asteroid, player, and shot settings
│   ├── main.py             # Entry point and game loop
│   ├── player.py           # Player ship controls and shooting
│   └── player_shot.py      # Shots fired by the player
├── .gitignore
├── README.md
└── requirements.txt        # Python dependencies

# Before running this project locally, ensure you have the following installed:
- Python 3.10–3.13
- Pygame 2.6.1+
- uv 0.14.0+
- pygbag 0.9.2+
```

## Quick Start

Set up a virtual environment and install dependencies from the repo root:

```bash
python3 -m venv venv
source venv/bin/activate    # macOS/Linux
venv\Scripts\activate       # Windows (use instead of the line above)
pip install -r requirements.txt
```

## Usage

Run the game from the repo root:

```bash
python3 src/main.py
```

Build and serve the web version from the repo root:

```bash
pip install "pygbag>=0.9.2"
pygbag src
```

Then open `http://localhost:8000` in your browser. New build files are saved to `src/build/`.

Game controls:
- **Move forward:** `W` or `↑`
- **Move backward:** `S` or `↓`
- **Rotate left:** `A` or `←`
- **Rotate right:** `D` or `→`
- **Shoot:** `Spacebar`
- **Quit:** `Esc`, or close the window (desktop version only)

## Roadmap

May improve upon MVP in the following ways:
- Multiple lives per game
- Touchscreen input for mobile and tablet users

## Credits

Guided by [Boot.dev](https://www.boot.dev).
