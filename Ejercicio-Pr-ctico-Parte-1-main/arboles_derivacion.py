"""
TAREA 3 - BNF y Árboles de Derivación
Marcos Emanuel Méndez Ortega
0905-23-5324
"""

class ArbolDerivacion:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hijos = []
        self.nivel = 0

    def agregar(self, hijo):
        self.hijos.append(hijo)
        return self

    def mostrar(self, prefijo="", es_ultimo=True):
        conector = "└── " if es_ultimo else "├── "
        print(prefijo + conector + self.nombre)

        prefijo += "    " if es_ultimo else "│   "

        for i, hijo in enumerate(self.hijos):
            es_ultimo_hijo = (i == len(self.hijos) - 1)
            if isinstance(hijo, ArbolDerivacion):
                hijo.mostrar(prefijo, es_ultimo_hijo)
            else:
                conector_hijo = "└── " if es_ultimo_hijo else "├── "
                print(prefijo + conector_hijo + str(hijo))

def arbol_asignacion(id, num):
    raiz = ArbolDerivacion("<asignacion>")
    ident = ArbolDerivacion("<identificador>")
    ident.agregar(id)
    raiz.agregar(ident)
    raiz.agregar(":=")
    expresion = ArbolDerivacion("<expresion>")
    termino = ArbolDerivacion("<termino>")
    factor = ArbolDerivacion("<factor>")
    numero = ArbolDerivacion("<numero>")
    numero.agregar(str(num))
    raiz.agregar(expresion.agregar(termino.agregar(factor.agregar(numero))))
    return raiz

def arbol_impresion():
    raiz = ArbolDerivacion("<impresion>")
    raiz.agregar("print")
    cadena = ArbolDerivacion("<cadena>")
    cadena.agregar('"asdfg"')
    raiz.agregar(cadena)
    return raiz

def arbol_declaracion(nombre):
    raiz = ArbolDerivacion("<declaracion>")
    raiz.agregar("int")
    ident = ArbolDerivacion("<identificador>")
    ident.agregar(nombre)
    raiz.agregar(ident)
    return raiz

def arbol_condicional():
    raiz = ArbolDerivacion("<condicional>")
    raiz.agregar("if")
    raiz.agregar("(")
    expresion = ArbolDerivacion("<expresion>")
    termino = ArbolDerivacion("<termino>")
    factor = ArbolDerivacion("<factor>")
    comparacion = ArbolDerivacion("<identificador>")
    comparacion.agregar("a >= b")
    raiz.agregar(expresion.agregar(termino.agregar(factor.agregar(comparacion))))
    raiz.agregar(")")
    sentencia = ArbolDerivacion("<sentencia>")
    asignacion = ArbolDerivacion("<asignacion>")
    ident = ArbolDerivacion("<identificador>")
    ident.agregar("x")
    asignacion.agregar(ident)
    asignacion.agregar(":=")
    exp = ArbolDerivacion("<expresion>")
    term = ArbolDerivacion("<termino>")
    fac = ArbolDerivacion("<factor>")
    num = ArbolDerivacion("<numero>")
    num.agregar("1")
    raiz.agregar(sentencia.agregar(asignacion.agregar(exp.agregar(term.agregar(fac.agregar(num))))))
    return raiz

def arbol_bloque():
    raiz = ArbolDerivacion("<bloque>")
    raiz.agregar("{")
    programa = ArbolDerivacion("<programa>")
    declaracion = ArbolDerivacion("<declaracion>")
    declaracion.agregar("int")
    ident1 = ArbolDerivacion("<identificador>")
    ident1.agregar("x")
    declaracion.agregar(ident1)
    asignacion = ArbolDerivacion("<asignacion>")
    ident2 = ArbolDerivacion("<identificador>")
    ident2.agregar("x")
    asignacion.agregar(ident2)
    asignacion.agregar(":=")
    expresion = ArbolDerivacion("<expresion>")
    termino = ArbolDerivacion("<termino>")
    factor = ArbolDerivacion("<factor>")
    numero = ArbolDerivacion("<numero>")
    numero.agregar("10")
    raiz.agregar(programa)
    programa.agregar(declaracion)
    programa.agregar(asignacion.agregar(expresion.agregar(termino.agregar(factor.agregar(numero)))))
    raiz.agregar("}")
    return raiz

def mostrar_titulo(texto):
    print("\n" + "=" * 60)
    print(f"  {texto}")
    print("=" * 60)

def mostrar_bnf():
    print("\n" + "=" * 60)
    print("  GRAMÁTICA BNF DEL LENGUAJE")
    print("=" * 60)
    print("""
<programa>     ::= <sentencia> | <sentencia> <programa>
<sentencia>    ::= <asignacion> | <condicional> | <bucle> | <impresion> | <declaracion> | <bloque>
<asignacion>   ::= <identificador> ":=" <expresion>
<condicional>  ::= "if" "(" <expresion> ")" <sentencia> | "if" "(" <expresion> ")" <sentencia> "else" <sentencia>
<bucle>        ::= "for" <identificador> ":=" <expresion> ".." <expresion> <sentencia>
<impresion>    ::= "print" <cadena>
<declaracion>  ::= "int" <identificador>
<bloque>       ::= "{" <programa> "}"
<expresion>    ::= <termino> | <expresion> <operador_rel> <termino>
<termino>      ::= <factor> | <termino> <operador_arit> <factor>
<factor>       ::= <identificador> | <numero> | "(" <expresion> ")"
<identificador>::= <letra> {<letra> | <digito>}  (max. 10 caracteres)
<numero>       ::= <digito> {<digito>}  (0-100)
<cadena>       ::= "asdfg"
<operador_arit>::= "+" | "-" | "*" | "/"
<operador_rel> ::= ">" | "<" | ">=" | "<=" | "=" | "<>"
    """)

if __name__ == "__main__":
    mostrar_bnf()

    mostrar_titulo("EJEMPLO 1: Asignación - x := 25")
    arbol_asignacion("x", 25).mostrar()

    mostrar_titulo("EJEMPLO 2: Impresión - print \"asdfg\"")
    arbol_impresion().mostrar()

    mostrar_titulo("EJEMPLO 3: Declaración - int contador")
    arbol_declaracion("contador").mostrar()

    mostrar_titulo("EJEMPLO 4: Condicional - if (a >= b) x := 1")
    arbol_condicional().mostrar()

    mostrar_titulo("EJEMPLO 5: Bloque - { int x x := 10 }")
    arbol_bloque().mostrar()