import os

def cargar_mapa(nombre_archivo):
    mapa = []
    with open(nombre_archivo, 'r') as archivo:
        for linea in archivo:
          caracteres = linea.strip().split(' ')
          mapa.append([int(caracter) for caracter in caracteres])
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
    for y in range(len(mapa)):
        for x in range(len(mapa[y])):
            if mapa[y][x] == 3:
                return (x, y)
    return None

def aplicar_gravedad(mapa): 
  x, y = obtener_posicion(mapa)
  
  while y < len(mapa) - 1 and mapa[y + 1][x] == 0:
    mapa[y][x] = 0
    y += 1
    mapa[y][x] = 3

def aplicar_movimiento(mapa, movimiento):
    x, y = obtener_posicion(mapa)
    for dx, dy in movimientos[movimiento]:
        nuevo_x = x + dx
        nuevo_y = y + dy
        if 0 <= nuevo_x < len(mapa[0]) and 0 <= nuevo_y < len(mapa):
            if mapa[nuevo_y][nuevo_x] == 0:
                mapa[y][x] = 0
                mapa[nuevo_y][nuevo_x] = 3
                x, y = nuevo_x, nuevo_y
                return True
    return False

mapa = cargar_mapa('mapa.txt')
posicion_inicial = obtener_posicion(mapa)

