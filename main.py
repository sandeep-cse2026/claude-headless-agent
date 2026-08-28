"""Number guessing game using binary search with higher/lower feedback.

The player picks a secret number in a given range, and the computer guesses it
using a binary search strategy. After each guess, the player indicates whether
the guess is higher, lower, or correct.
"""

import sys


def get_int_input(prompt, min_val=None, max_val=None):
    """Prompt the user until they enter a valid integer within bounds."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")
            continue
        if min_val is not None and value < min_val:
            print(f"Value must be >= {min_val}.")
            continue
        if max_val is not None and value > max_val:
            print(f"Value must be <= {max_val}.")
            continue
        return value


def get_feedback():
    """Ask the player whether the guess is higher, lower, or correct."""
    while True:
        answer = input("Is the guess 'higher', 'lower', or 'correct'? ").strip().lower()
        if answer in ("higher", "lower", "correct"):
            return answer
        print("Please respond with 'higher', 'lower', or 'correct'.")


def play_game():
    print("=== Number Guessing Game (Binary Search) ===")
    print("Think of a number and I'll guess it using higher/lower feedback.\n")

    low = get_int_input("Enter the lower bound: ")
    high = get_int_input("Enter the upper bound: ", min_val=low + 1)

    attempts = 0
    while low <= high:
        # Use the midpoint, rounding up so we make progress when low == high.
        guess = (low + high) // 2
        attempts += 1
        print(f"\nAttempt {attempts}: My guess is {guess}.")
        feedback = get_feedback()

        if feedback == "correct":
            print(f"I got it in {attempts} attempt(s)! The number was {guess}.")
            return
        elif feedback == "higher":
            low = guess + 1
        else:  # "lower"
            high = guess - 1

    print("\nNo number left in the range. Your feedback must be inconsistent.")
    sys.exit(1)


if __name__ == "__main__":
    try:
        play_game()
    except (EOFError, KeyboardInterrupt):
        print("\nGame cancelled. Goodbye!")
        sys.exit(0)
