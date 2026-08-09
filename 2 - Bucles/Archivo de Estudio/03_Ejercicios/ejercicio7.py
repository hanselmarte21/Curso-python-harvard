max_number = 0
cantidad_de_entradas = 0

while cantidad_de_entradas < 5:
    Numero = int(input("Ingresa 1 numero: "))
   
    cantidad_de_entradas += 1
    if Numero > max_number:
        max_number = Numero
    
    if cantidad_de_entradas == 5:
        print("El numero maximo fue: ", max_number)