"""Simulacro S5 · M3 Ingeniería 1. Fuente del fragmento unidades/s05-simulacro-m3-1.html.

32 preguntas propias: Economía 12, Computación 12 (8 de Python y 4 de hojas de cálculo), Ética 8.
El código de Python se ejecutó y los cálculos se verificaron con un script aparte antes de publicar.
"""
from html import escape


def Q(q, opts, ans, sol, sec):
    return {"q": q, "opts": opts, "ans": ans, "sol": sol, "sec": sec}


def code(src: str) -> str:
    """Code block; MathJax skips <code>, so $ is literal here."""
    return f'<code class="cb">{escape(src.strip(chr(10)))}</code>'


def c(src: str) -> str:
    return f"<code>{escape(src)}</code>"


ECONOMIA = [
    Q("Ana gana \\$800.000 al mes y deja su trabajo durante un año para estudiar un magíster cuyo arancel anual es \\$6.000.000. Sus gastos de comida y arriendo no cambian. ¿Cuál es el costo de oportunidad de estudiar ese año?",
      ["\\$6.000.000", "\\$9.600.000", "\\$15.600.000", "\\$18.000.000"], "c",
      "<p>Costo de oportunidad = lo que paga más lo que deja de ganar: $6{,}0 + 12 \\times 0{,}8 = 15{,}6$ millones. Comida y arriendo no cuentan porque los paga estudie o no.</p><p>a) olvida el sueldo que deja de ganar; b) olvida el arancel; d) suma además gastos que no cambian con la decisión.</p>",
      "u09-t1"),
    Q("Una empresa ya gastó \\$2 millones en un proyecto que no se puede recuperar. Terminarlo cuesta \\$3 millones más y generaría ingresos por \\$4 millones; abandonarlo no genera ingresos. ¿Qué conviene?",
      ["Abandonarlo, porque el costo total (\\$5 millones) supera los ingresos.", "Abandonarlo, porque ya perdió \\$2 millones.", "Da lo mismo: en ambos casos pierde \\$2 millones.", "Terminarlo, porque los ingresos que faltan superan el costo que falta."], "d",
      "<p>Los \\$2 millones son un costo hundido: se pagaron con cualquier decisión. En el margen, terminar cuesta 3 y da 4: gana 1 más que abandonar (resultado total −1 contra −2).</p><p>a) y b) cuentan el costo hundido; c) calcula mal el caso de terminar.</p>",
      "u09-t1"),
    Q("La demanda de un bien es $Q_d = 100 - 2P$ y la oferta es $Q_s = 20 + 2P$. ¿Cuál es el equilibrio?",
      ["$P = 20$, $Q = 60$", "$P = 30$, $Q = 40$", "$P = 40$, $Q = 20$", "$P = 60$, $Q = 20$"], "a",
      "<p>$100 - 2P = 20 + 2P \\Rightarrow 4P = 80 \\Rightarrow P = 20$ y $Q = 100 - 40 = 60$. Comprobación con la oferta: $20 + 40 = 60$.</p><p>b) resuelve $100 - 2P = 2P + 20$ con un signo cambiado; c) y d) confunden precio y cantidad.</p>",
      "u09-t2"),
    Q("En el mercado anterior ($Q_d = 100 - 2P$, $Q_s = 20 + 2P$) se cobra a los vendedores un impuesto de \\$10 por unidad. ¿Qué precio pagan ahora los consumidores?",
      ["\\$15", "\\$20", "\\$25", "\\$30"], "c",
      "<p>Los vendedores reciben $P - 10$: $Q_s = 20 + 2(P - 10) = 2P$. Igualando con la demanda: $100 - 2P = 2P \\Rightarrow P = 25$. Los vendedores reciben 15 y se transan 50 unidades. El impuesto se reparte por mitades porque las pendientes son iguales.</p><p>a) es lo que reciben los vendedores; d) supone que todo el impuesto lo pagan los consumidores; b) es el precio sin impuesto.</p>",
      "u09-t4"),
    Q("En la situación de la pregunta anterior (impuesto de \\$10, la cantidad baja de 60 a 50 unidades), ¿cuál es la pérdida de eficiencia (pérdida social) del impuesto?",
      ["\\$50", "\\$100", "\\$500", "\\$600"], "a",
      "<p>Triángulo de pérdida social: $\\tfrac12 \\times \\text{impuesto} \\times \\Delta Q = \\tfrac12 \\times 10 \\times 10 = 50$.</p><p>b) olvida el ½; c) es la recaudación ($10 \\times 50$); d) multiplica el impuesto por la cantidad sin impuesto.</p>",
      "u09-t4"),
    Q("Con la demanda $Q_d = 100 - 2P$ y el equilibrio sin impuesto ($P = 20$, $Q = 60$), ¿cuánto vale el excedente del consumidor?",
      ["\\$600", "\\$900", "\\$1200", "\\$1800"], "b",
      "<p>La demanda corta el eje del precio en $P = 50$ (donde $Q_d = 0$). Excedente: $\\tfrac12 \\times (50 - 20) \\times 60 = 900$.</p><p>d) olvida el ½; c) usa el precio máximo como 60; a) usa como altura el precio de equilibrio.</p>",
      "u09-t4"),
    Q("Un cine sube el precio de la entrada un 10 % y el número de entradas vendidas cae un 25 %. ¿Qué se puede concluir?",
      ["La demanda es inelástica y el ingreso total sube.", "La demanda es elástica y el ingreso total sube.", "La demanda tiene elasticidad unitaria y el ingreso no cambia.", "La demanda es elástica y el ingreso total baja."], "d",
      "<p>Elasticidad: $-25\\,\\%/10\\,\\% = -2{,}5$, mayor que 1 en valor absoluto: demanda elástica. El ingreso cambia en el factor $1{,}10 \\times 0{,}75 = 0{,}825$: baja un 17,5 %.</p><p>a) invierte la clasificación; b) olvida que con demanda elástica subir el precio baja el ingreso.</p>",
      "u09-t3"),
    Q("Con la demanda $Q_d = 100 - 2P$, ¿cuál es la elasticidad precio de la demanda en el punto $P = 20$?",
      ["−0,67", "−1,5", "−2", "−40"], "a",
      "<p>$\\varepsilon = \\dfrac{dQ}{dP}\\cdot\\dfrac{P}{Q} = -2 \\times \\dfrac{20}{60} = -0{,}67$. Es inelástica en ese punto.</p><p>c) es solo la pendiente; b) invierte la fórmula, $(dP/dQ)(Q/P) = -0{,}5 \\times 3$; d) olvida dividir por $Q$.</p>",
      "u09-t3"),
    Q("Un monopolista enfrenta la demanda $P = 100 - Q$ y tiene costo marginal constante igual a 20. ¿Qué precio cobra para maximizar su utilidad?",
      ["\\$20", "\\$40", "\\$60", "\\$80"], "c",
      "<p>Ingreso marginal: $IMg = 100 - 2Q$. Iguala $IMg = CMg$: $100 - 2Q = 20 \\Rightarrow Q = 40$. El precio sale de la demanda: $P = 100 - 40 = 60$.</p><p>b) es la cantidad; a) es el precio de competencia perfecta ($P = CMg$); d) resta el costo marginal al intercepto de la demanda.</p>",
      "u09-t5"),
    Q("Un proyecto requiere invertir \\$1000 hoy y entrega \\$600 al final de cada uno de los próximos 2 años. Con tasa de descuento de 10 % anual, ¿cuál es su VAN?",
      ["−\\$91", "\\$41", "\\$91", "\\$200"], "b",
      "<p>$VAN = -1000 + \\dfrac{600}{1{,}1} + \\dfrac{600}{1{,}1^2} = -1000 + 545{,}5 + 495{,}9 = 41{,}3$. Con la Casio, o con el factor $P/A$ de la p. 230 del FE Handbook: $600 \\times 1{,}7355 - 1000$.</p><p>d) no descuenta; c) descuenta los 1200 como un solo flujo en el año 1; a) cambia el signo de ese error.</p>",
      "u09-t6"),
    Q("Un bono paga \\$50.000 al final de cada año, para siempre, y el pago crece 3 % al año. Con tasa de descuento de 8 %, ¿cuánto vale hoy?",
      ["\\$454.545", "\\$625.000", "\\$1.000.000", "\\$1.666.667"], "c",
      "<p>Perpetuidad creciente: $VP = \\dfrac{C_1}{r - g} = \\dfrac{50.000}{0{,}08 - 0{,}03} = 1.000.000$.</p><p>b) ignora el crecimiento ($50.000/0{,}08$); a) divide por $r + g$; d) divide por $g$.</p>",
      "u09-t6"),
    Q("Un depósito ofrece una tasa nominal de 12 % anual y se espera una inflación de 4 % anual. ¿Cuál es la tasa real?",
      ["3,0 %", "7,7 %", "8,0 %", "16,5 %"], "b",
      "<p>Relación de Fisher, la misma del FE Handbook (p. 231, $d = i + f + i f$): $1 + 0{,}12 = (1 + i)(1{,}04) \\Rightarrow i = 1{,}12/1{,}04 - 1 = 7{,}7\\,\\%$.</p><p>c) es la resta aproximada, que ignora el término cruzado; d) suma en vez de despejar; a) divide 12 por 4.</p>",
      "u09-t6"),
]

