
import random

# Generate a random number between 1 and 50
secret_number = random.randint(1,50)

print("Welcome to the Guessing Game!")
print("I am thinking of a number between 1 and 50.")
print("Type 0 if you want to give up.")

guess = None
attempts = 0 # attempt counter

while guess != secret_number:
    guess = int(input("Enter your guess: "))

    if guess == 0:
        print(f"You gave up! the number was: {secret_number}")
        print(f"Total attempts: {attempts}")
        break

    attempts += 1 # Increase counter

    if guess < secret_number:
        print("Your guess is too low! Try again!!")
    elif guess > secret_number:
        print("Your guess is too high! Try again!")
    else:
        print("Congratulations! the secret number is ", secret_number)