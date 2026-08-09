import random
import pyfiglet
import sys

fuentes = pyfiglet.Figlet().getFonts()

if len(sys.argv) == 1:
    fuentes = pyfiglet.Figlet().getFonts()

    fuente_aleatoria = random.choice(fuentes)

    texto = pyfiglet.figlet_format(input("Introduce el texto: "), font=fuente_aleatoria)
    print(texto)

    print(f"Fuente usada: {fuente_aleatoria}")


elif len(sys.argv) == 3:
    texto = sys.argv[1]
    if texto == "-f" or texto == "--font":
        fuente = sys.argv[2]
    else:
        sys.exit("non-zero exit code")
    if fuente in fuentes:
            texto = pyfiglet.figlet_format(input("Introduce el texto: "), font=fuente)
            print(texto)
    else:
         sys.exit("non-zero exit code")
else:
     sys.exit("non-zero exit code")

