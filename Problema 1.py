# Fase 5 - Problema 1: nivel de compromiso de sesiones

def clasificar_compromiso(duracion, clics):
    # Alto necesita que se cumplan las dos condiciones
    if duracion > 180 and clics > 8:
        return "Alto"
    # Para Bajo basta con una de las dos
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def mostrar_informe(sesiones):
    print("INFORME DE COMPROMISO")
    print("-" * 30)
    print(f"{'ID Cliente':<15}{'Compromiso'}")
    print("-" * 30)
    # Se recorre la matriz fila por fila
    for fila in sesiones:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{nivel}")
    print("-" * 30)


# Matriz: [ID del cliente, duracion en segundos, numero de clics]
matriz_sesiones = [
    ["C001", 250, 12],
    ["C002", 45, 5],
    ["C003", 120, 6],
    ["C004", 300, 2],
    ["C005", 180, 10],
    ["C006", 200, 9],
]

mostrar_informe(matriz_sesiones)
