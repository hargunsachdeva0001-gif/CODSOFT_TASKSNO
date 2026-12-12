import random

print("===== ROCK PAPER SCISSORS GAME =====")

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0

while True:

    user = input(
        "\nChoose rock, paper or scissors: "
    ).lower()

    if user not in choices:
        print("Invalid choice! Try again.")
        continue

    computer = random.choice(choices)

    print("Your choice:", user)
    print("Computer choice:", computer)

    if user == computer:
        print("It's a tie!")

    elif (
        (user == "rock" and computer == "scissors")
        or (user == "scissors" and computer == "paper")
        or (user == "paper" and computer == "rock")
    ):
        print("Congratulations! You win!")
        user_score += 1

    else:
        print("Computer wins!")
        computer_score += 1

    print("\nYour score:", user_score)
    print("Computer score:", computer_score)

    again = input(
        "\nDo you want to play again? (yes/no): "
    ).lower()

    if again != "yes":
        print("\n===== FINAL SCORE =====")
        print("Your score:", user_score)
        print("Computer score:", computer_score)
        print("Thanks for playing!")
        break
    
