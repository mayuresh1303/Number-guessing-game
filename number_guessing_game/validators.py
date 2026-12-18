"""Input validation helpers."""


def get_valid_integer(prompt, minimum, maximum, input_func=input, print_func=print):
    """Ask until the user enters an integer within the inclusive range."""
    while True:
        raw_value = input_func(prompt).strip()
        try:
            value = int(raw_value)
        except ValueError:
            print_func("Invalid input. Please enter a whole number.")
            continue

        if not minimum <= value <= maximum:
            print_func(f"Please enter a number between {minimum} and {maximum}.")
            continue

        return value
