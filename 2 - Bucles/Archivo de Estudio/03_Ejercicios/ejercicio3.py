pin = 1234
intentos = 3

while intentos > 0:
    pin_introducido =  int(input("Advina la contrasenia de 4 digitos: "))
    if pin_introducido == pin:
        print("Correcto")
        break
    else:
        intentos -= 1
        
        print("Te que dan " , str(intentos), "Intentos")

if intentos == 0:
    print("Ya no te que dan mas intentos")