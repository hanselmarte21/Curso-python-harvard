while True:
    try:
        combustible = (input("Ingrese la fraccion: "))
        x,z= combustible.split("/")

        x= int(x)
        z= int(z)


        if (x % 1 != 0 or z % 1 != 0):
            raise ValueError("Debes introducir un numero entero")

        resultado = (x/z) * 100

        if (x < 0 or z < 0):
            raise ValueError("Debes introducir un numero mayor que 0")

        if (x > z):
             raise ValueError("Debe introducir una fraccion valida")

        elif  resultado > 100 * 0.01 and resultado < 100 * 0.99:
            print(f"{resultado:.0f}%")

        elif resultado >= 100 * 0.99:
            print("F")

        elif resultado <= 100 * 0.01:
            print("E")


        break

    except ValueError:
            print("Invalido, solo se permiten numeros")

    except ZeroDivisionError:
            print("Invalido, no se permite dividir por 0")

    except TypeError:
         print("Problema de escritura")

    except FloatingPointError:
        print("Invalido, no se permiten decimales")

