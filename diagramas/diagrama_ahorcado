
```mermaid
flowchart TD
    A([Inicio]) --> B[Inicializar puntuacion y partidas ganadas]
    B --> C[Mostrar categorias]
    C --> D[Seleccionar categoria]
    D --> E[Seleccionar dificultad]
    E --> F[Elegir palabra aleatoria]
    F --> G[Inicializar intentos y letras usadas]
    G --> H[Mostrar palabra oculta e intentos]
    H --> I[Solicitar una letra]
    I --> J{¿Entrada valida?}
    J -- No --> I
    J -- Si --> K{¿Letra repetida?}
    K -- Si --> I
    K -- No --> L[Agregar letra a letras usadas]
    L --> M{¿La letra esta en la palabra?}
    M -- No --> N[Restar un intento]
    M -- Si --> O[Actualizar palabra descubierta]
    N --> P{¿Palabra completa?}
    O --> P
    P -- Si --> Q[Sumar puntos y registrar victoria]
    P -- No --> R{¿Quedan intentos?}
    R -- Si --> H
    R -- No --> S[Mostrar palabra correcta]
    Q --> T[Mostrar resultados]
    S --> T
    T --> U{¿Jugar otra partida?}
    U -- Si --> C
    U -- No --> V[Mostrar puntuacion final]
    V --> W([Fin])
```
