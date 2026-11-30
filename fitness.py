def calcular_fitness(resultado, ancho_mapa):
    meta_x = ancho_mapa - 1
    
    # 1. Si ganó, el objetivo es minimizar la cantidad de movimientos usados
    if resultado['won']:
        return float(resultado['moves_executed'])
    
    # 2. Si no ganó, calculamos qué tan lejos quedó de la meta
    distancia_restante = meta_x - resultado['max_x']
    
    # 3. Penalización si murió (para preferir supervivientes en la misma columna)
    penalizacion_muerte = 0 if resultado['alive'] else 50
    
    # 4. Penalización leve por pasos (para evitar vueltas innecesarias como 'I' o 'D' repetidos)
    costo_pasos = resultado['moves_executed'] * 0.1
    
    return (distancia_restante * 100) + penalizacion_muerte + costo_pasos
