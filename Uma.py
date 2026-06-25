import random

# Generate a random number between 1 and 10
number = 10
print("Guess a number between 1 and 10")

# Loop until the user guesses correctly
while True:
    guess = int(input("Enter your guess: "))

    if guess == number:
        print("🎉 Correct! You guessed it!")
        break  # Exit the loop when correct
    elif guess < number:
        print("Too low, try again!")
    else:
        print("Too high, try again!")
