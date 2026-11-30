def cargar_mapa(nombre_archivo):
    with open(nombre_archivo, 'r') as archivo:
        lineas = [linea.strip() for linea in archivo if linea.strip()]

    ancho = int(lineas[0])
    alto = int(lineas[1])

    mapa = [
        list(map(int, linea.split()))
        for linea in lineas[2:]
    ]

    if len(mapa) != alto:
        raise ValueError("Cantidad de filas incorrecta")

    if any(len(fila) != ancho for fila in mapa):
        raise ValueError("Cantidad de columnas incorrecta")

    return mapa

movimientos = {
    "D": [(1, 0)],
    "I": [(-1, 0)],
    "S": [
        (0, -1),
        (0, -1),
        (1, 0),
        (0, 1),
        (0, 1)
    ],
    "J": [
        (0, -1),
        (1, 0),
        (1, 0),
        (1, 0),
        (0, 1)
    ]
}

def obtener_posicion(mapa):
    for y, fila in enumerate(mapa):
        for x, celda in enumerate(fila):
            if celda == 3:
                return (x, y)

    return None




def aplicar_gravedad(mapa):
    x, y = obtener_posicion(mapa)

    while True:
        nuevo_y = y + 1

        if nuevo_y >= len(mapa):
            mapa[y][x] = 0
            return False

        celda = mapa[nuevo_y][x]

        if celda == 1:
            return True

        mapa[y][x] = 0
        mapa[nuevo_y][x] = 3

        y = nuevo_y




def aplicar_movimiento(mapa, movimiento):
    x, y = obtener_posicion(mapa)

    for dx, dy in movimientos[movimiento]:

        nuevo_x = x + dx
        nuevo_y = y + dy

        if nuevo_x >= len(mapa[0]):
            return "won"

        if nuevo_x < 0 or nuevo_y < 0:
            break

        if nuevo_y >= len(mapa):
            mapa[y][x] = 0
            return "dead"

        celda = mapa[nuevo_y][nuevo_x]

        if celda == 1:
            break

        if celda == 2 and dy != 1:
            mapa[y][x] = 0
            return "dead"

        mapa[y][x] = 0
        mapa[nuevo_y][nuevo_x] = 3

        x, y = nuevo_x, nuevo_y

    return "alive"




def aplicar_movimientos(mapa, movimientos_lista):

    posicion_inicial = obtener_posicion(mapa)
    max_x = posicion_inicial[0]

    movimientos_ejecutados = 0
    won = False
    alive = True

    for movimiento in movimientos_lista:

        if movimiento not in movimientos:
            raise ValueError(f"Movimiento inválido: {movimiento}")

        resultado = aplicar_movimiento(mapa, movimiento)

        movimientos_ejecutados += 1

        if resultado == "won":
            won = True
            break

        if resultado == "dead":
            alive = False
            break

        if not aplicar_gravedad(mapa):
            alive = False
            break

        x, y = obtener_posicion(mapa)
        max_x = max(max_x, x)

    posicion_final = obtener_posicion(mapa)

    if posicion_final is None:
        final_x, final_y = None, None
    else:
        final_x, final_y = posicion_final

    return {
        "won": won,
        "alive": alive,
        "max_x": max_x,
        "final_x": final_x,
        "final_y": final_y,
        "moves_executed": movimientos_ejecutados
    }

mapa = cargar_mapa("mapa.txt")
resultado = aplicar_movimientos(mapa, ["D", "J", "D", "D", "S", "D", "D", "D", "D", "D", "D", "S", "D", "D", "D"])

print("Mapa final:")
for fila in mapa:
    print(" ".join(str(celda) for celda in fila))

print("Resultado:", resultado)