
import random

CATEGORIAS = {
    "Animales": ["PERRO", "GATO", "ELEFANTE", "TIGRE", "DELFIN"],
    "Tecnologia": ["COMPUTADORA", "TECLADO", "INTERNET", "PYTHON", "ROBOT"],
    "Deportes": ["FUTBOL", "TENIS", "NATACION", "VOLEIBOL", "BASQUETBOL"]
}

DIFICULTADES = {
    "1": {"nombre": "Facil", "intentos": 8, "puntos": 10},
    "2": {"nombre": "Normal", "intentos": 6, "puntos": 20},
    "3": {"nombre": "Dificil", "intentos": 4, "puntos": 30}
}


def seleccionar_categoria():
    print("\n--- CATEGORIAS ---")

    categorias = list(CATEGORIAS.keys())

    for i, categoria in enumerate(categorias, start=1):
        print(f"{i}. {categoria}")

    while True:
        opcion = input("Selecciona una categoria: ")

        if opcion.isdigit():
            numero = int(opcion)

            if 1 <= numero <= len(categorias):
                return categorias[numero - 1]

        print("Opcion no valida. Intenta nuevamente.")


def seleccionar_dificultad():
    print("\n--- DIFICULTAD ---")
    print("1. Facil (8 intentos)")
    print("2. Normal (6 intentos)")
    print("3. Dificil (4 intentos)")

    while True:
        opcion = input("Selecciona la dificultad: ")

        if opcion in DIFICULTADES:
            return DIFICULTADES[opcion]

        print("Opcion no valida. Intenta nuevamente.")


def seleccionar_palabra(categoria):
    return random.choice(CATEGORIAS[categoria])


def mostrar_palabra(palabra, letras_usadas):
    resultado = ""

    for letra in palabra:
        if letra in letras_usadas:
            resultado += letra + " "
        else:
            resultado += "_ "

    return resultado.strip()


def pedir_letra(letras_usadas):
    while True:
        letra = input("\nIngresa una letra: ").strip().upper()

        if len(letra) != 1 or not letra.isalpha():
            print("Debes ingresar solamente una letra.")
        elif letra in letras_usadas:
            print("Ya utilizaste esa letra.")
        else:
            return letra


def calcular_puntos(dificultad, intentos_restantes):
    return dificultad["puntos"] + (intentos_restantes * 5)
