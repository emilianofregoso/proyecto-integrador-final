```mermaid
flowchart TD
    A([Inicio]) --> B[Importar módulos y funciones]
    B --> C[Generar número aleatorio del 1 al 100]
    C --> D[Establecer máximo de 7 intentos]
    D --> E[Mostrar instrucciones del juego]
    E --> F[/Solicitar número al usuario/]
    F --> G{¿La entrada es válida?}

    G -- No --> H[Mostrar mensaje de error]
    H --> F

    G -- Sí --> I[Sumar un intento]
    I --> J{¿El número es correcto?}

    J -- Sí --> K[Mostrar mensaje de victoria]
    K --> L([Fin])

    J -- No --> M{¿Se agotaron los intentos?}
    M -- Sí --> N[Mostrar número secreto]
    N --> L

    M -- No --> O{¿El número ingresado es menor?}
    O -- Sí --> P[Indicar que el número secreto es mayor]
    O -- No --> Q[Indicar que el número secreto es menor]

    P --> F
    Q --> F
```
