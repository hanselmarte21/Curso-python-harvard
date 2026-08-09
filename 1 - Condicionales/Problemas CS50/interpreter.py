expresion = input("Escriba la operacion: ")

x, y, z= expresion.split(" ")

x= float(x)
z= float(z)

if y == "+":
    resultado = x+z

elif y == "-":
    resultado = x-z

elif y == "*":
    resultado = x*z

elif y == "/":
    resultado = x/z

print(f"{resultado:.1f}")

