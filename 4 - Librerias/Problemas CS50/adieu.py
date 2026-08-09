import inflect

p = inflect.engine()
n = []

while True:
    try:
        n.append(input("Name: \n"))

    except EOFError:
        break

resultado = p.join(n)
print(f"Adieu, adieu, to {resultado}")



