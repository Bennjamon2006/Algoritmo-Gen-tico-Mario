import random


def crossover_uniforme(padre1, padre2, prob_crossover=0.8):
    """
    Realiza un crossover uniforme entre dos listas de movimientos.
    Retorna dos hijos (listas de movimientos).
    """
    # Si no se cumple la probabilidad de cruce, los hijos son copias exactas de los padres
    if random.random() > prob_crossover:
        return padre1[:], padre2[:]
    
    # Para cada gen (movimiento), elegimos con probabilidad 0.5 de qué padre viene
    hijo1 = []
    hijo2 = []
    
    for gen1, gen2 in zip(padre1, padre2):
        if random.random() < 0.5:
            hijo1.append(gen1)
            hijo2.append(gen2)
        else:
            hijo1.append(gen2)
            hijo2.append(gen1)
            
    return hijo1, hijo2