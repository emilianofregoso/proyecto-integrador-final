
from utilerias import (
    seleccionar_categoria,
    seleccionar_dificultad,
    seleccionar_palabra,
    mostrar_palabra,
    pedir_letra,
    calcular_puntos
)


def jugar():
    puntuacion = 0
    partidas_ganadas = 0

    print("=" * 40)
    print("       ¡BIENVENIDO AL AHORCADO!")
    print("=" * 40)

    while True:
        categoria = seleccionar_categoria()
        dificultad = seleccionar_dificultad()

        palabra = seleccionar_palabra(categoria)
        letras_usadas = []
        intentos = dificultad["intentos"]

        print("\n¡Comienza el juego!")
        print("Categoria:", categoria)
        print("Dificultad:", dificultad["nombre"])

        while intentos > 0:
            palabra_oculta = mostrar_palabra(
                palabra, letras_usadas
            )

            print("\nPalabra:", palabra_oculta)
            print("Letras utilizadas:", letras_usadas)
            print("Intentos restantes:", intentos)
            print("Puntuacion:", puntuacion)

            if all(letra in letras_usadas for letra in palabra):
                print("\n¡FELICIDADES! Adivinaste la palabra.")

                puntos = calcular_puntos(
                    dificultad, intentos
                )

                puntuacion += puntos
                partidas_ganadas += 1

                print("Puntos obtenidos:", puntos)
                break

            letra = pedir_letra(letras_usadas)
            letras_usadas.append(letra)

            if letra in palabra:
                print("¡Correcto! La letra pertenece a la palabra.")
            else:
                print("Incorrecto. Pierdes un intento.")
                intentos -= 1

        if intentos == 0:
            print("\n¡Se terminaron tus intentos!")
            print("La palabra correcta era:", palabra)

        print("\n========== RESULTADOS ==========")
        print("Partidas ganadas:", partidas_ganadas)
        print("Puntuacion total:", puntuacion)

        continuar = input(
            "\n¿Deseas jugar otra partida? (s/n): "
        ).strip().lower()

        if continuar != "s":
            break

    print("\n========== FIN DEL JUEGO ==========")
    print("Partidas ganadas:", partidas_ganadas)
    print("Puntuacion final:", puntuacion)
    print("¡Gracias por jugar!")


if __name__ == "__main__":
    jugar()
