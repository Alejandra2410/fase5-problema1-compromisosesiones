"""Evaluación del nivel de compromiso de sesiones de clientes.

Cada fila de la matriz contiene:
[ID del cliente, duración de la sesión en segundos, número de clics].
"""


def clasificar_compromiso(duracion, clics):
    """Retorna Alto, Bajo o Medio según las reglas del problema."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    """Recorre la matriz y muestra el ID con su clasificación final."""
    print("INFORME DE COMPROMISO DE SESIONES")
    print("-" * 42)
    print(f"{'ID del cliente':<20} {'Clasificación':<15}")
    print("-" * 42)

    for sesion in sesiones:
        id_cliente, duracion, clics = sesion
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<20} {nivel:<15}")

    print("-" * 42)
    print(f"Total de sesiones evaluadas: {len(sesiones)}")


def main():
    """Define los datos iniciales y ejecuta el informe."""
    sesiones = [
        [1001, 240, 12],
        [1002, 45, 10],
        [1003, 200, 2],
        [1004, 120, 5],
        [1005, 180, 9],
        [1006, 181, 8],
        [1007, 60, 3],
    ]

    mostrar_informe(sesiones)


if __name__ == "__main__":
    main()
    

