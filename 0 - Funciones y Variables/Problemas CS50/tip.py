def main():
    dollars = dollars_to_float(input("¿Cuánto costó la comida? "))
    percent = percent_to_float(input("¿Qué porcentaje le gustaría dejar de propina? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    d= d.replace("$", "")
    d =float(d)
    return d



def percent_to_float(p):
    p= p.replace("%", "")
    p= float(p)
    return p/100


main()
