import random

MIN = 1
MAX = 10


def generate_random(min_val: int = MIN, max_val: int = MAX) -> int:
    """Return a random integer between min_val and max_val (inclusive)."""
    return random.randint(min_val, max_val)


def get_guess(
    prompt: str = f"Guess a number between {MIN} and {MAX}: "
) -> int:
    """Prompt the user until a valid integer within the allowed range is
    entered."""
    while True:
        try:
            guess = int(input(prompt))
        except ValueError:
            print("Please enter an integer.")
            continue
        if not MIN <= guess <= MAX:
            print(f"Number must be between {MIN} and {MAX}.")
            continue
        return guess


def play_guess():
    """Main game loop: generate a number and ask the user to guess it."""
    random_num = generate_random()
    attempts = 0
    while True:
        guess = get_guess()
        attempts += 1
        if guess == random_num:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break
        else:
            print("Wrong, try again:")


def main():
    play_guess()


if __name__ == "__main__":
    main()