COMPUTACION = [
    Q("¿Qué imprime " + c("print(7 // 2 + 7 % 2 * 2 ** 2)") + "?",
      ["5", "7", "11", "19"], "b",
      "<p>Orden: primero " + c("**") + " (" + c("2 ** 2 = 4") + "), luego " + c("//") + ", " + c("%") + " y " + c("*") + " de izquierda a derecha (" + c("7 // 2 = 3") + ", " + c("7 % 2 = 1") + ", " + c("1 * 4 = 4") + "), y al final la suma: 3 + 4 = 7.</p><p>c) suma antes de multiplicar; a) usa " + c("2 * 2") + " como 2; d) evalúa todo de izquierda a derecha.</p>",
      "u10-t1"),
    Q("¿Qué valor queda en " + c("x") + " después de " + c('x = "3" * 2 + "1"') + "?",
      ["El entero 7", "El string \"7\"", "Se produce un TypeError", "El string \"331\""], "d",
      "<p>Con strings, " + c("*") + " repite y " + c("+") + " concatena: " + c('"3" * 2') + " es " + c('"33"') + " y al sumar " + c('"1"') + " queda " + c('"331"') + ".</p><p>c) daría error solo si se sumara un string con un entero; a) y b) tratan el texto como número.</p>",
      "u10-t1"),
    Q("¿Qué imprime el siguiente código?" + code("""
s = 0
for i in range(1, 10, 3):
    s += i
print(s)
"""),
      ["12", "18", "22", "45"], "a",
      "<p>" + c("range(1, 10, 3)") + " entrega 1, 4 y 7 (el 10 no se incluye). Suma: 12.</p><p>c) incluye el 10; d) suma todos los enteros del 1 al 9; b) parte en 0 (0 + 3 + 6 + 9).</p>",
      "u10-t2"),
    Q("¿Qué imprime el siguiente código?" + code("""
n = 20
c = 0
while n > 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    c += 1
print(c)
"""),
      ["5", "6", "7", "8"], "c",
      "<p>Secuencia: 20, 10, 5, 16, 8, 4, 2, 1. Son 7 pasos hasta llegar a 1, y el ciclo termina porque la condición pide $n &gt; 1$.</p><p>d) cuenta también el valor inicial; b) se detiene en 2; a) olvida el paso por 16.</p>",
      "u10-t2"),
    Q("¿Qué imprime el siguiente código?" + code("""
a = [1, 2, 3]
b = a
b.append(4)
c = a[:]
c.append(5)
print(len(a), len(b), len(c))
"""),
      ["4 4 5", "3 4 5", "4 4 4", "3 4 4"], "a",
      "<p>" + c("b = a") + " no copia: " + c("a") + " y " + c("b") + " son la misma lista, que queda con 4 elementos. " + c("a[:]") + " sí crea una copia, así que " + c("c") + " llega a 5 sin cambiar " + c("a") + ".</p><p>b) supone que " + c("b = a") + " copia; c) supone que " + c("a[:]") + " no copia y además olvida el append.</p>",
      "u10-t3"),
    Q("¿Qué imprime el siguiente código?" + code("""
conteo = {}
for letra in "banana":
    conteo[letra] = conteo.get(letra, 0) + 1
print(conteo["a"] * 10 + conteo["n"])
"""),
      ["5", "23", "31", "32"], "d",
      "<p>El diccionario queda " + c("{'b': 1, 'a': 3, 'n': 2}") + ". Entonces $3 \\times 10 + 2 = 32$.</p><p>b) intercambia los conteos de a y n; c) cuenta la b en lugar de la n; a) suma 3 + 2.</p>",
      "u10-t3"),
    Q("¿Qué imprime el siguiente código?" + code("""
def f(n):
    if n <= 1:
        return 1
    return n * f(n - 2)

print(f(7))
"""),
      ["105", "5040", "945", "15"], "a",
      "<p>$f(7) = 7 \\cdot f(5) = 7 \\cdot 5 \\cdot f(3) = 7 \\cdot 5 \\cdot 3 \\cdot f(1) = 105$. Es el doble factorial de 7.</p><p>b) es $7!$, como si bajara de a 1; c) es $9 \\cdot 7 \\cdot 5 \\cdot 3$; d) suma en vez de multiplicar (7 + 5 + 3).</p>",
      "u10-t4"),
    Q("¿Qué imprime el siguiente código?" + code("""
class Cuenta:
    def __init__(self, saldo):
        self.saldo = saldo

    def retirar(self, monto):
        if monto > self.saldo:
            raise ValueError("sin fondos")
        self.saldo -= monto

c = Cuenta(100)
try:
    c.retirar(30)
    c.retirar(80)
except ValueError:
    c.saldo += 5
print(c.saldo)
"""),
      ["−10", "70", "75", "105"], "c",
      "<p>El primer retiro deja el saldo en 70. El segundo pide 80 &gt; 70 y lanza " + c("ValueError") + " antes de descontar, así que el saldo sigue en 70. El " + c("except") + " suma 5: imprime 75.</p><p>a) descuenta los 80 a pesar del error; b) olvida el bloque " + c("except") + "; d) supone que el error ocurre en el primer retiro.</p>",
      "u10-t4"),
    Q("En una hoja de cálculo, la celda C2 contiene " + c("=A2*$B$1") + ". Se copia C2 y se pega en D3. ¿Qué fórmula queda en D3?",
      [c("=A2*$B$1"), c("=B3*$B$1"), c("=B3*$C$2"), c("=A3*$B$1")], "b",
      "<p>Al copiar una columna a la derecha y una fila hacia abajo, las referencias relativas se desplazan igual: " + c("A2") + " pasa a " + c("B3") + ". La referencia " + c("$B$1") + " es absoluta y no cambia.</p><p>c) desplaza también la absoluta; d) mueve solo la fila; a) no mueve nada.</p>",
      "u10-t5"),
    Q("En una hoja, el rango A1:A5 contiene Norte, Sur, Norte, Este, Norte, y el rango B1:B5 contiene 10, 20, 30, 40, 50. ¿Qué entrega " + c('=SUMAR.SI(A1:A5;"Norte";B1:B5)') + " (SUMIF en inglés)?",
      ["3", "30", "90", "150"], "c",
      "<p>Suma los valores de B en las filas donde A dice Norte: filas 1, 3 y 5, es decir 10 + 30 + 50 = 90.</p><p>a) cuenta las filas (eso hace " + c("CONTAR.SI") + "); d) suma todo B; b) entrega el promedio.</p>",
      "u10-t5"),
    Q("Las celdas A2:C5 tienen una tabla con código, producto y precio: (101, Tornillo, 50), (102, Tuerca, 30), (103, Perno, 80), (104, Arandela, 10). ¿Qué entrega " + c("=BUSCARV(103;A2:C5;3;FALSO)") + "?",
      ["Perno", "80", "10", "103"], "b",
      "<p>Busca 103 en la primera columna del rango (coincidencia exacta por " + c("FALSO") + ") y devuelve la columna 3 de esa fila: el precio, 80.</p><p>a) es la columna 2; c) toma la última fila; d) devuelve la columna 1.</p>",
      "u10-t5"),
    Q("La celda B2 vale 3,7. ¿Qué entrega " + c('=SI(B2>=4;"Aprobado";SI(B2>=3,5;"Examen";"Reprobado"))') + "?",
      ["Aprobado", "Examen", "Reprobado", "Un error, porque hay dos SI"], "b",
      "<p>3,7 no cumple $\\ge 4$, así que se evalúa el segundo " + c("SI") + ": 3,7 sí cumple $\\ge 3{,}5$ y entrega Examen.</p><p>a) redondea 3,7 a 4; c) se queda con el último valor; d) los " + c("SI") + " anidados son válidos.</p>",
      "u10-t5"),
]

