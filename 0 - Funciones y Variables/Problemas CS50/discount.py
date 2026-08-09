def main():
    precio_original = price_to_float(input("Precio original del producto: "))

    descuento_aplicado= discount_to_float(input("Descuento aplicado: "))

    ahorros = calculate_savings(precio_original, descuento_aplicado)

    precio_final= precio_original - ahorros

    print (f"ahorras: ${ahorros:.2f}")
    print (f"Precio final: ${precio_final:.2f}")

def price_to_float(price):
    precio = price.replace("$", "")
    precio= float(precio)
    return precio


def discount_to_float(discount):
    descuento= discount.replace("%","")
    descuento= float(descuento)
    return descuento/100


def calculate_savings(price, discount):
    ahorro= price * discount
    ahorro= float(ahorro)
    return ahorro

main()


