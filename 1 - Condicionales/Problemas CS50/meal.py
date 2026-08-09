def main():
    hora= input("Ingresa que hora es: ")
    hora_decimal = convert(hora)

    if hora_decimal >= 7 and hora_decimal <=8:
        print("breakfast time")

    elif hora_decimal  >= 12 and hora_decimal <=13:
        print("lunch time")

    elif hora_decimal  >= 18 and hora_decimal <=19:
        print("dinner time")


def convert(time):
    horas, minutos = time.split(":")
    horas = float(horas)
    minutos = float(minutos)
    return horas + minutos / 60

if __name__ == "__main__":
    main()