ETICA = [
    Q("Un ingeniero afirma: «Aceptar regalos de proveedores es correcto aquí, porque en este país todos lo hacen; lo que está bien depende de lo que acepta cada sociedad». ¿Qué posición expresa?",
      ["Utilitarismo", "Ética de la virtud", "Deontología kantiana", "Relativismo cultural"], "d",
      "<p>Hacer depender lo correcto de lo que acepta cada sociedad es relativismo cultural. Su problema: no permite criticar prácticas aceptadas (como el soborno) ni hablar de progreso moral.</p><p>a) juzgaría por las consecuencias para todos; b) por el carácter; c) por un deber universal.</p>",
      "u11-t1"),
    Q("Según Aristóteles, la valentía es:",
      ["No sentir miedo nunca.", "Obedecer la ley aunque sea peligroso.", "La acción que produce más felicidad para el mayor número.", "El término medio entre la cobardía y la temeridad, elegido con prudencia."], "d",
      "<p>Para Aristóteles la virtud es un hábito que se adquiere practicando y consiste en un término medio entre dos vicios, uno por defecto (cobardía) y otro por exceso (temeridad), fijado por la prudencia.</p><p>a) describe la temeridad o la insensibilidad; b) confunde virtud con obediencia; c) es el criterio utilitarista.</p>",
      "u11-t2"),
    Q("Una ingeniera podría cerrar un contrato más rápido si le dice al cliente que una prueba se hizo cuando no se hizo. Lo rechaza pensando: «si todos mintieran cuando les conviene, nadie podría confiar en un informe». ¿Qué criterio ético usa?",
      ["El imperativo categórico de Kant (universalizar la máxima)", "El cálculo utilitarista de consecuencias", "El velo de ignorancia de Rawls", "El relativismo cultural"], "a",
      "<p>Probar si la máxima de la acción se puede querer como ley universal es la primera formulación del imperativo categórico. Una mentira universalizada destruye la confianza que la hace posible, así que el deber es no mentir.</p><p>b) miraría el balance de beneficios; c) es un método para elegir principios de justicia; d) dependería de la costumbre.</p>",
      "u11-t3"),
    Q("Para elegir el trazado de una carretera, un equipo compara las alternativas sumando los beneficios y los daños para todas las personas afectadas, y elige la de mayor bienestar total. ¿Qué enfoque aplica?",
      ["Ética de la virtud", "Deontología kantiana", "Utilitarismo", "Teoría de la justicia de Rawls"], "c",
      "<p>Elegir la acción que produce el mayor bienestar total para el conjunto de afectados es el criterio utilitarista (Bentham, Mill). Su crítica clásica: puede justificar cargar un daño grande sobre unos pocos si el total mejora.</p><p>d) pondría primero a los menos aventajados; b) se fijaría en deberes y en no tratar a nadie solo como medio.</p>",
      "u11-t3"),
    Q("Según el principio de la diferencia de John Rawls, una desigualdad económica es aceptable si:",
      ["Beneficia a los miembros menos aventajados de la sociedad.", "Es el resultado de un mercado libre.", "Aumenta el bienestar total, aunque empeore a algunos.", "La aprueba la mayoría de los votantes."], "a",
      "<p>Detrás del velo de ignorancia, Rawls deduce que las desigualdades solo son justas si mejoran la situación de los menos aventajados (y si los cargos están abiertos a todos con igualdad de oportunidades).</p><p>c) es utilitarismo; b) y d) no son criterios de Rawls.</p>",
      "u11-t3"),
    Q("Una empresa evalúa liberar un organismo modificado cuyos efectos en el ecosistema a largo plazo son inciertos y podrían ser irreversibles. Según Hans Jonas, ¿cómo debería decidir?",
      ["Seguir adelante mientras no se haya demostrado un daño.", "Decidir solo según la rentabilidad, porque el futuro no se puede prever.", "Dejar la decisión a los consumidores.", "Dar más peso al pronóstico de daño grave que al optimista y actuar con precaución."], "d",
      "<p>Jonas pide una ética de la responsabilidad hacia las generaciones futuras: ante efectos de gran alcance e inciertos, la «heurística del temor» da prioridad al pronóstico malo. Es la base del principio de precaución.</p><p>a) invierte la carga de la prueba; b) y c) ignoran la responsabilidad por efectos que no se pueden revertir.</p>",
      "u11-t4"),
    Q("Un ingeniero integra la comisión que evalúa las ofertas de una licitación. Una de las empresas que postulan es de su hermano. Según el Código de Ética del Colegio de Ingenieros, lo que corresponde es:",
      ["Evaluar con especial cuidado para no favorecerlo.", "Evaluar normalmente, porque la empresa es de su hermano y no suya.", "Avisarle a su hermano para que mejore la oferta.", "Declarar el conflicto de interés a tiempo y apartarse de la evaluación de esa oferta."], "d",
      "<p>El código pide evitar los conflictos de interés o declararlos oportunamente, y mantener independencia de criterio. Aunque crea que puede ser imparcial, debe informarlo y no participar en esa evaluación.</p><p>a) y b) ocultan el conflicto; c) además rompe la confidencialidad y la competencia leal.</p>",
      "u11-t5"),
    Q("Durante una inspección, una ingeniera detecta una falla en una estructura que pone en riesgo a sus usuarios. El cliente le pide que no lo incluya en el informe para no retrasar la entrega. Según el Código de Ética, ¿qué es INCORRECTO?",
      ["Informar el riesgo al cliente y advertirle de las consecuencias de ignorarlo.", "Incluir la falla en el informe, que debe ser objetivo y veraz.", "Omitir la falla por lealtad y confidencialidad con el cliente.", "Negarse a firmar un informe que no refleje lo observado."], "c",
      "<p>La lealtad y la confidencialidad con el mandante tienen un límite: no pueden ir contra la seguridad de las personas ni contra la veracidad del informe. Omitir la falla es lo incorrecto.</p><p>a), b) y d) son deberes que el código pide: advertir riesgos, informar con veracidad y responder por lo que se firma.</p>",
      "u11-t5"),
]

