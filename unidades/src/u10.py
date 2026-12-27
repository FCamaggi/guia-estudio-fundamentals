"""Unidad U10 · Computación (M3): Python y hojas de cálculo. Fuente del fragmento unidades/u10-computacion.html."""
from html import escape

from gen_unit import eq


def code(src: str) -> str:
    """Code block that keeps line breaks; MathJax skips <code>, so $ is literal here."""
    return f'<code class="cb">{escape(src.strip(chr(10)))}</code>'


def c(src: str) -> str:
    """Inline code."""
    return f"<code>{escape(src)}</code>"


UNIT = {
    "id": "u10",
    "num": "COM",
    "title": "Computación",
    "file": "u10-computacion.html",
    "module": 3,
    "weight": "12 preguntas de 32 en el módulo 3 (unas 8 de Python y 4 de hojas de cálculo) · unos 43 minutos",
    "registro_ej": ["Guía 2'2026 P48", "Control de flujo", "Lectura: no vi que el return estaba dentro del for externo", "Antes de contar iteraciones, marca con el dedo dónde termina cada bloque por su sangría"],
    "mapa": {
        "key": "Computación son 12 preguntas: unas 8 de Python (qué imprime un código, qué hace una línea, cuál es el primer error, qué diferencia hay entre dos funciones) y unas 4 de hojas de cálculo (qué devuelve una fórmula o cuál fórmula hace algo). No se programa: se lee. Lo que da puntos es simular el código a mano con una tabla de variables y conocer bien los operadores, la sangría y unas diez funciones de Excel.",
        "goals": [
            "Distinguir los tipos int, float, str y bool, y evaluar expresiones con /, //, %, ** y operadores lógicos.",
            "Seguir if, for, while, break y return, contando cuántas veces se ejecuta una línea.",
            "Reconocer errores de sintaxis y de ejecución y cuál aparece primero.",
            "Usar funciones, strings (índices y cortes), listas, diccionarios y archivos.",
            "Leer una clase: qué crea una instancia, qué es self, qué cambia un método.",
            "Calcular el resultado de fórmulas con SI, Y, O, SUMA, CONTAR, CONTAR.SI, BUSCARV y funciones de texto, y saber cómo cambian al copiarlas.",
        ],
        "exam": [
            "Tipos y operadores (IIC1103 unidad 1): tipo de una variable, resultado de una operación con %, // o /.",
            "Control de flujo y errores (unidad 2): seguir asignaciones, qué hace una línea de una clase, primer error de un código.",
            "Funciones, listas y ciclos (unidad 3): contar impresiones en ciclos anidados, qué operación calcula una función, diferencia entre dos funciones.",
            "Hojas de cálculo (TRANS): fórmula con SI e Y, BUSCARV, funciones de texto, una fórmula que se pueda copiar hacia abajo.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P46 a P51 y Guía 2'2026 P46 a P51 (en tu repo privado).",
        ],
        "extra": '<div class="why"><b>Cómo simular código:</b> dibuja una tabla con una columna por variable y una fila por cada línea que se ejecuta. Es más rápido que razonar en la cabeza y evita perder la cuenta en los ciclos.</div>',
    },
    "teoria": [
        {
            "title": "Tipos, operadores y expresiones",
            "body": r"""<ul><li><b>Tipos:</b> """ + c("int") + " (5), " + c("float") + " (5.0), " + c("str") + ' ("5"), ' + c("bool") + " (" + c("True") + ", " + c("False") + "). Una comparación como " + c("10 > 5") + " es un " + c("bool") + r""".</li>
<li><b>División:</b> """ + c("/") + " siempre da float (" + c("7 / 7") + " es 1.0); " + c("//") + " es división entera (" + c("17 // 5") + " es 3); " + c("%") + " es el resto (" + c("17 % 5") + " es 2); " + c("**") + r""" es potencia.</li>
<li><b>Prioridad:</b> paréntesis, luego """ + c("**") + ", luego " + c("* / // %") + ", luego " + c("+ -") + ", luego comparaciones, luego " + c("not") + ", " + c("and") + ", " + c("or") + ". Así " + c("2 + 3 * 2 ** 2") + r""" es 14.</li>
<li><b>Conversiones:</b> """ + c("int('7')") + " es 7, " + c("str(7)") + " es '7', " + c("int(3.9)") + " es 3 (trunca). " + c("'3' + 4") + r""" es error de tipo; """ + c("'ab' * 3") + r""" es 'ababab'.</li>
<li><b>Asignación:</b> """ + c("a = a % 2") + " usa el valor anterior de a. " + c("a += 1") + " equivale a " + c("a = a + 1") + r""".</li></ul>
<div class="why"><b>Atajo para el resto:</b> """ + c("n % 2") + " es 0 si n es par; " + c("n % 10") + " es la última cifra; " + c("(b + 13) % 10") + " primero suma y después saca la última cifra.</div>",
        },
        {
            "title": "Control de flujo y errores",
            "body": r"""<p>En Python la <b>sangría</b> define los bloques. Una línea pertenece al """ + c("if") + ", " + c("for") + " o " + c("def") + r""" de arriba solo si está más adentro que él.</p>"""
            + code("""
for i in range(2):          # i toma 0 y 1
    for j in range(i, 5):   # j va de i a 4
        print("Hola")
    return True             # dentro del for externo: corta en la primera vuelta
""")
            + r"""<ul><li>""" + c("range(n)") + " da 0 a n − 1; " + c("range(a, b)") + " da a a b − 1; " + c("range(a, b, p)") + r""" avanza de p en p. El número de vueltas de """ + c("range(a, b)") + r""" es b − a.</li>
<li>""" + c("break") + " sale del ciclo más cercano; " + c("continue") + " salta a la siguiente vuelta; " + c("return") + r""" sale de la función entera, aunque esté dentro de un ciclo.</li>
<li>""" + c("while condición:") + r""" repite mientras la condición sea verdadera. Si nada la cambia, el ciclo es infinito.</li>
<li>Solo se ejecuta la primera rama verdadera de un """ + c("if / elif / else") + r""".</li></ul>
<p><b>Errores:</b></p>
<ul><li><b>De sintaxis</b> (""" + c("SyntaxError") + ", " + c("IndentationError") + "): Python los detecta al leer el archivo, <b>antes</b> de ejecutar nada. Ejemplos: " + c("if x = 3:") + " (debe ser " + c("==") + "), " + c("x => y") + " (debe ser " + c(">=") + r"""), falta de dos puntos, sangría inconsistente.</li>
<li><b>De ejecución</b> (aparecen al llegar a la línea): """ + c("ZeroDivisionError") + ", " + c("NameError") + " (variable no definida), " + c("TypeError") + " (" + c("'3' + 4") + "), " + c("IndexError") + " (índice fuera de la lista), " + c("KeyError") + r""" (clave que no está en el diccionario).</li></ul>
<div class="why"><b>"¿Cuál es el primer error?":</b> recorre el código de arriba abajo buscando primero errores de sintaxis; solo si no hay, piensa en lo que falla al ejecutar.</div>""",
        },
        {
            "title": "Funciones, strings, listas y diccionarios",
            "body": r"""<ul><li><b>Funciones:</b> """ + c("def f(x):") + " define; " + c("return") + " devuelve un valor. Si una función termina sin " + c("return") + ", devuelve " + c("None") + r""". Las variables creadas dentro son locales.</li>
<li><b>Strings:</b> el primer índice es 0 y """ + c("s[-1]") + " es el último. " + c("s[a:b]") + " va de a hasta b − 1. " + c("len(s)") + ", " + c("s.upper()") + ", " + c("s.lower()") + ", " + c("s.split(',')") + ", " + c("','.join(lista)") + ", " + c("s.strip()") + ". Los strings no se pueden modificar: " + c("s.upper()") + r""" devuelve uno nuevo.</li>
<li><b>Listas:</b> """ + c("append(x)") + " agrega al final, " + c("pop()") + " saca el último, " + c("x in lista") + " pregunta si está, " + c("sorted(lista)") + " devuelve una copia ordenada, " + c("lista.sort()") + r""" ordena la misma lista. Las listas sí se modifican.</li>
<li><b>Alias:</b> """ + c("b = a") + " no copia la lista: a y b son la misma. Para copiar, " + c("b = a[:]") + " o " + c("b = list(a)") + r""".</li>
<li><b>Comprensión de listas:</b> """ + c("[x * x for x in range(5) if x % 2 == 1]") + r""" es [1, 9].</li>
<li><b>Diccionarios:</b> """ + c("d['clave'] = valor") + " crea o cambia; " + c("d.get('k', 0)") + " devuelve 0 si la clave no está; " + c("for k in d:") + r""" recorre las claves.</li></ul>"""
            + code("""
def f2(y):                  # todos los pares i-j, con repetidos
    x1 = []
    for i in y:
        for j in y:
            x1.append(str(i) + '-' + str(j))
    return x1
# Si antes de append se pregunta  if d not in x1:  el resultado es el mismo sin duplicados.
"""),
        },
        {
            "title": "Clases, archivos y recursión",
            "body": code("""
class Cuenta:
    tasa = 0.01                    # atributo de clase: compartido
    def __init__(self, saldo):     # se ejecuta al crear la instancia
        self.saldo = saldo         # atributo de la instancia
    def depositar(self, monto):
        self.saldo += monto

c = Cuenta(100)                    # crea (inicializa) una instancia
c.depositar(50)                    # c.saldo pasa a 150
""")
            + r"""<ul><li>""" + c("x = Test()") + " crea una instancia nueva. " + c("self") + r""" es la instancia sobre la que se llama el método.</li>
<li>Asignar """ + c("x.opt = 2") + r""" cambia el atributo solo para esa instancia; las demás siguen viendo el valor de la clase.</li>
<li><b>Archivos:</b> """ + c("with open('datos.txt') as f:") + " abre y cierra solo; " + c("for linea in f:") + " recorre línea por línea; cada línea trae " + c("\\n") + " al final, por eso se usa " + c("linea.strip().split(',')") + ". El modo " + c("'w'") + " borra y escribe; " + c("'a'") + r""" agrega al final.</li>
<li><b>Recursión:</b> una función que se llama a sí misma con un caso más chico y tiene un <b>caso base</b> que la detiene. Sin caso base, se repite hasta un error de recursión.</li></ul>"""
            + code("""
def g(n):
    if n <= 1:          # caso base
        return 1
    return n + g(n - 1) # g(4) = 4 + 3 + 2 + 1 = 10
"""),
        },
        {
            "title": "Hojas de cálculo",
            "body": r"""<p>En el Excel en español los argumentos se separan con punto y coma. Las funciones que más se preguntan (entre paréntesis, el nombre en inglés):</p>
<div class="formulas"><table><thead><tr><th>Función</th><th>Qué devuelve</th><th>Ejemplo</th></tr></thead><tbody>
<tr><td>""" + c("SI(cond;a;b)") + " (IF)</td><td>a si la condición es verdadera, b si no</td><td>" + c('=SI(A1>=4;"Aprueba";"Reprueba")') + r"""</td></tr>
<tr><td>""" + c("Y(...)") + ", " + c("O(...)") + " (AND, OR)</td><td>VERDADERO si se cumplen todas / alguna</td><td>" + c("=Y(A1>0;B1>0)") + r"""</td></tr>
<tr><td>""" + c("SUMA") + ", " + c("PROMEDIO") + ", " + c("MAX") + ", " + c("MIN") + "</td><td>Operan sobre un rango</td><td>" + c("=SUMA(D2:M2)") + r"""</td></tr>
<tr><td>""" + c("CONTAR") + " (COUNT)</td><td>Cuántas celdas tienen <b>números</b></td><td>" + c("=CONTAR(D2:M2)") + r"""</td></tr>
<tr><td>""" + c("CONTARA") + " (COUNTA)</td><td>Cuántas celdas no están vacías</td><td>" + c("=CONTARA(B:B)") + r"""</td></tr>
<tr><td>""" + c("CONTAR.SI") + ", " + c("SUMAR.SI") + "</td><td>Cuentan o suman las que cumplen un criterio</td><td>" + c('=CONTAR.SI(B2:B9;">=4")') + r"""</td></tr>
<tr><td>""" + c("BUSCARV(valor;rango;col;0)") + " (VLOOKUP)</td><td>Busca el valor en la <b>primera columna</b> del rango y devuelve la columna número col del rango; 0 o FALSO pide coincidencia exacta</td><td>" + c("=BUSCARV(E4;A:C;2;0)") + r"""</td></tr>
<tr><td>""" + c("IZQUIERDA") + ", " + c("DERECHA") + ", " + c("EXTRAE") + ", " + c("LARGO") + "</td><td>Primeros n caracteres, últimos n, n desde una posición, largo</td><td>" + c('=IZQUIERDA("Excel";2)') + " es Ex</td></tr>" + r"""
<tr><td>""" + c("MAYUSC") + ", " + c("MINUSC") + ", " + c("CONCAT") + ", " + c("&") + "</td><td>Mayúsculas, minúsculas, unir textos</td><td>" + c('=A1&" - "&B1') + r"""</td></tr>
</tbody></table></div>
<p><b>Referencias al copiar:</b> una referencia relativa (""" + c("B2") + ") se mueve con la celda: copiada una columna a la derecha y tres filas abajo queda " + c("C5") + ". El signo " + c("$") + " la fija: " + c("$E$1") + " no cambia nunca, " + c("$E1") + " fija la columna y " + c("E$1") + r""" fija la fila.</p>
<div class="why"><b>BUSCARV:</b> el número de columna se cuenta desde la primera columna del rango, no desde la columna A de la hoja. Si el valor buscado no está en la primera columna del rango, BUSCARV no sirve. BUSCARH busca en la primera fila, no en la primera columna.</div>""",
        },
    ],
    "ejemplos": [
        {
            "title": "División entera, resto y división", "diff": 1,
            "stmt": "¿Qué imprime este código?" + code("""
a = 17
b = 5
print(a // b, a % b, a / b)
"""),
            "opts": ["3 2 3.4", "3.4 2 3", "3 3 3.4", "3 2 3"],
            "predict": "Hay un resultado de cada operador, en ese orden.",
            "hint": "17 = 3 · 5 + 2.",
            "steps": [("Paso 1 · //", c("17 // 5") + " es 3.", ""),
                      ("Paso 2 · %", "Resto 2.", ""),
                      ("Paso 3 · /", "3.4, siempre float.", "")],
            "ans": "a", "final": "3 2 3.4.",
            "wrong": "b) cambia el orden. c) confunde el resto con el cociente. d) trata / como división entera.",
        },
        {
            "title": "Contar vueltas de ciclos anidados", "diff": 2,
            "stmt": "¿Cuántas veces se imprime un asterisco?" + code("""
for i in range(1, 4):
    for j in range(i):
        print("*")
"""),
            "opts": ["6", "9", "3", "10"],
            "predict": "El ciclo interno depende de i, así que no es 3 · 3.",
            "hint": "i vale 1, 2 y 3.",
            "steps": [("Paso 1 · Vueltas internas", "i = 1: 1 vez; i = 2: 2 veces; i = 3: 3 veces.", ""),
                      ("Paso 2 · Total", "1 + 2 + 3 = 6.", "")],
            "ans": "a", "final": "6.",
            "wrong": "b) supone 3 vueltas internas siempre. c) cuenta solo el ciclo externo. d) incluye i = 4, pero range(1, 4) termina en 3.",
        },
        {
            "title": "return dentro de un ciclo", "diff": 2,
            "stmt": "¿Qué devuelve " + c("f([1, 5, 2, 7])") + "?" + code("""
def f(xs):
    for x in xs:
        if x > 3:
            return x
    return -1
"""),
            "opts": ["5", "7", "−1", "[5, 7]"],
            "predict": "return termina la función la primera vez que se ejecuta.",
            "hint": "Recorre la lista en orden.",
            "steps": [("Paso 1 · x = 1", "No es mayor que 3.", ""),
                      ("Paso 2 · x = 5", "Es mayor que 3: devuelve 5 y la función termina.", "")],
            "ans": "a", "final": "5.",
            "wrong": "b) supone que sigue hasta el último mayor que 3. c) el return −1 solo se ejecuta si ninguno es mayor que 3. d) la función devuelve un número, no arma una lista.",
        },
        {
            "title": "Cortes de strings", "diff": 1,
            "stmt": "¿Qué imprime este código?" + code("""
s = "Fundamentals"
print(s[2:6] + s[-3:])
"""),
            "opts": ["ndamals", "ndamentals", "undaals", "ndametal"],
            "predict": "s[2:6] tiene 4 letras y s[-3:] las últimas 3.",
            "hint": "F es el índice 0.",
            "steps": [("Paso 1 · s[2:6]", "Índices 2, 3, 4, 5: n, d, a, m.", ""),
                      ("Paso 2 · s[-3:]", "Las tres últimas: a, l, s.", ""),
                      ("Paso 3 · Unir", "ndam + als = ndamals.", "")],
            "ans": "a", "final": "ndamals.",
            "wrong": "b) toma s[2:] completo. c) empieza en el índice 1. d) no corresponde a ningún corte de los pedidos.",
        },
        {
            "title": "Alias de listas", "diff": 2,
            "stmt": "¿Qué imprime este código?" + code("""
a = [1, 2, 3]
b = a
b.append(4)
print(len(a))
"""),
            "opts": ["4", "3", "Error, porque a no se modificó", "1"],
            "predict": "b = a no crea una lista nueva.",
            "hint": "a y b apuntan al mismo objeto.",
            "steps": [("Paso 1 · Alias", "b es otro nombre para la misma lista.", ""),
                      ("Paso 2 · Modificar", "append agrega 4 a esa lista; a también la ve.", "")],
            "ans": "a", "final": "4.",
            "wrong": "b) supone que b = a copia. c) no hay error. d) no tiene relación con el código.",
        },
        {
            "title": "Clases e instancias", "diff": 2,
            "stmt": "¿Qué imprime este código?" + code("""
class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo
    def depositar(self, m):
        self.saldo += m

c = Cuenta(100)
c.depositar(50)
d = Cuenta(10)
print(c.saldo + d.saldo)
"""),
            "opts": ["160", "60", "260", "150"],
            "predict": "Cada instancia tiene su propio saldo.",
            "hint": "El depósito solo afecta a c.",
            "steps": [("Paso 1 · c", "Empieza en 100 y queda en 150.", ""),
                      ("Paso 2 · d", "Empieza y queda en 10.", ""),
                      ("Paso 3 · Suma", "150 + 10 = 160.", "")],
            "ans": "a", "final": "160.",
            "wrong": "b) aplica el depósito a d. c) suma el depósito dos veces. d) olvida el saldo de d.",
        },
        {
            "title": "Recursión", "diff": 2,
            "stmt": "¿Qué devuelve " + c("g(4)") + "?" + code("""
def g(n):
    if n <= 1:
        return 1
    return n + g(n - 1)
"""),
            "opts": ["10", "24", "4", "La función nunca termina."],
            "predict": "Cada llamada suma n y baja en uno hasta el caso base.",
            "hint": "Desarrolla: g(4) = 4 + g(3).",
            "steps": [("Paso 1 · Desarrollar", "4 + 3 + 2 + g(1).", ""),
                      ("Paso 2 · Caso base", "g(1) = 1, total 10.", "")],
            "ans": "a", "final": "10.",
            "wrong": "b) multiplica (sería el factorial). c) devuelve solo n. d) hay caso base para n ≤ 1.",
        },
        {
            "title": "Copiar una fórmula con referencias absolutas", "diff": 2,
            "stmt": "La celda C2 contiene " + c("=B2*$E$1") + ". Si se copia C2 en D5, ¿qué fórmula queda en D5?",
            "opts": [c("=C5*$E$1"), c("=B5*$E$1"), c("=C5*$F$4"), c("=B2*$E$1")],
            "predict": "Se mueve una columna a la derecha y tres filas abajo.",
            "hint": "Lo que lleva " + c("$") + " no se mueve.",
            "steps": [("Paso 1 · Relativa", "B2 se mueve igual que la celda: C5.", ""),
                      ("Paso 2 · Absoluta", c("$E$1") + " queda igual.", "")],
            "ans": "a", "final": c("=C5*$E$1") + ".",
            "wrong": "b) mueve solo las filas. c) mueve también la referencia absoluta. d) no mueve nada.",
        },
    ],
    "trampas": [
        ("Leer / como división entera", c("/") + " siempre da float en Python 3: " + c("6 / 3") + " es 2.0. La división entera es " + c("//") + "."),
        ("Ignorar la sangría", "Un " + c("return") + " o un " + c("print") + " un nivel más afuera cambia por completo cuántas veces se ejecuta. Mira la columna en que empieza cada línea."),
        ("Confundir el primer error", "Los errores de sintaxis se detectan antes de ejecutar, aunque una línea anterior fuera a dividir por cero. Primero busca " + c("=") + " en lugar de " + c("==") + ", " + c("=>") + ", dos puntos faltantes o sangría mala."),
        ("range incluye el final", c("range(1, 4)") + " es 1, 2, 3. El último número nunca entra."),
        ("Copiar una lista con =", c("b = a") + " no copia: cualquier cambio en b se ve en a."),
        ("CONTAR frente a CONTARA y la columna de BUSCARV", "CONTAR solo cuenta números. En BUSCARV la columna se cuenta dentro del rango y el valor buscado debe estar en su primera columna."),
    ],
    "practica": [
        {"q": "Después de " + c("x = 7 / 7") + ", ¿de qué tipo es x?",
         "opts": [c("float"), c("int"), c("bool"), c("str")], "ans": "a",
         "fb": ["Correcta: / siempre devuelve float (1.0).", "Para obtener int se usa //.", "Solo las comparaciones dan bool.", "No hay comillas."]},
        {"q": "¿Qué imprime " + c("print(2 + 3 * 2 ** 2)") + "?",
         "opts": ["14", "100", "20", "38"], "ans": "a",
         "fb": ["Correcta: 2 ** 2 = 4, 3 · 4 = 12, 2 + 12 = 14.", "Evalúa de izquierda a derecha: (2 + 3) · 2 elevado a 2.", "Hace (2 + 3) · 2 ** 2.", "Calcula (3 · 2) ** 2 = 36 y después suma 2."]},
        {"q": "¿Qué imprime " + c("print(5 > 3 and not (2 == 2))") + "?",
         "opts": [c("False"), c("True"), c("None"), "Error de sintaxis"], "ans": "a",
         "fb": ["Correcta: True and not True es True and False.", "Olvida el not.", "Una expresión lógica da True o False.", "La sintaxis es correcta."]},
        {"q": "¿Qué imprime este código?" + code("""
n = 10
c = 0
while n > 1:
    n = n // 2
    c += 1
print(c)
"""),
         "opts": ["3", "4", "5", "Nunca termina"], "ans": "a",
         "fb": ["Correcta: n pasa por 5, 2 y 1.", "Cuenta una vuelta extra con n = 1, pero la condición es n > 1.", "Divide de a uno o cuenta mal.", "n baja en cada vuelta."]},
        {"q": "¿Qué pasa al ejecutar este programa?" + code("""
print(1 / 0)
if x = 3:
    print(x)
"""),
         "opts": ["SyntaxError en la línea 2, sin imprimir nada.", "ZeroDivisionError en la línea 1.", "NameError en la línea 2, porque x no está definida.", "Imprime infinito y después falla la línea 2."], "ans": "a",
         "fb": ["Correcta: Python revisa la sintaxis de todo el archivo antes de ejecutar.", "La línea 1 nunca llega a ejecutarse.", "Antes de buscar x, falla la sintaxis de = en el if.", "Python no imprime infinito al dividir por cero."]},
        {"q": "¿Qué imprime " + c('print(len("a,b,,c".split(",")))') + "?",
         "opts": ["4", "3", "5", "6"], "ans": "a",
         "fb": ["Correcta: queda ['a', 'b', '', 'c'], con un string vacío entre las dos comas.", "Olvida el string vacío.", "Cuenta las comas más uno de más.", "Es el largo del string original."]},
        {"q": "¿Qué lista produce " + c("[x * x for x in range(5) if x % 2 == 1]") + "?",
         "opts": ["[1, 9]", "[0, 4, 16]", "[1, 9, 25]", "[1, 3]"], "ans": "a",
         "fb": ["Correcta: los impares 1 y 3 al cuadrado.", "Son los pares.", "Incluye el 5, que range(5) no tiene.", "No los eleva al cuadrado."]},
        {"q": "¿Qué imprime este código?" + code("""
d = {"a": 1}
d["b"] = d.get("a", 0) + 5
print(d["b"])
"""),
         "opts": ["6", "5", "KeyError", "1"], "ans": "a",
         "fb": ["Correcta: d.get('a', 0) es 1 porque la clave existe.", "Usa el valor por defecto 0, que solo aplica si la clave no está.", "get nunca lanza KeyError; y 'b' se crea antes de leerla.", "Es d['a']."]},
        {"q": "El rango B1:B8 tiene 5 celdas con números, 2 con texto y 1 vacía. ¿Qué devuelve " + c("=CONTARA(B1:B8)") + "?",
         "opts": ["7", "5", "8", "2"], "ans": "a",
         "fb": ["Correcta: cuenta las no vacías.", "Es lo que devuelve CONTAR.", "La vacía no se cuenta.", "Son solo los textos."]},
        {"q": "¿Qué devuelve " + c('=IZQUIERDA("Santiago";3)&"-"&LARGO("Chile")') + "?",
         "opts": ["San-5", "ago-5", "San-Chile", "San5"], "ans": "a",
         "fb": ["Correcta: tres primeras letras, un guion y el largo de Chile.", "Eso sería DERECHA.", "LARGO devuelve un número.", "Falta el guion que se concatena."]},
    ],
    "formulas": [
        ("Python", [
            (c("/") + " · " + c("//") + " · " + c("%") + " · " + c("**"), "División (float) · división entera · resto · potencia", "Números"),
            (c("range(a, b, p)"), "De a hasta b − 1, de p en p; b − a vueltas si p = 1", "Enteros"),
            (c("s[a:b]") + " · " + c("s[-1]"), "Corte de a a b − 1 · último elemento", "Strings y listas"),
            (c("d.get(k, v)"), "Valor de k, o v si k no está", "Diccionarios"),
            (c("b = a[:]"), "Copia de una lista (" + c("b = a") + " es alias)", "Listas"),
            (c("x = Clase()"), "Crea una instancia y ejecuta __init__", "Clases"),
        ]),
        ("Hojas de cálculo", [
            (c("=SI(cond;a;b)"), "a si la condición se cumple, si no b", "Excel en español"),
            (c("=BUSCARV(v;rango;col;0)"), "Busca v en la primera columna del rango y devuelve la columna col", "Coincidencia exacta con 0"),
            (c("=CONTAR(r)") + " · " + c("=CONTARA(r)"), "Celdas con números · celdas no vacías", "Siempre"),
            (c("$E$1") + " · " + c("$E1") + " · " + c("E$1"), "Fija fila y columna · solo columna · solo fila", "Al copiar"),
        ]),
    ],
}
