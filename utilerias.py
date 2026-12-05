
import random


def generar_numero(limite):

    numero = random.randint(1, limite)

    return numero


def evaluar_intento(numero, secreto):

    if numero == secreto:

        return "correcto"

    elif numero < secreto:

        return "mayor"

    else:

        return "menor"


def calcular_puntos(dificultad, intentos):

    if dificultad == "Facil":

        puntos = 100

    elif dificultad == "Medio":

        puntos = 200

    else:

        puntos = 300

    resultado = puntos - (intentos - 1) * 10

    return max(10, resultado)


def mostrar_estadisticas(historial):

    if len(historial) == 0:

        print("\nNo hay partidas registradas.")

        return

    ganadas = 0
    puntos = 0

    print("\n===== ESTADISTICAS =====")

    for partida in historial:

        if partida[3]:
            ganadas += 1

        puntos += partida[4]

    print(f"Partidas jugadas: {len(historial)}")
    print(f"Partidas ganadas: {ganadas}")
    print(f"Partidas perdidas: {len(historial) - ganadas}")
    print(f"Puntos obtenidos: {puntos}")

    print("\n===== HISTORIAL =====")

    for partida in historial:

        print(f"Jugador: {partida[0]}")
        print(f"Dificultad: {partida[1]}")
        print(f"Intentos: {partida[2]}")
        print(f"Puntos: {partida[4]}")
        print("----------------------")
