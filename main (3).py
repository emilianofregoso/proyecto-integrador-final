
from utilerias import generar_numero, evaluar_intento, calcular_puntos, mostrar_estadisticas


def jugar(historial):

    print("\n--- ADIVINA EL NUMERO ---")

    nombre = input("Ingresa tu nombre: ").strip()

    if nombre == "":
        nombre = "Jugador"

    print("\nSelecciona la dificultad:")
    print("1. Facil")
    print("2. Medio")
    print("3. Dificil")

    while True:

        dificultad = input("Opcion: ")

        if dificultad == "1":
            nivel = "Facil"
            limite = 10
            intentos_maximos = 5
            break

        elif dificultad == "2":
            nivel = "Medio"
            limite = 50
            intentos_maximos = 7
            break

        elif dificultad == "3":
            nivel = "Dificil"
            limite = 100
            intentos_maximos = 8
            break

        else:
            print("Opcion incorrecta. Intenta nuevamente.")

    numero_secreto = generar_numero(limite)

    intentos = 0
    ganado = False

    print(f"\nAdivina un numero del 1 al {limite}.")
    print(f"Tienes {intentos_maximos} intentos.")

    while intentos < intentos_maximos:

        try:

            numero = int(input("\nIngresa un numero: "))

            if numero < 1 or numero > limite:
                print("Numero fuera del rango.")
                continue

            intentos += 1

            resultado = evaluar_intento(numero, numero_secreto)

            if resultado == "correcto":

                print("\n¡Correcto! Adivinaste el numero.")
                ganado = True
                break

            elif resultado == "mayor":

                print("El numero secreto es mayor.")

            else:

                print("El numero secreto es menor.")

            print(f"Intentos restantes: {intentos_maximos - intentos}")

        except ValueError:

            print("Error: debes ingresar un numero entero.")

    if ganado:

        puntos = calcular_puntos(nivel, intentos)

        print(f"\nObtuviste {puntos} puntos.")

    else:

        puntos = 0

        print("\nSe terminaron tus intentos.")
        print(f"El numero secreto era: {numero_secreto}.")

    partida = [nombre, nivel, intentos, ganado, puntos]

    historial.append(partida)


def main():

    historial = []

    while True:

        print("\n===== MENU PRINCIPAL =====")
        print("1. Jugar")
        print("2. Estadisticas")
        print("3. Instrucciones")
        print("4. Salir")

        opcion = input("Selecciona una opcion: ")

        if opcion == "1":

            jugar(historial)

        elif opcion == "2":

            mostrar_estadisticas(historial)

        elif opcion == "3":

            print("\n--- INSTRUCCIONES ---")
            print("Adivina el numero secreto.")
            print("Selecciona una dificultad.")
            print("Utiliza las pistas para encontrarlo.")
            print("Gana puntos si consigues adivinarlo.")

        elif opcion == "4":

            print("\nGracias por jugar.")
            break

        else:

            print("Opcion incorrecta.")


if __name__ == "__main__":
    main()
