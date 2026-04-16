import random

lucky_range = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

guess_history = []

unique_guesses = set()

player = {
    "name": "",
    "score": 0,
    "attempts": 0
}

print(" Welcome to Lucky Number Game")

player["name"] = input("Enter your name: ")

lucky_number = random.choice(lucky_range)

while True:

    print("\nOptions:")
    print("1. Guess Lucky Number ")
    print("2. Show History ")
    print("3. Show Score ")
    print("4. Exit ")

    choice = input("Enter choice: ")

    if choice == "1":

        guess = int(input("Enter number (1–10): "))

        player["attempts"] += 1
        guess_history.append(guess)
        unique_guesses.add(guess)

        if guess == lucky_number:
            print( "Congratulations! You found the lucky number!")
            player["score"] += 50
            break

        elif guess < lucky_number:
            print(" Too low!")

        else:
            print(" Too high!")

   
    elif choice == "2":
        print("Guess History:", guess_history)
        print("Unique Guesses:", unique_guesses)

  
    elif choice == "3":
        print("\n Player:", player["name"])
        print("Attempts:", player["attempts"])
        print("Score:", player["score"])

    elif choice == "4":
        print("Game exited")
        break

    else:
        print("Invalid choice ")

print("\n Lucky Number was:", lucky_number)
print("Final Score:", player["score"])
print("Attempts:", player["attempts"])
print("Thanks for playing! ")
