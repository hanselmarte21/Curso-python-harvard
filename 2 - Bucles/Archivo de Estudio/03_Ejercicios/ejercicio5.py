Suma = 0

print("Introduce Numeros para sumarlos, se detendra cuando llegue a 50")

while Suma < 50:
    Numero = int(input("Introduzca un numero: "))
    Suma += Numero
    print("La suma es: ", Suma)


if Suma >= 50:
    print("Llegaste a 50")