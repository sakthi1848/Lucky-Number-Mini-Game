"""Lucky Number Mini Game in Python."""

import random


def get_valid_guess():
    """Prompt the user until a valid integer between 1 and 10 is entered."""
    while True:
        raw = input("Enter number (1-10): ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print("Invalid input! Please enter a valid integer.")
            continue
        if 1 <= guess <= 10:
            return guess
        print("Number must be between 1 and 10.")


def main():
    lucky_range = tuple(range(1, 11))
    guess_history = []
    unique_guesses = set()

    player = {
        "name": "",
        "score": 0,
        "attempts": 0,
    }

    print("Welcome to Lucky Number Game")
    player["name"] = input("Enter your name: ").strip() or "Player"
    lucky_number = random.choice(lucky_range)

    while True:
        print("\nOptions:")
        print("1. Guess Lucky Number")
        print("2. Show History")
        print("3. Show Score")
        print("4. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            guess = get_valid_guess()
            player["attempts"] += 1
            guess_history.append(guess)
            unique_guesses.add(guess)

            if guess == lucky_number:
                print("Congratulations! You found the lucky number!")
                player["score"] += 50
                break
            if guess < lucky_number:
                print("Too low!")
            else:
                print("Too high!")

        elif choice == "2":
            print("Guess History:", guess_history)
            print("Unique Guesses:", sorted(unique_guesses))

        elif choice == "3":
            print("\nPlayer:", player["name"])
            print("Attempts:", player["attempts"])
            print("Score:", player["score"])

        elif choice == "4":
            print("Game exited")
            break

        else:
            print("Invalid choice")

    print("\nLucky Number was:", lucky_number)
    print("Final Score:", player["score"])
    print("Attempts:", player["attempts"])
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
