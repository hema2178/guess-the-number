
import random

print("================================")
print("     NUMBER GUESSING GAME")
print("================================")

play_again = "yes"

while play_again == "yes":

    print("\nChoose Difficulty Level:")
    print("1. Easy   (1 to 50) - 10 chances")
    print("2. Medium (1 to 100) - 5 chances")
    print("3. Hard   (1 to 500) - 3 chances")

    choice = input("\nEnter your choice (1/2/3): ")

    if choice == "1":
        max_number = 50
        chances = 10
        level = "Easy"

    elif choice == "2":
        max_number = 100
        chances = 5
        level = "Medium"

    elif choice == "3":
        max_number = 500
        chances = 3
        level = "Hard"

    else:
        print("Invalid choice! Please try again.")
        continue

    secret_number = random.randint(1, max_number)

    print(f"\nYou selected {level} level!")
    print(f"Guess a number between 1 and {max_number}")

    won = False

    for attempt in range(1, chances + 1):

        guess = input(f"\nAttempt {attempt}/{chances}: ")

        if not guess.isdigit():
            print("Please enter a valid number!")
            continue

        guess = int(guess)

        if guess < 1 or guess > max_number:
            print(f"Enter a number between 1 and {max_number}!")
            continue

        if guess == secret_number:
            print("\n🎉 Congratulations! You Won!")
            print(f"You guessed it in {attempt} attempts.")
            won = True
            break

        else:
            difference = abs(secret_number - guess)

            if difference <= 10:
                print("🔥 Very close! Hot!")
            elif difference <= 25:
                print("😊 Getting warmer!")
            else:
                print("🥶 Too far! Cold!")

            if guess < secret_number:
                print("Hint: Try a HIGHER number.")
            else:
                print("Hint: Try a LOWER number.")

    if not won:
        print("\n😢 Game Over!")
        print(f"The correct number was {secret_number}.")

    play_again = input("\nDo you want to play again? (yes/no): ").lower()

print("\nThanks for playing! See you again! 👋")
