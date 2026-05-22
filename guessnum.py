import random

secret = random.randint(1, 100)
attempts = 0

print("Guess a number between 1 and 100")

while True:
    try:
        guess = int(input("Your guess: "))

        if guess < 1 or guess > 100:
            print("Enter a number between 1 and 100")
            continue

        attempts += 1

        if guess < secret:
            print("Too low")

        elif guess > secret:
            print("Too high")

        else:
            print(f"Correct! You got it in {attempts} attempts.")
            break

    except ValueError:
        print("Please enter a valid number")
        