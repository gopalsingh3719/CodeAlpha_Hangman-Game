# Python Hangman Game

A simple, interactive, text-based Hangman game implemented in Python. 

## Features
- **Random Word Selection**: Selects a random word from a predefined list of 5 words.
- **Limited Guesses**: Up to 6 incorrect guesses allowed per game.
- **Input Validation**: Ensures only single alphabetic characters are accepted and prevents duplicate guesses.
- **Play Again Option**: Prompts the player to restart the game or exit when the round ends.
- **Comprehensive Testing**: Includes automated unit tests verifying the game engine's win/loss conditions and validation logic.

## Project Structure
- `hangman.py` - Main interactive game script.
- `test_hangman.py` - Automated unit tests for game logic.
- `requirements.txt` - Python project requirements file.

## Getting Started

### Prerequisites
- Python 3.x

### Run the Game
Execute the main script:
```bash
python hangman.py
```

### Run Tests
Execute the unit tests:
```bash
python test_hangman.py
```
