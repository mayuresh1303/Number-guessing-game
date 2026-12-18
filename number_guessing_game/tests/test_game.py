import unittest
from unittest.mock import patch

from game import generate_secret_number, get_hint
from validators import get_valid_integer


class TestNumberGuessingGame(unittest.TestCase):

    def test_generated_number_is_within_range(self):
        number = generate_secret_number(1, 100)
        self.assertGreaterEqual(number, 1)
        self.assertLessEqual(number, 100)

    def test_hint_for_low_guess(self):
        self.assertEqual(get_hint(20, 50), "Too low! Try a higher number.")

    def test_hint_for_high_guess(self):
        self.assertEqual(get_hint(80, 50), "Too high! Try a lower number.")

    def test_hint_for_correct_guess(self):
        self.assertEqual(get_hint(50, 50), "Correct!")

    def test_validator_rejects_non_integer_then_accepts_valid_number(self):
        answers = iter(["hello", "150", "25"])
        messages = []
        result = get_valid_integer(
            "Guess: ", 1, 100,
            input_func=lambda _: next(answers),
            print_func=messages.append,
        )
        self.assertEqual(result, 25)
        self.assertEqual(len(messages), 2)


if __name__ == "__main__":
    unittest.main()
