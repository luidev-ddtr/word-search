def mostrar_datos(resultados, encontradas, filas, columnas):
    """
    Muestra una matriz con las letras encontradas y una lista de palabras identificadas.

    Args:
        resultados (set): Conjunto de tuplas donde cada tupla contiene:
                          - Una letra (str).
                          - Una tupla con sus coordenadas (fila, columna).
        encontradas (list): Lista de palabras encontradas en la matriz.
        filas (int): Número total de filas de la matriz.
        columnas (int): Número total de columnas de la matriz.

    Returns:
        None: La función imprime la matriz y la lista de palabras encontradas.

    Ejemplo:
        >>> resultados = {('C', (2, 0)), ('A', (2, 1)), ('S', (2, 2)), ('A', (2, 3))}
        >>> encontradas = ["CASA"]
        >>> mostrar_datos(resultados, encontradas, 4, 4)
        0 0 0 0
        0 0 0 0
        C A S A
        0 0 0 0
        Lista de palabras encontradas
        1.-:CASA
    """

    resultados_dict = {(fila, columna): letra for (letra, (fila, columna)) in resultados}
    
    for fila in range(filas):
        for columna in range(columnas):
            
            if (fila, columna) in resultados_dict:
                print(f" {resultados_dict[(fila, columna)]} ", end=" ")  
            else:
                print(" * ", end=" ")
                
        print() 
    
    print("Lista de palabras encontradas")
    for i,palabra in enumerate(encontradas):
        print(f"{i+1}.-:{palabra}")
