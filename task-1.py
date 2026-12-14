
import random

secret_number = random.randint(1, 100)

print("Welcome to Guess the Number Game!")
print("Guess a number between 1 and 100.")
print("You have only 3 attempts!")

for attempt in range(1, 4):

    guess = int(input(f"Attempt {attempt}: Enter your guess: "))

    if guess == secret_number:
        print("Congratulations! You guessed correctly!")
        break

    elif guess < secret_number:
        print("Too low! Try again.")

    else:
        print("Too high! Try again.")

else:
    print("Game Over!")
    print("The correct number was:", secret_number)
