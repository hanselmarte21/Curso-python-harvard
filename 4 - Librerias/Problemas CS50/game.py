import random

while True:
    try:
        nivel = int(input("Level: "))
        numero = random.randint(1, nivel)
        while True:
            guess = int(input("Guess: "))
            if guess < 1:
                continue
            elif guess > numero:
                print("Too large!")

            elif guess < numero:
                print("Too small!")

            else:
                print("Just right!")
                break

    except ValueError:
        continue

    break
