# Number Guessing Game (Python)

A beginner-friendly command-line Number Guessing Game built with Python. The computer selects a random number from 1 to 100, and the player gets 7 attempts to guess it.

## Features

- Random number generation
- 7 attempts per round
- Helpful "too high" and "too low" hints
- Input validation (rejects text and numbers outside 1–100)
- Option to play multiple rounds
- Score tracking
- Unit tests using Python's built-in `unittest` framework

## Requirements

- Python 3.9 or newer
- PyCharm Community or Professional Edition

No third-party packages are required.

## Open and run in PyCharm

1. Download and extract the project ZIP file.
2. Open PyCharm.
3. Select **File → Open** and choose the `number_guessing_game` folder.
4. If PyCharm asks for a Python interpreter, select your installed Python interpreter or create a virtual environment.
5. Open `main.py`.
6. Right-click inside the file and select **Run 'main'**.

You can also run it from the PyCharm Terminal:

```bash
python main.py
```

## Run tests

In the PyCharm Terminal, run:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
number_guessing_game/
│
├── main.py
├── game.py
├── validators.py
├── tests/
│   ├── __init__.py
│   └── test_game.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How to play

1. Run `main.py`.
2. Enter a whole number between 1 and 100.
3. Read the hint and try again if your guess is incorrect.
4. Guess the number within 7 attempts to win.
5. Choose `y` to play again or `n` to exit.

## GitHub

Create an empty GitHub repository named `number-guessing-game`, then follow the Git commands in the project setup guide or use the commands below (replace the URL if your repository URL differs):

```bash
git init
git add .
git commit -m "Initial commit - Number Guessing Game"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/number-guessing-game.git
git push -u origin main
```
