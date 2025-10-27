#Se crea la clase matriz, la cual sera la principal encargada de generar matrices
class Palabras():
    def __init__(self, palabras:list):
        #Sera una lista con todas las palabras
        self.palabras = palabras
    
    def __str__(self):
        return "\n".join(map(str, self.palabras))


class Matriz:
    def __init__(self, filas: int, columnas: int, datos=None):
        """
        Inicializa una matriz con un número de filas y columnas.
        Si se proporcionan datos, se usan para llenar la matriz.
        """
        self.filas = filas
        self.columnas = columnas
        self.matriz = self._crear_matriz(datos)

    def _crear_matriz(self, datos):
        """
        Crea una matriz a partir de los datos proporcionados.
        Si no se proporcionan datos, se crea una matriz vacía (rellena con ceros).
        """
        if datos is not None:
            # Verifica que los datos coincidan con las dimensiones
            if len(datos) != self.filas or any(len(fila) != self.columnas for fila in datos):
                raise ValueError("Los datos no coinciden con las dimensiones de la matriz")
            return datos
        else:
            # Crea una matriz vacía (rellena con ceros)
            return [[0 for _ in range(self.columnas)] for _ in range(self.filas)]
            
    #Muestra los datos almacenados
    def mostrar_datos(self):
        """
        Muestra los datos de la matriz.
        """
        for fila in self.matriz:
            print(" ".join(map(str, fila)))
    
    def mostrar_fila(self, fila):
        for dato in fila:
            print(dato, end=" ")
    
    def mostrar_columna(self, columna):
        for fila in self.matriz:
            print(fila[columna], end=" ")