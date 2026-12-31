import random

secret = random.randint(1, 100)
guess = 0
tries = 0

print("I don pick number between 1 and 100")
print("Try guess am!")

while guess != secret:
    guess = int(input("Enter your guess: "))
    tries = tries + 1

    if guess < secret:
        print("Too low, try again")
    elif guess > secret:
        print("Too high, try again")
    else:
        print("Correct! You catch am!")
        print("Number of tries:", tries)
