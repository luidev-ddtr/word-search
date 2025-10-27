#este sera el modulo encargado de reciir los datos ademas de manejar todas 
# las excepcipones posibles para que los datos se manejen correctamente
import itertools
import re
from modelo.matriz import Matriz #Se importa la clase matriz
from sopa_letras.formateo import formateo

"""EXPLICACION DE CODIGO
El codigo es un for anidado, dentro de otro for; Su limite superior es: 
d = variable inremental del for principal
matriz de 3x4
d = 0 (primera iteracion del for exterior)

traduciendo:
ira de un rango de 0 a 0 - 4 + 1 = max(0,-3) = 0

minimo= 3, 0+1 = min(3,1) = 1

el rango del for interno en la primera iteracion sera de 0 a 1

j = 4 - 1 -(0-0) = 3 - 0 Finalmente j = 3

se agregaria la casilla matriz[0][3] 

        for i in range(max(0, d - columnas + 1), min(filas, d + 1)):
            j = columnas - 1 - (d - i)
            diagonal.append(matriz[i][j])
            
"""
def iterar_matriz(filas,c,seleccion): #Modificada
    datos_tot = []  # Lista para almacenar la matriz
    
    if seleccion != 1:
        raise ValueError("Seleccion invalida")
    
    for i in range(filas):
        # Leer una fila de datos
        entrada = input().split()
        
        entrada = formateo(entrada)
        
        # Verificar si la cantidad de datos ingresados es correcta
        if len(entrada) != c:
            print(f"Error: La fila {i + 1} debe tener {c} elementos.")
            return None
        fila_actual = []
        
        for k in range(c):
            dato = (entrada[k], (i, k))  # Tupla con el dato y sus coordenadas
            fila_actual.append(dato)
            
        # Agregar la fila actual a la matriz
        datos_tot.append(fila_actual)
        
    return datos_tot

def Rotar_M(a):# -> list:
    
    matriz = []
    
    for i in range(len(a[0])):
        matriz.append(list())
        for j in range(len(a)):
            matriz[i].append(a[len(a)-1-j][i])
            
    return matriz

def filtrar_arreglos(pequeñas, arreglo, diagonal):
    """
    Filtra y agrega un arreglo a la lista de diagonales si cumple con las condiciones.
    
    Parámetros:
        pequeñas (list): Lista de booleanos que indica si hay palabras pequeñas.
        arreglo (list): La diagonal actual que se está evaluando.
        diagonal (list): La lista de diagonales filtradas.
    
    Retorna:
        list: La lista de diagonales actualizada.
    """
    # Nunca agregar diagonales de longitud 1
    if len(arreglo) == 1:
        return diagonal
    
    if not any(pequeñas):  # Si no hay palabras pequeñas
        if len(arreglo) >= 4:  # Solo agregar diagonales de longitud >= 4
            diagonal.append(arreglo)
    elif pequeñas[0]:  # Si hay palabras de longitud 2
        if len(arreglo) >= 2:  # Agregar diagonales de longitud >= 2
            diagonal.append(arreglo)
    elif pequeñas[1]:  # Si hay palabras de longitud 3 pero no de longitud 2
        if len(arreglo) >= 3:  # Solo agregar diagonales de longitud > 3
            diagonal.append(arreglo)
    
    return diagonal
        
#Funciones para obtener los datos de la matriz 
# Función para obtener diagonales (sin cambios)
def obtener_diagonales(matriz, filas, columnas, pequeñas):# -> list:
    diagonales = []

    # Diagonales principales (de izquierda a derecha)
    for d in range(filas + columnas - 1):
        diagonal = []
        for i in range(max(0, d - columnas + 1), min(filas, d + 1)):
            j = d - i
            diagonal.append(matriz[i][j])
        filtrar_arreglos(pequeñas, diagonal, diagonales)

    # Diagonales secundarias (de derecha a izquierda)
    for d in range(filas + columnas - 1):
        diagonal = []
        for i in range(max(0, d - columnas + 1), min(filas, d + 1)):
            j = columnas - 1 - (d - i)
            diagonal.append(matriz[i][j])
        filtrar_arreglos(pequeñas, diagonal, diagonales)

    return diagonales


#Funcion para aplanar la matriz 
def enviar_arreglos(horizontales, verticales, diagonales):
    """
    Aplana la matriz, ya que es mas sencillo buscar las palabras en una lista que en una matriz
    """
    return list(itertools.chain.from_iterable(horizontales+verticales+diagonales))

if __name__ == '__main__':
    #Casos de prueba locles
    
    filas, columnas = map(int, input().split())
    print("Igresa las palabras en mayusculas :   ")
    datos_empaquetados= iterar_matriz(filas, columnas, 1)
    matriz = Matriz(filas,columnas, datos_empaquetados)
    
    #matriz.mostrar_datos()
    
    diagonales = obtener_diagonales(matriz.matriz,filas, columnas, [True,True])
    
    for columna in diagonales:
        print(columna)
"""
R	N	X	Ü	R	D	U	O	L	C	I	R	S	Ú	Ú	P	Ó	T	K	S
3 4
1 2 3 4
9 8 7 6 
5 4 3 2
"""
