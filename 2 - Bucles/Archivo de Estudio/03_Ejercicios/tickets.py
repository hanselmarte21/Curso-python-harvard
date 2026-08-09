boleta = 30

while boleta > 0:
    print("Amount Due: ", boleta)
    moneda= int(input("Introduce la moneda: "))

    if moneda == 10 or moneda == 5:
        boleta = boleta - moneda

print("Su cambio es de:", abs(boleta))