signo = ".,!-+_?/><|]}:; "

def main():
    placa = input("Placa: ")

    if is_valid(placa):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if len(s) < 2 or len(s) > 6:
        return False
    if not s[0:2].isalpha():
        return False

    number_started = False

    for letter in s:
        if letter in signo:
            return False
        if letter.isdigit():
            if not number_started and letter == "0":
                return False

            number_started = True
        elif number_started:
            return False
    return True


main()
