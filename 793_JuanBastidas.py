"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022) - UNAD
Problema 1: Nivel de compromiso de sesiones en una plataforma digital.
"""


def clasificar_compromiso(duracion_segundos: int, numero_clics: int) -> str:
    """
    Calcula el nivel de compromiso de una sesión según duración y número de clics.
    - 'Alto': duración > 180 s y clics > 8
    - 'Bajo': duración < 60 s o clics < 3
    - 'Medio': en cualquier otro caso
    """
    if duracion_segundos > 180 and numero_clics > 8:
        return "Alto"
    elif duracion_segundos < 60 or numero_clics < 3:
        return "Bajo"
    else:
        return "Medio"



def generar_informe_sesiones(sesiones: list[list]) -> None:
    """
    Recorre la matriz de sesiones y muestra el ID del cliente y su clasificación.
    """
    print("=" * 45)
    print("INFORME DE COMPROMISO POR SESIÓN DE CLIENTE")
    print("=" * 45)
    print(f"{'ID Cliente':<15} {'Clasificación':<15}")
    print("-" * 45)

    for sesion in sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15} {clasificacion:<15}")

    print("=" * 45)


def main() -> None:
    # Matriz de sesiones: [ID del Cliente, Duración (segundos), Número de clics]
    matriz_sesiones = [
        ["CLI-001", 240, 12],  # Alto (duración > 180 y clics > 8)
        ["CLI-002", 45, 6],    # Bajo (duración < 60)
        ["CLI-003", 150, 5],   # Medio
        ["CLI-004", 120, 2],   # Bajo (clics < 3)
        ["CLI-005", 300, 9],   # Alto
        ["CLI-006", 180, 8],   # Medio (no supera estrictamente 180 y 8)
    ]

    generar_informe_sesiones(matriz_sesiones)


if __name__ == "__main__":
    main()