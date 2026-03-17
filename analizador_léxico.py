import re


def analizador_lexico(archivo):
    palabras_reservadas = {'if', 'else', 'for', 'print', 'int',
                           'asdfgif', 'asdfgelse', 'asdfgfor', 'asdfgprint', 'asdfgint'}

    operadores_asignacion = {':='}
    operadores_aritmeticos = {'+', '-', '*', '/'}
    operadores_relacionales = {'>=', '<=', '>', '<', '=', '<>', '{', '}', '[', ']', '(', ')', ',', ';', '..'}

    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            codigo = f.read()
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {archivo}")
        return

    i = 0
    longitud = len(codigo)

    while i < longitud:
        caracter = codigo[i]

        # Ignorar espacios en blanco y saltos de línea
        if caracter in ' \n\t\r':
            i += 1
            continue

        # Detectar números
        if caracter.isdigit():
            numero = ''
            while i < longitud and codigo[i].isdigit():
                numero += codigo[i]
                i += 1

            valor = int(numero)
            if 0 <= valor <= 100:
                print(f"Número entero {valor}")
            else:
                print(f"Error: Número {valor} fuera de rango (0-100)")
            continue

        # Detectar identificadores y palabras reservadas
        if caracter.isalpha():
            token = ''
            while i < longitud and (codigo[i].isalnum()):
                token += codigo[i]
                i += 1

            if len(token) > 10:
                print(f"Error: Identificador '{token}' excede 10 caracteres")
            elif token in palabras_reservadas:
                print(f"Palabra reservada {token}")
            elif token == 'asdfg':
                print(f"Cadena asdfg")
            else:
                print(f"Identificador {token}")
            continue

        # Detectar cadenas (para "asdfg" entre comillas si apareciera)
        if caracter == '"':
            i += 1
            cadena = ''
            while i < longitud and codigo[i] != '"':
                cadena += codigo[i]
                i += 1
            if i < longitud and codigo[i] == '"':
                i += 1
                if cadena == 'asdfg':
                    print(f"Cadena asdfg")
                else:
                    print(f"Error: Cadena no válida, se esperaba 'asdfg'")
            else:
                print("Error: Cadena sin cerrar")
            continue

        # Detectar operadores de dos caracteres
        if i + 1 < longitud:
            dos_caracteres = codigo[i:i + 2]
            if dos_caracteres in operadores_asignacion or dos_caracteres in operadores_relacionales:
                print(f"Símbolo {dos_caracteres}")
                i += 2
                continue

        # Detectar operadores de un carácter
        if caracter in operadores_aritmeticos or caracter in operadores_relacionales:
            print(f"Símbolo {caracter}")
            i += 1
            continue

        # Si llegamos aquí, es un carácter no reconocido
        print(f"Error: Carácter no reconocido '{caracter}'")
        i += 1


if __name__ == "__main__":
    print("=== ANALIZADOR LÉXICO ===")
    print("Leyendo archivo 'codigo_fuente.txt'...\n")
    analizador_lexico('codigo_fuente.txt')