import random

secret_number = random.randint(1, 10)
guess_count = 0

print("Guess a number between 1 and 10")

while True:
    try:
        guess = int(input("Enter your guess: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    guess_count += 1

    if guess < secret_number:
        print("Too low.")
    elif guess > secret_number:
        print("Too high.")
    else:
        print(f"Congratulations! You wasted {guess_count} guess{'es' if guess_count != 1 else ''} playing this game.")
        break
