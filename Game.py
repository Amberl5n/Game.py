import random

while True:
    number = random.randint(1, 100)
    guesses = 0

    while True:
        guess = int(input("Guess a number between 1 and 100: "))
        guesses += 1

        if guess > number:
            print("Too high, try again.")
        elif guess < number:
            print("Too low, try again.")
        else:
            print(f"Congratulations! You guessed it in {guesses} guesses.")
            break