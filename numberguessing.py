import random

# Generate a random number between 1 and 100
secret_number = random.randint(1, 100)

print("Welcome to Number Guessing Game!")
print("I have selected a number between 1 and 100.")

# Give the user a chance to guess
guess = 0

while guess != secret_number:
    guess = int(input("Enter your guess: "))

    if guess < secret_number:
        print("Too low! Try again.")

    elif guess > secret_number:
        print("Too high! Try again.")

    else:
        print("Congratulations! You guessed the correct number!")