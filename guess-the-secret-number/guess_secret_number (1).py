# FILE HEADER
# ITSS 3311 - Assignment 3: Guess the Secret Number
# Student Name: Ian Neff
# Date: 09/14/2026
# Description: This program is a game where the user can guess a secret number. First, a secret number is provided, then the user must guess the number. The program will say if the user is too high, too low, or correct. Once guessed correctly, the program displays the number of attempts the user took to guess the number.
secret = 80
attempts = 0
guess = int(input(" Enter your guess: "))

# The loop continues until the secret number is guessed by the user. If they do not guess correctly, it says whether the guess was too high or too low, then will loop and tell them to enter a new guess. Then once the user ends the loop by guessing correctly, it will say you got it and display the number of attempts.
while guess != secret:
    if guess < secret:
          print("Too low, try again.") 
    elif guess > secret:
            print("Too high.")

    guess = int(input(" Enter your new guess: "))
    attempts = attempts + 1

attempts = attempts + 1
print("You got it right! It took you", attempts, "attempts.")