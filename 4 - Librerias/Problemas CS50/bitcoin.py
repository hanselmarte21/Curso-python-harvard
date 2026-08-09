import requests
import sys

URL = "https://rest.coincap.io/v3/assets/bitcoin?apiKey=1c8778d7f40a5ceb06b5f2284712d7c8c56ffa0af5c84d483f6b3c35ffff7748"

try:
    response = requests.get(URL)
    datos = response.json()
    response.raise_for_status()

    if len(sys.argv) == 2:
        cantidad_bitcoin = sys.argv[1]
        bitcoins_cantidad = float(cantidad_bitcoin)

        costo_bitcoin = datos["data"]["priceUsd"]
        bitcoin_costo = float(costo_bitcoin)
        USD = ( bitcoin_costo * bitcoins_cantidad)
        print(f"${USD:,.4f}")
    else:
        sys.exit("Coloque 1 argumento de entrada")

except requests.RequestException as e:
    print(f"Error en la petición: {e}")

except ValueError:
    sys.exit("Error de conversion")
