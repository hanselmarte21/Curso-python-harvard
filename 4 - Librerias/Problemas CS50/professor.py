import random


def main():
    level = get_level()

    score = 0

    for _ in range(10):
        X = generate_integer(level)
        Y = generate_integer(level)

        chances = 0

        while True:
            try:
                resultado = X + Y
                respuesta = int(input(f"{X} + {Y} = "))

                if respuesta != resultado:
                    chances += 1

                if chances != 3 and respuesta != resultado:
                    print("EEE")

                if chances == 3:
                    print(f"{X} + {Y} = {resultado}")
                    break

                if respuesta == resultado:
                    score += 1
                    break

            except ValueError:
                print("EEE")
                chances += 1

                if chances == 3:
                    print(f"{X} + {Y} = {resultado}")
                    break

                continue

    print(f"Score: {score}")


def get_level():
    while True:
        try:
            max_dig = int(input("Introduce un nivel: "))

            if max_dig in (1, 2, 3):
                return max_dig

        except ValueError:
            continue


def generate_integer(level):
    if level == 1:
        return random.randrange(0, 10)

    elif level == 2:
        return random.randrange(10, 100)

    elif level == 3:
        return random.randrange(100, 1000)


if __name__ == "__main__":
    main()
