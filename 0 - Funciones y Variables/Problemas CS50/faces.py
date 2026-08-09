def main():
    texto = input("Como te sientes: ")
    print(convert(texto))


def convert(frase):
    return frase.replace(":)", "🙂").replace(":(", "🙁")


main()
