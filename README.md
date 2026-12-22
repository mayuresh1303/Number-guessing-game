# Number Guessing Game 🎯

A fun and interactive Number Guessing Game developed using Python. The application generates a random number between 1 and 100, and the player must guess the correct number within a limited number of attempts.

## Project Overview

The Number Guessing Game is a beginner-friendly Python project designed to demonstrate core Python programming concepts such as loops, conditional statements, functions, random number generation, input validation, and exception handling.

The application provides hints to help players identify the correct number and allows them to play multiple rounds.

**Project Name:** Number Guessing Game  
**Project Type:** Python Console Application  
**Domain:** Gaming  
**Role:** Python Developer

## Features

- Generates a random number between 1 and 100.
- Allows a maximum of 7 attempts per round.
- Provides hints when the guessed number is too high or too low.
- Validates user input.
- Handles invalid inputs.
- Displays the result when the player wins or loses.
- Supports replaying the game.
- Tracks the player's score.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Random Module | Generate random numbers |
| Functions | Organize application logic |
| Exception Handling | Handle invalid inputs |
| Unittest | Automated testing |
| PyCharm | Development environment |
| Git & GitHub | Version control |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/mayuresh1303/Number-guessing-game.git
```

### 2. Navigate to the project folder

```bash
cd Number-guessing-game
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## How to Run the Application

Execute the following command:

```bash
python main.py
```

Follow the instructions displayed in the terminal and enter your guesses.


## Project Folder Structure

```text
Number-guessing-game/
│
├── main.py
├── game.py
├── validators.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── game_start.png
│   ├── guessing_number.png
│   ├── winning_result.png
│   ├── game_over.png
│   └── replay.png
│
└── tests/
    ├── __init__.py
    └── test_game.py
```

## Test Cases and Results

The project includes automated unit tests using Python's `unittest` framework.

| Test Case ID | Test Scenario | Expected Result |
|---|---|---|
| TC01 | Guess the correct number | Display winning message |
| TC02 | Guess a number that is too high | Display lower-number hint |
| TC03 | Guess a number that is too low | Display higher-number hint |
| TC04 | Enter invalid input | Display validation message |
| TC05 | Exceed the maximum attempts | Display game-over message |

### Execute Unit Tests

Run the following command:

```bash
python -m unittest discover -s tests -v
```

**Test Result:** 5 automated unit tests passed successfully in the development environment.

## Learning Outcomes

Through this project, I practised:

- Python functions and modules.
- Loops and conditional statements.
- Random number generation.
- Exception handling.
- Input validation.
- Writing automated unit tests.
- Managing projects using Git and GitHub.

## Author Information

**Mayuresh Shinde**  


GitHub: [mayuresh1303](https://github.com/mayuresh1303)

Project Repository: [Number Guessing Game](https://github.com/mayuresh1303/Number-guessing-game)

## Conclusion

This project helped me strengthen my Python programming fundamentals and understand how to develop, test, and maintain a small application using structured code and version control.
