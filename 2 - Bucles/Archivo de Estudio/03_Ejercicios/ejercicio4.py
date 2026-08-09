total_gastado = 0
total_gastos_registrados = 0
total_gastos_altos = 0

print("Escribe 0 para totalizar")
print("Los gastos altos son los que son mas altos que: 1000")

while True:
    gastos = int(input("Ingresa el valor del gasto: "))
    total_gastado += gastos
    if gastos != 0:
        total_gastos_registrados += 1

    
    if gastos >= 1000:
        total_gastos_altos += 1

    if gastos < 0:
        print("Monto invalido")

    if gastos == 0:
        print("Total gastado: ", total_gastado)
        print("Total gastos registrados: ", total_gastos_registrados)
        print("Total gastos altos: ", total_gastos_altos)
        break