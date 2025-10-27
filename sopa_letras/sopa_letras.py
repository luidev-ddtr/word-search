import re
from sopa_letras.obtener_datos import iterar_matriz, obtener_diagonales, enviar_arreglos,Rotar_M
from modelo.matriz import Matriz
from sopa_letras.barrido_de_nodos import recorrer_matriz
from sopa_letras.mostrar_datos import mostrar_datos
#Ingreso de las palabras a encontrar


class SopaLetras:
    """
    Clase donde se encuentra se ejecuta todo el programa
    """
    def __init__(self) -> None:
        self.matriz = None
        self.filas = None 
        self.columnas = None
        self.palabras_lista = None 
        self.pequeñas = None
        
    def obtener_datos(self):
        """
        Metodo que obtiene los datos de la sopa de letras
        
        Args:
            None

        Returns:
            matriz: Matriz de la sopa de letras
            palabras_lista: Lista de las palabras a encontrar
            pequeñas: Lista de las palabras pequeñas
        """
        palabras_lista, pequeñas = palabras_encontrar()
        if palabras_lista is None:
            exit()

        #Ingreso de la matriz
        print("Ingresa las filas y columnas de la matriz:    ")
        filas, columnas = map(int, input().split())

        """
        print("Elije el modo de ingresar los datos  \n Por fila(elije 1)")
        dato = int(input("  :"))
        while True:
            if dato == 1:
                print("Ingresa los datos:   ")
                datos_empaquetados = iterar_matriz(filas, columnas, dato)
                break
            else: 
                print("No se eligió un método correcto")
                dato = int(input("Elije el modo de ingresar los datos  \n Por fila(1):"))
        """
        print("Ingresa los datos fila por fila")
        datos_empaquetados = iterar_matriz(filas, columnas, 1)


        if datos_empaquetados == None:
            exit()   #Logica para salir de la matriz si hay errores 
                    #Se puede mejorar en el futuro con un while true 

        self.matriz = Matriz(filas,columnas, datos_empaquetados)
        self.filas = filas
        self.columnas = columnas
        self.palabras_lista = palabras_lista
        self.pequeñas = pequeñas
    
    def normalizar_matriz(self):
        """
        Metodo que normaliza la matriz, obtiene las verticales, las diagonales y las listas de la matriz
        """
        self.verticales = Rotar_M(self.matriz.matriz)
        self.diagonales = obtener_diagonales(self.matriz.matriz,self.filas,self.columnas,self.pequeñas)
        self.listas_matriz = enviar_arreglos(self.matriz.matriz,self.verticales, self.diagonales) #Se introducen todos los arreglos a la matriz
        
    
    def buscar_palabras(self):
        """
        Metodo que busca las palabras en la matriz
        """
        resultados, encontradas = recorrer_matriz(self.listas_matriz,self.palabras_lista)
        if resultados == None:
            print("No se encontro ninguna palabra")
            exit()
        
        mostrar_datos(resultados,encontradas,self.filas,self.columnas)
    
    def ejecutar(self):
        """
        Funcion la cual se encarga de iniciar toda la ejecutcion del programa
        """
        self.obtener_datos()
        self.normalizar_matriz()
        self.buscar_palabras()


def palabras_encontrar():# -> tuple[None, list[bool]] | tuple[list, list[bool]]:
    """
    Ordena las palabras a encontrar
    """
    # Leer la entrada del usuario
    entrada = input("Introduce las palabras en MAYUSCULAS separadas por espacios o comas: ")
    # La siguiente línea estaba causando un error porque `re` no estaba definido globalmente.
    palabras = re.split(r'\s+|,+', entrada)
    
    
    arreglo_palabras = list()
    palabras_pequeñas = [False, False]
    for palabra in palabras:
        
        if not palabra.isupper():
            print("Error. \n Las palabras no fueron escritas en Mayusculas")
            return None, [False,False]
        
        # Eliminar espacios en blanco al inicio y final de cada palabra (por si acaso)
        palabra = palabra.strip()
        
        # Si la palabra tiene longitud 0 (solo separadores), la ignoramos
        if len(palabra) == 0:
            continue
        
        # Convertir la palabra a lista
        palabra_lista = list(palabra)
        
        # Verificar si la palabra es pequeña (longitud 2 o 3)
        #Esto se hace para verificar si hay palabras pequeñas, para que se agreguen como limite al tamanio de las diagonales, Esto para ahorrar tiempo en la busqueda
        if len(palabra_lista) == 2:
            palabras_pequeñas[0] = True
        elif len(palabra_lista) == 3:
            palabras_pequeñas[1] = True
        
        # Agregar la palabra al arreglo solo si no es de longitud 1
        if len(palabra_lista) > 1:
            arreglo_palabras.append(palabra_lista)
    
    return arreglo_palabras, palabras_pequeñas