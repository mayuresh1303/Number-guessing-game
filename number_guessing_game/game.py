"""Game logic for the Number Guessing Game."""

import random
from validators import get_valid_integer

MIN_NUMBER = 1
MAX_NUMBER = 100
MAX_ATTEMPTS = 7


def generate_secret_number(minimum=MIN_NUMBER, maximum=MAX_NUMBER):
    """Return a random integer within the given inclusive range."""
    return random.randint(minimum, maximum)


def get_hint(guess, secret_number):
    """Return a hint based on the player's guess."""
    if guess < secret_number:
        return "Too low! Try a higher number."
    if guess > secret_number:
        return "Too high! Try a lower number."
    return "Correct!"


def play_round(input_func=input, print_func=print):
    """Play one round. Returns True if the player wins, otherwise False."""
    secret_number = generate_secret_number()
    print_func(f"\nI am thinking of a number between {MIN_NUMBER} and {MAX_NUMBER}.")
    print_func(f"You have {MAX_ATTEMPTS} attempts to guess it.")

    for attempt in range(1, MAX_ATTEMPTS + 1):
        guess = get_valid_integer(
            f"Attempt {attempt}/{MAX_ATTEMPTS} - Enter your guess: ",
            MIN_NUMBER,
            MAX_NUMBER,
            input_func=input_func,
            print_func=print_func,
        )

        hint = get_hint(guess, secret_number)
        if guess == secret_number:
            print_func(f"Congratulations! You guessed the number in {attempt} attempt(s).")
            return True

        print_func(hint)

    print_func(f"Game over! The correct number was {secret_number}.")
    return False


def play_game(input_func=input, print_func=print):
    """Run rounds until the player chooses to stop."""
    wins = 0
    rounds = 0

    while True:
        rounds += 1
        if play_round(input_func=input_func, print_func=print_func):
            wins += 1

        print_func(f"\nScore: {wins} win(s) out of {rounds} round(s).")
        while True:
            answer = input_func("Would you like to play again? (y/n): ").strip().lower()
            if answer in ("y", "yes"):
                break
            if answer in ("n", "no"):
                print_func("Thanks for playing. Goodbye!")
                return
            print_func("Please enter y or n.")