SIM = {
    "id": "s05",
    "num": "S5",
    "title": "Simulacro M3 Ingeniería 1",
    "file": "s05-simulacro-m3-1.html",
    "module": 3,
    "intro": "<p>Según el plan de estudio, este simulacro va en la <b>semana 7</b> (15 al 21 de febrero), después de las tres unidades de M3. Es el módulo con menos tiempo por pregunta (3 minutos y 36 segundos): no ejecutes el código en tu cabeza línea por línea si puedes reconocer el patrón, y deja las de VAN para el final si te atrasas.</p>",
    "ramos": [
        {"name": "Economía", "unit": "u09", "count": 12, "temas": "Costo de oportunidad y hundido, equilibrio, impuestos y pérdida social, excedente, elasticidad, monopolio, VAN, perpetuidades, inflación", "questions": ECONOMIA},
        {"name": "Computación", "unit": "u10", "count": 12, "temas": "Python (operadores, strings, ciclos, listas, diccionarios, recursión, clases y excepciones) y hojas de cálculo (referencias, SUMAR.SI, BUSCARV, SI anidado)", "questions": COMPUTACION},
        {"name": "Ética", "unit": "u11", "count": 8, "temas": "Relativismo, Aristóteles, Kant, utilitarismo, Rawls, Jonas, Código de Ética del Colegio de Ingenieros", "questions": ETICA},
    ],
}
