import random
secret_number = random.randint(1, 10)
attempts = 0
while True:
    guess = int(input("Enter Number Between 1 and 10: "))
    attempts += 1
    if guess == secret_number:
        print("\nCorrect Guess")
        print("Attempts =", attempts)
        break
    elif guess < secret_number:
        print("Too Low")
    else:
        print("Too High")

