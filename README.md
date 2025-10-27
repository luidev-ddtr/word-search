# Proyecto Sopa de Letras

Este proyecto es una implementación en Python para resolver sopas de letras. El programa es capaz de encontrar palabras en una matriz de caracteres en dirección horizontal, vertical y diagonal (en ambos sentidos).

## Características Principales

-   **Búsqueda Multidireccional**: Encuentra palabras en horizontal, vertical y diagonal (hacia adelante y en reverso).
-   **Resaltado de Resultados**: Muestra la sopa de letras final, marcando con un `*` las letras que forman las palabras encontradas.
-   **Entrada de Datos por Consola**: Permite al usuario ingresar interactivamente las palabras a buscar, las dimensiones de la matriz y la propia sopa de letras.
-   **Diseño Modular (POO)**: El código está organizado siguiendo los principios de la Programación Orientada a Objetos para facilitar su comprensión y mantenimiento.

## Requisitos

-   Python 3.x

## ¿Cómo utilizarlo?

Para ejecutar el programa, simplemente corre el archivo [main.py](cci:7://file:///c:/Users/angel/Documents/Github/sopa_letras/main.py:0:0-0:0) desde tu terminal. El programa te guiará para que ingreses los datos necesarios.

```bash
python main.py
```

El programa te pedirá la siguiente información:

-   **Palabras a encontrar**: Debes introducir las palabras que quieres buscar, separadas por espacios o comas y en MAYÚSCULAS.

Ejemplo: PALABRA1,PALABRA2 OTRA

-   **Dimensiones de la matriz**: Introduce el número de filas y columnas de tu sopa de letras, separados por un espacio.

Ejemplo: 10 10

-   **Datos de la matriz**: Ingresa la sopa de letras, fila por fila. Cada letra debe estar separada por un espacio.

Ejemplo:

```bash
Ingresa los datos fila por fila
A B C D E F G H I J
K L M N O P Q R S T
... (y así sucesivamente hasta completar todas las filas)
```


Una vez que ingreses todos los datos, el programa buscará las palabras y mostrará en la consola la misma sopa de letras, pero resaltando las letras que forman las palabras encontradas.

## Estructura del Proyecto

El código está organizado de manera modular:

-   **main.py**: Es el punto de entrada del programa. Su única responsabilidad es crear una instancia de la clase SopaLetras y comenzar la ejecución.

-   **sopa_letras/sopa_letras.py**: Contiene la clase principal SopaLetras, que orquesta todo el flujo del programa: pide los datos, prepara la matriz y ejecuta la búsqueda.

-   **modelo/matriz.py**: Define la clase Matriz, una estructura de datos simple para representar la sopa de letras.

-   **sopa_letras/obtener_datos.py**: Contiene funciones para obtener y transformar la matriz (rotarla para obtener las verticales y extraer las diagonales).

-   **sopa_letras/barrido_de_nodos.py**: Aquí se encuentra el algoritmo principal de búsqueda de palabras.

-   **sopa_letras/mostrar_datos.py**: Se encarga de mostrar los resultados de una manera legible.

## Funcionamiento Interno

### Estrategia Principal (Lógica y Algoritmos)

La estrategia central del programa es transformar un problema de búsqueda 2D en un problema de búsqueda 1D para simplificar la lógica.

Recopilación y Estructura de Datos: Al leer la matriz, cada letra no solo se almacena como un carácter, sino como una tupla ('A', (fila, columna)). Esto es crucial, ya que permite "recordar" la posición original de cada letra incluso después de transformar la matriz.

Normalización de la Matriz: En lugar de buscar en tres direcciones diferentes (horizontal, vertical, diagonal), el programa genera una lista que contiene todas las posibles secuencias de letras:

-   **Horizontales**: Las filas originales de la matriz.

-   **Verticales**: Se obtienen rotando la matriz 90 grados.

-   **Diagonales**: Se extraen todas las secuencias diagonales en ambos sentidos (de izquierda a derecha y de derecha a izquierda).

-   **Aplanamiento**: Todas estas secuencias (horizontales, verticales y diagonales) se concatenan en una única y larga lista de tuplas (letra, posición). Esto permite que el algoritmo de búsqueda solo necesite recorrer una lista lineal.

-   **Algoritmo de Búsqueda (Ventana Deslizante)**:

-   **Diccionario de Búsqueda**: Antes de buscar, se crea un diccionario que contiene cada palabra a buscar y su versión invertida. Esto permite encontrar palabras escritas en ambos sentidos (ej. "CASA" y "ASAC") con una sola pasada.

-   **Ventana Deslizante**: El algoritmo recorre la lista aplanada usando una "ventana deslizante". Genera todas las subcadenas posibles (dentro de los límites de longitud de las palabras buscadas) y las compara con las palabras del diccionario.

-   **Uso de set para Resultados**: Cuando se encuentra una palabra, las coordenadas de sus letras se almacenan en un set. El uso de un set     es una decisión de diseño inteligente, ya que evita almacenar posiciones duplicadas si una letra forma parte de más de una palabra encontrada.

## Estructuras de Datos Clave

-   **list de tuple**: La estructura [(letra, (fila, col)), ...] es el núcleo del programa. Permite manipular las secuencias de letras sin perder su ubicación original.

-   **dict**: Se utiliza para una búsqueda eficiente de las palabras y sus inversas. La clave es la palabra y el valor es su inversa, lo que permite una complejidad de búsqueda promedio de O(1).

-   **set**: Se usa para almacenar las coordenadas de las letras de las palabras encontradas, garantizando que no haya duplicados y que el resaltado final sea correcto.
