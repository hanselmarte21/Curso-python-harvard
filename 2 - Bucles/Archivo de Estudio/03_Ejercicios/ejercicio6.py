NumberCounter = 0

while NumberCounter < 3:
    Numero = int(input("Ingresa un numero: "))

    if Numero % 2 == 0:
        NumberCounter += 1
        print("Numeros pares: ", NumberCounter )
    
    else:
        print("Numero incorrecto")
    
    if NumberCounter == 3:
        print("Lo lograste")