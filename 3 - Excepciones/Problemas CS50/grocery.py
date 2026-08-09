
diccionario = {}

while True:
    try:

        articulo = input().upper()

        if articulo in diccionario:
            diccionario[articulo] += 1
        else:
            diccionario[articulo] = 1

    except EOFError:

        break


for articulo in sorted(diccionario):
    cantidad = diccionario[articulo]

    print(f"{cantidad} {articulo}")

