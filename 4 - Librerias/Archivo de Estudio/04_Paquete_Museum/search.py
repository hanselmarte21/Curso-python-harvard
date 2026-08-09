"""
Script principal que utiliza el paquete museum.
Ejecutar desde la carpeta 04_Paquete_Museum:
    python search.py
"""

from museum.artwork import get_artwork
from museum.artists import get_artists


def main():
    artist = input("Artist: ")
    # Nota: aquí se usa get_artists (aunque el nombre de la variable sea artworks)
    resultados = get_artists(query=artist, limit=3)
    for item in resultados:
        print(f"* {item}")


main()
