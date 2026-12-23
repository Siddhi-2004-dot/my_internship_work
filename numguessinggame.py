import random
secret_number = random.randint(1, 100)

attempts = 0

print("Welcome to Number Guessing Game!")
print("I have selected a number between 1 and 100.")

while True:

    try:
        guess = int(input("Enter your guess: "))

        if guess < 1 or guess > 100:
            print("Please enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")

        elif guess > secret_number:
            print("Too high! Try again.")

        else:
            print("Congratulations! You guessed the number!")
            print("Total attempts:", attempts)
            break

    except ValueError:
        print("Invalid input! Please enter a valid number.")