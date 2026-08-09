menu={
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

try:
    costo=0
    total = 0

    for articulo in menu:
        ingresar = input("Item: ").title()

        if ingresar in menu:
            print(ingresar)
            costo = menu[ingresar]
            total += costo

            print(f"El total es: ${total:.2f}")

except ValueError:
     print("No se encontro el articulo")
except EOFError:
        print("\nHas cerrado la entrada")

