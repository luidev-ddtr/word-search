import unicodedata

def formateo(row_data):# -> list:
    new_string = []
    
    for c in row_data:
        # Normalizar el carácter para descomponer caracteres acentuados
        normalized_char = unicodedata.normalize("NFD", c)
        
        # Filtrar diacríticos y caracteres no alfabéticos
        filtered_char = []
        for char_part in normalized_char:
            if unicodedata.category(char_part) == "Mn":
                continue  # Ignorar diacríticos
            elif char_part.isalpha():
                filtered_char.append(char_part.upper())  
            else:
                filtered_char.append("-")  # Reemplazar caracteres no alfabéticos
        
        # Unir las partes del carácter filtrado
        filtered_char = "".join(filtered_char)
        
        # Si el carácter filtrado está vacío, reemplazarlo con "*"
        if not filtered_char:
            filtered_char = "-"
        
        new_string.append(filtered_char)
    
    return new_string


#Script para convertir en mayuscula una seria de palabras
def capitalizate(array):
    array = [word.upper() for word in array]
    return array




if __name__ == "__main__":

    lista = list(input("write the word list: "))
    capitalizate_list = capitalizate(lista)

    print("".join(capitalizate_list))