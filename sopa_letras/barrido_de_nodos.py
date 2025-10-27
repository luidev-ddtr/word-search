def recorrer_matriz(arreglos, palabras):# -> tuple[set, list] | tuple[None, None]:
    # Diccionario para almacenar las palabras y sus inversas
    palabras_dict = {}
    
    # Preprocesar las palabras: crear un diccionario con la palabra ordenada como clave\
    """
    Lo que hace esta porcion de ocdigo es, crear un diccionario con todas las palabas, y sus inversas, para que al recorrer la matriz
    pueda buscar la subcadena en el diccionario y agregar las posiciones de las letras encontradas
    """
    for palabra in palabras:
        palabra_str = ''.join(palabra)
        ordenada = ''.join(sorted(palabra_str))  # Ordenar las letras para agrupar anagramas
        inversa = palabra_str[::-1]  # Invertir la palabra
        palabras_dict[ordenada] = (palabra_str, inversa)
    
    # Conjunto para almacenar las posiciones de las palabras encontradas
    """
    Se crear un set, para que no se repitan posiciones que coincidan inescesariamente
    """
    posiciones = set()
    
    # Lista para almacenar las palabras encontradas
    """
    Se crear una lista, para que se guarde todas las palabras encontradas
    """
    encontradas = []
    
    # Extraer solo las letras de la lista de tuplas
    letras = [letra[0] for letra in arreglos]

    # Encontrar la longitud mínima y máxima de las palabras a buscar
    min_longitud = min(len(palabra) for palabra in palabras)
    max_longitud = max(len(palabra) for palabra in palabras)

    # Recorrer la lista de letras con una ventana deslizante
    for i in range(len(letras) - min_longitud + 1):
        for j in range(min_longitud, min(max_longitud, len(letras) - i) + 1):
            subcadena = ''.join(letras[i:i + j])  # Crear la subcadena actual
            
            # Buscar la subcadena en el diccionario
            for clave, (palabra, inversa) in palabras_dict.items():
                if subcadena == palabra or subcadena == inversa:
                    # Agregar las posiciones de las letras encontradas
                    for elemento in arreglos[i:i + j]:
                        posiciones.add(elemento)
                    
                    encontradas.append(palabra)
    
    return (posiciones, encontradas) if posiciones else (None, None)

#Ejemplos para probar el probar si funciona el algoritmo utilizado
if __name__ == '__main__':
    # Casos locales
    #Asi es como recibiria al el arreglo la funcion Reccorrer matriz
    arreglos = [('B', (0, 2)), ('A', (1, 1)), ('C', (2, 0)), ('O', (0, 3)), ('R', (1, 2)),
                ('A', (2, 1)), ('P', (3, 0)), ('E', (1, 3)), ('S', (2, 2)), ('A', (3, 1)), 
                ('R', (0, 1)), ('R', (1, 2)), ('A', (2, 3)), ('A', (0, 0)), ('A', (1, 1)),
                ('S', (2, 2)), ('O', (3, 3)), ('M', (1, 0)), ('A', (2, 1)), ('Z', (3, 2)),
                ('A', (0, 0)), ('R', (0, 1)), ('B', (0, 2)), ('O', (0, 3)), ('M', (1, 0)),
                ('A', (1, 1)), ('R', (1, 2)), ('E', (1, 3)), ('C', (2, 0)), ('A', (2, 1)),
                ('S', (2, 2)), ('A', (2, 3)), ('P', (3, 0)), ('A', (3, 1)), ('Z', (3, 2)),
                ('O', (3, 3)), ('P', (3, 0)), ('C', (2, 0)), ('M', (1, 0)), ('A', (0, 0)),
                ('A', (3, 1)), ('A', (2, 1)), ('A', (1, 1)), ('R', (0, 1)), ('Z', (3, 2)),
                ('S', (2, 2)), ('R', (1, 2)), ('B', (0, 2)), ('O', (3, 3)), ('A', (2, 3)), 
                ('E', (1, 3)), ('O', (0, 3))]   
    
    palabras = [['M', 'A', 'R'],
                ['C', 'A', 'S', 'A'],
                ['P', 'A', 'Z'],
                ['O', 'R', 'O']]
    
    resultados, encontradas = recorrer_matriz(arreglos, palabras)
    
    if resultados is None:
        print("No se encontró ninguna palabra")
    else:
        print("Resultados obtenidos:")
        print(resultados)
        print("\n")
        print("Subcadenas encontradas:")
        print(encontradas)