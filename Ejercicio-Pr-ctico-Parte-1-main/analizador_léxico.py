import re


class TablaErrores:
    def __init__(self):
        self.errores = []
        self.contador = 0

    def agregar_error(self, tipo, descripcion, linea, columna, lexema=""):
        self.contador += 1
        error = {
            'id': self.contador,
            'tipo': tipo,
            'descripcion': descripcion,
            'linea': linea,
            'columna': columna,
            'lexema': lexema
        }
        self.errores.append(error)
        return error

    def mostrar(self):
        if not self.errores:
            print("\n=== TABLA DE ERRORES ===")
            print("No se detectaron errores durante el análisis.")
            return

        print("\n" + "=" * 90)
        print("TABLA DE ERRORES".center(90))
        print("=" * 90)
        print(f"{'ID':^5} {'TIPO':^35} {'LÍNEA':^8} {'COL':^8} {'LEXEMA':^20}")
        print("-" * 90)

        for error in self.errores:
            print(f"{error['id']:^5} {error['tipo']:35} {error['linea']:^8} {error['columna']:^8} {error['lexema']:20}")

        print("-" * 90)
        print(f"Total de errores: {self.contador}")
        print("=" * 90)

    def mostrar_resumen(self):
        resumen = {}
        for error in self.errores:
            tipo = error['tipo']
            if tipo not in resumen:
                resumen[tipo] = 0
            resumen[tipo] += 1
        if resumen:
            print("\n=== RESUMEN DE ERRORES ===")
            for tipo, cantidad in resumen.items():
                print(f"  {tipo}: {cantidad} error(es)")


def analizador_lexico(archivo):
    patron_identificador = re.compile(r'^[a-zA-Z][a-zA-Z0-9]{0,9}$')
    patron_numero = re.compile(r'^[0-9]+$')
    patron_cadena = re.compile(r'^"asdfg"$')

    palabras_reservadas = {'if', 'else', 'for', 'print', 'int',
                           'asdfgif', 'asdfgelse', 'asdfgfor', 'asdfgprint', 'asdfgint'}

    operadores_asignacion = {':='}
    operadores_aritmeticos = {'+', '-', '*', '/'}
    operadores_relacionales = {'>=', '<=', '>', '<', '=', '<>', '{', '}', '[', ']', '(', ')', ',', ';', '..'}

    tabla_errores = TablaErrores()

    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            codigo = f.read()
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {archivo}")
        return

    i = 0
    longitud = len(codigo)
    linea_actual = 1
    columna_actual = 1

    print("=== ANALIZADOR LÉXICO CON TABLA DE ERRORES ===")
    print("Leyendo archivo 'codigo_fuente.txt'...\n")
    print("=== TOKENS DETECTADOS ===\n")

    while i < longitud:
        caracter = codigo[i]

        if caracter == '\n':
            linea_actual += 1
            columna_actual = 1
            i += 1
            continue

        if caracter in ' \t\r':
            columna_actual += 1
            i += 1
            continue

        if caracter.isdigit():
            inicio_col = columna_actual
            numero = ''
            while i < longitud and codigo[i].isdigit():
                numero += codigo[i]
                i += 1
                columna_actual += 1

            if patron_numero.match(numero):
                valor = int(numero)
                if 0 <= valor <= 100:
                    print(f"Número entero {valor}")
                else:
                    print(f"Error: Número {valor} fuera de rango (0-100)")
                    tabla_errores.agregar_error(
                        "Error de Rango (Número)",
                        f"El número {valor} está fuera del rango permitido (0-100)",
                        linea_actual,
                        inicio_col,
                        numero
                    )
            else:
                tabla_errores.agregar_error(
                    "Error Léxico",
                    f"Número con formato inválido: {numero}",
                    linea_actual,
                    inicio_col,
                    numero
                )
            continue

        if caracter.isalpha():
            inicio_col = columna_actual
            token = ''
            while i < longitud and (codigo[i].isalnum()):
                token += codigo[i]
                i += 1
                columna_actual += 1

            if len(token) > 10:
                print(f"Error: Identificador '{token}' excede 10 caracteres")
                tabla_errores.agregar_error(
                    "Error de Longitud (Identificador)",
                    f"El identificador '{token}' tiene {len(token)} caracteres (máx 10)",
                    linea_actual,
                    inicio_col,
                    token
                )
            elif token in palabras_reservadas:
                print(f"Palabra reservada {token}")
            elif token == 'asdfg':
                print(f"Cadena asdfg")
            else:
                if patron_identificador.match(token):
                    print(f"Identificador {token}")
                else:
                    print(f"Error: Identificador inválido '{token}'")
                    tabla_errores.agregar_error(
                        "Error Léxico",
                        f"Formato de identificador inválido: {token}",
                        linea_actual,
                        inicio_col,
                        token
                    )
            continue

        if caracter == '"':
            inicio_col = columna_actual
            i += 1
            columna_actual += 1
            cadena = ''
            while i < longitud and codigo[i] != '"':
                cadena += codigo[i]
                i += 1
                columna_actual += 1
            if i < longitud and codigo[i] == '"':
                i += 1
                columna_actual += 1
                if patron_cadena.match(f'"{cadena}"'):
                    print(f"Cadena asdfg")
                else:
                    print(f"Error: Cadena no válida, se esperaba 'asdfg'")
                    tabla_errores.agregar_error(
                        "Error de Cadena",
                        f"Se esperaba 'asdfg', se encontró '{cadena}'",
                        linea_actual,
                        inicio_col,
                        f'"{cadena}"'
                    )
            else:
                print("Error: Cadena sin cerrar")
                tabla_errores.agregar_error(
                    "Error de Cadena",
                    "La cadena no fue cerrada correctamente",
                    linea_actual,
                    inicio_col,
                    f'"{cadena}'
                )
            continue

        if i + 1 < longitud:
            dos_caracteres = codigo[i:i + 2]
            if dos_caracteres in operadores_asignacion or dos_caracteres in operadores_relacionales:
                print(f"Símbolo {dos_caracteres}")
                i += 2
                columna_actual += 2
                continue

        if caracter in operadores_aritmeticos or caracter in operadores_relacionales:
            print(f"Símbolo {caracter}")
            i += 1
            columna_actual += 1
            continue

        print(f"Error: Carácter no reconocido '{caracter}'")
        tabla_errores.agregar_error(
            "Error: Carácter no reconocido",
            f"El carácter '{caracter}' no pertenece al lenguaje",
            linea_actual,
            columna_actual,
            caracter
        )
        i += 1
        columna_actual += 1

    tabla_errores.mostrar()
    tabla_errores.mostrar_resumen()


if __name__ == "__main__":
    analizador_lexico('codigo_fuente.txt')