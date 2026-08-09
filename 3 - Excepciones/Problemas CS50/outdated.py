meses = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]

while True:
    try:
        fecha = input("Ingrese una fecha en formato mes/dia/año: ")
        if "/" in fecha:
            mes, dia, ano = fecha.split("/")
            mes=int(mes)
            dia=int(dia)
            ano=int(ano)
            if mes >= 1 and mes <=12:
                if dia >= 1 and dia <=31:
                    print(f"{ano}-{mes:02}-{dia:02}")
                    break



        elif " " and "," in fecha:
            mes, dia, ano = fecha.split(" ")
            dia=int(dia.replace(",", ""))
            ano=int(ano)
            if mes in meses:
                    if dia >= 1 and dia <=31:
                        print(f"{ano}".replace("," , ""),end="-")
                        print(f"{meses.index(mes)+1:02}",end="-")
                        print(f"{dia:02}".replace("," , ""))
                        break

        else:
              print("Formato Invalido")
    except ValueError:
                        print("Error en la matriz")
                        




