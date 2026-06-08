# Predador vs Presa

## Overview
"Predador vs Presa" is a 2D grid-based game developed using Python and the Pygame library. In this game, players control a prey trying to evade a predator, which is controlled by AI. The game features a scoring system, various game mechanics, and a grid-based map that adds strategic elements to gameplay.

## Features
- **Grid-Based Map**: The game is set on a grid where players and AI agents navigate.
- **AI-Controlled Predator**: The predator uses pathfinding algorithms to chase the prey.
- **Evasive Prey**: The prey has behaviors to maximize distance from the predator.
- **Scoring System**: Players earn points based on survival time and other achievements.
- **Game Mechanics**: Includes obstacles and various strategies for both predator and prey.

## Installation
To run the game, ensure you have Python and Pygame installed. You can install the required dependencies using pip:

```
pip install -r requirements.txt
```

## Running the Game
To start the game, run the following command in your terminal:

```
python src/main.py
```

## Directory Structure
- `src/`: Contains the main game logic and components.
- `assets/`: Contains sprites and sound files used in the game.
- `tests/`: Contains unit tests for various components of the game.
- `requirements.txt`: Lists the dependencies required for the project.
- `pyproject.toml`: Contains project metadata and configuration.

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any bugs or feature requests.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.