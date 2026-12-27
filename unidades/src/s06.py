"""Simulacro S6 · M3 Ingeniería 2. Fuente del fragmento unidades/s06-simulacro-m3-2.html.

32 preguntas propias, distintas de las del S5: Economía 12, Computación 12 (8 de Python y 4 de hojas de cálculo), Ética 8.
El código de Python se ejecutó y los cálculos se verificaron con un script aparte antes de publicar.
"""
from html import escape


def Q(q, opts, ans, sol, sec):
    return {"q": q, "opts": opts, "ans": ans, "sol": sol, "sec": sec}


def code(src: str) -> str:
    return f'<code class="cb">{escape(src.strip(chr(10)))}</code>'


def c(src: str) -> str:
    return f"<code>{escape(src)}</code>"


ECONOMIA = [
    Q("Un país puede producir, con todos sus recursos, 100 toneladas de trigo o 50 autos (la frontera de posibilidades es una recta). ¿Cuál es el costo de oportunidad de producir un auto?",
      ["0,5 toneladas de trigo", "100 toneladas de trigo", "50 toneladas de trigo", "2 toneladas de trigo"], "d",
      "<p>Producir los 50 autos cuesta las 100 toneladas de trigo que se dejan de producir: cada auto cuesta $100/50 = 2$ toneladas.</p><p>a) es el costo de una tonelada de trigo medido en autos; c) y b) confunden el total con el costo por unidad.</p>",
      "u09-t1"),
    Q("Una empresa vende cada unidad a \\$25. Producir una unidad adicional le cuesta \\$30, aunque su costo medio es \\$20. ¿Le conviene producir esa unidad adicional?",
      ["Sí, porque el precio supera el costo medio.", "Sí, porque así reparte mejor sus costos fijos.", "No, porque el costo marginal supera el precio.", "Da lo mismo, porque gana en promedio."], "c",
      "<p>La decisión se toma en el margen: la unidad adicional aporta \\$25 y cuesta \\$30, así que reduce la utilidad en \\$5. El costo medio no sirve para decidir una unidad más.</p><p>a) y d) usan el costo medio; b) los costos fijos ya están pagados y no cambian con esa unidad.</p>",
      "u09-t1"),
    Q("Los ingresos de los consumidores aumentan y el bien es normal. Si la oferta no cambia, ¿qué ocurre en el mercado?",
      ["Sube el precio y baja la cantidad.", "Baja el precio y sube la cantidad.", "Sube el precio y sube la cantidad.", "La demanda se mueve a lo largo de la curva y el precio no cambia."], "c",
      "<p>En un bien normal, más ingreso desplaza la demanda hacia la derecha. Con la oferta fija, el nuevo equilibrio tiene mayor precio y mayor cantidad.</p><p>a) correspondería a una caída de la oferta; b) a un aumento de la oferta; d) confunde desplazar la curva con moverse sobre ella, que ocurre solo cuando cambia el precio del propio bien.</p>",
      "u09-t2"),
    Q("En un mercado con demanda $Q_d = 100 - 2P$ y oferta $Q_s = 20 + 2P$ (equilibrio en $P = 20$), la autoridad fija un precio máximo de \\$15. ¿Qué ocurre?",
      ["Un exceso de oferta de 20 unidades", "Nada, porque el precio máximo no es obligatorio", "Un exceso de demanda de 10 unidades", "Un exceso de demanda de 20 unidades"], "d",
      "<p>A \\$15: $Q_d = 70$ y $Q_s = 50$. Se demanda más de lo que se ofrece: escasez (exceso de demanda) de 20 unidades. El precio máximo sí afecta porque está bajo el de equilibrio.</p><p>a) invierte las curvas; c) compara con la cantidad de equilibrio (60); b) solo sería así si el máximo estuviera sobre \\$20.</p>",
      "u09-t2"),
    Q("En un mercado con demanda $Q_d = 90 - 3P$ y oferta $Q_s = 3P - 30$, el equilibrio es $P = 20$, $Q = 30$. ¿Cuánto vale el excedente del productor?",
      ["\\$150", "\\$300", "\\$600", "\\$900"], "a",
      "<p>La oferta corta el eje del precio en $P = 10$ (donde $Q_s = 0$). Excedente del productor: $\\tfrac12 (20 - 10)(30) = 150$.</p><p>b) olvida el ½; c) es el ingreso total, $20 \\times 30$; d) multiplica la cantidad por el precio en que la demanda corta el eje (30).</p>",
      "u09-t4"),
    Q("El precio del café sube un 10 % y la cantidad demandada de té aumenta un 5 %. ¿Qué indica esto?",
      ["Elasticidad cruzada de +0,5: son sustitutos.", "Elasticidad cruzada de −0,5: son complementos.", "Elasticidad cruzada de +2: son sustitutos.", "Elasticidad precio del té de 0,5: es inelástico."], "a",
      "<p>Elasticidad cruzada $= \\%\\Delta Q_{té}/\\%\\Delta P_{café} = 5/10 = +0{,}5$. Positiva: cuando uno se encarece se compra más del otro, son sustitutos.</p><p>b) tiene el signo equivocado; c) invierte el cociente; d) confunde la elasticidad cruzada con la del propio precio.</p>",
      "u09-t3"),
    Q("La demanda por un medicamento tiene elasticidad precio de −0,4. Si el laboratorio sube el precio, ¿qué pasa con su ingreso total?",
      ["Sube, porque la demanda es inelástica.", "Baja, porque la demanda es inelástica.", "Baja, porque se venden menos unidades.", "No cambia."], "a",
      "<p>Con $|\\varepsilon| &lt; 1$ la cantidad cae proporcionalmente menos de lo que sube el precio: el ingreso $P \\cdot Q$ aumenta.</p><p>b) aplica la regla de la demanda elástica; c) mira solo la cantidad; d) sería con elasticidad unitaria.</p>",
      "u09-t3"),
    Q("Un monopolista enfrenta la demanda $P = 100 - Q$ y tiene costo marginal constante 20, así que produce $Q = 40$ a $P = 60$. ¿Cuál es la pérdida social respecto de la competencia perfecta?",
      ["\\$400", "\\$800", "\\$1600", "\\$3200"], "b",
      "<p>En competencia $P = CMg = 20$ y $Q = 80$. El triángulo de pérdida social va de $Q = 40$ a $Q = 80$ con altura $60 - 20 = 40$: $\\tfrac12 \\times 40 \\times 40 = 800$.</p><p>c) olvida el ½; a) usa la mitad de la base; d) usa el rectángulo con base 80.</p>",
      "u09-t5"),
    Q("¿Cuál afirmación sobre un monopolio que maximiza utilidades es correcta?",
      ["Produce donde el precio es igual al costo marginal.", "Produce más que un mercado competitivo con los mismos costos.", "Cobra el precio más alto que acepte cualquier consumidor.", "Produce donde el ingreso marginal es igual al costo marginal y cobra un precio mayor que el costo marginal."], "d",
      "<p>Maximiza utilidad donde $IMg = CMg$ y cobra lo que indica la demanda para esa cantidad, que está sobre el costo marginal porque $IMg &lt; P$. Por eso produce menos que la competencia.</p><p>a) es la regla de competencia perfecta; c) no maximiza utilidad porque casi no vendería; b) es al revés.</p>",
      "u09-t5"),
    Q("¿Cuál es el valor presente de 5 pagos anuales de \\$1000, el primero dentro de un año, con tasa de 10 % anual?",
      ["\\$3105", "\\$3791", "\\$4545", "\\$5000"], "b",
      "<p>Anualidad: $P = A\\dfrac{1 - (1 + i)^{-n}}{i} = 1000 \\times 3{,}7908 = 3791$. Es el factor $P/A$ de la p. 230 del FE Handbook.</p><p>d) no descuenta; c) descuenta todo un solo año ($5000/1{,}1$); a) descuenta los \\$5000 como un pago único en el año 5.</p>",
      "u09-t6"),
    Q("Un proyecto requiere invertir \\$1000 hoy y entrega un solo pago de \\$1210 dentro de 2 años. ¿Cuál es su TIR?",
      ["5,0 %", "10 %", "10,5 %", "21 %"], "b",
      "<p>La TIR hace VAN = 0: $1000 = 1210/(1 + r)^2 \\Rightarrow (1 + r)^2 = 1{,}21 \\Rightarrow r = 10\\,\\%$.</p><p>d) es la ganancia total sin anualizar; c) divide el 21 % por 2, ignorando el interés compuesto; a) divide por 4.</p>",
      "u09-t6"),
    Q("Un crédito cobra 12 % anual capitalizable mensualmente. ¿Cuál es la tasa efectiva anual?",
      ["1,0 %", "11,4 %", "12,0 %", "12,7 %"], "d",
      "<p>Tasa mensual: $12/12 = 1\\,\\%$. Efectiva anual: $(1{,}01)^{12} - 1 = 12{,}68\\,\\%$ (FE Handbook, p. 230, tasa efectiva).</p><p>c) ignora la capitalización; a) es la tasa mensual; b) convierte en el sentido contrario, como si 12 % fuera la tasa efectiva.</p>",
      "u09-t6"),
]

COMPUTACION = [
    Q("¿Qué imprime " + c("print(3 > 2 and not (5 < 4) or 1 / 0 > 0)") + "?",
      ["True", "False", "Se produce ZeroDivisionError", "None"], "a",
      "<p>" + c("and") + " se evalúa antes que " + c("or") + ": " + c("3 > 2 and not False") + " es " + c("True") + ". Como " + c("or") + " ya tiene un " + c("True") + " a la izquierda, no evalúa la derecha (cortocircuito) y nunca divide por cero.</p><p>c) evalúa todo; b) agrupa mal el " + c("not") + ".</p>",
      "u10-t1"),
    Q("Con " + c('s = "ingenieria"') + ", ¿qué imprime " + c("print(s[2:6], s[-3:])") + "?",
      ["genie ria", "geni eria", "ngen ria", "geni ria"], "d",
      "<p>Los índices parten en 0: " + c("s[2:6]") + " toma las posiciones 2 a 5, " + c('"geni"') + " (el 6 no se incluye). " + c("s[-3:]") + " son los 3 últimos caracteres, " + c('"ria"') + ".</p><p>a) incluye el índice 6; c) parte en 1; b) toma los 4 últimos.</p>",
      "u10-t3"),
    Q("¿Qué imprime " + c("print(sum([x ** 2 for x in range(6) if x % 2 == 1]))") + "?",
      ["9", "35", "55", "84"], "b",
      "<p>" + c("range(6)") + " va de 0 a 5; los impares son 1, 3 y 5. Sus cuadrados suman $1 + 9 + 25 = 35$.</p><p>c) suma los cuadrados de 0 a 5; d) incluye el 7; a) solo toma el 3.</p>",
      "u10-t3"),
    Q("¿Qué imprime el siguiente código?" + code("""
c = 0
for i in range(4):
    for j in range(i):
        c += 1
print(c)
"""),
      ["4", "10", "6", "16"], "c",
      "<p>El ciclo interno corre $i$ veces: $0 + 1 + 2 + 3 = 6$.</p><p>d) supone que ambos ciclos corren 4 veces; b) usa $i + 1$ vueltas (1 + 2 + 3 + 4); a) cuenta solo el ciclo externo.</p>",
      "u10-t2"),
    Q("¿Qué imprime el siguiente código?" + code("""
x = 5

def f(x):
    x = x + 1
    return x

y = f(x)
print(x, y)
"""),
      ["5 6", "6 6", "6 5", "5 5"], "a",
      "<p>El " + c("x") + " dentro de " + c("f") + " es el parámetro, una variable local: cambiarlo no modifica el " + c("x") + " global, que sigue en 5. La función devuelve 6.</p><p>b) cree que la función cambia la variable global.</p>",
      "u10-t3"),
    Q("¿Qué imprime " + c('print("-".join("  Hola Mundo ".strip().lower().split()))') + "?",
      ["hola-mundo", "Hola-Mundo", "-hola-mundo-", "h-o-l-a-m-u-n-d-o"], "a",
      "<p>" + c("strip()") + " quita los espacios de los extremos, " + c("lower()") + " pasa a minúsculas y " + c("split()") + " separa en " + c("['hola', 'mundo']") + ". " + c("join") + " las une con guion.</p><p>b) olvida " + c("lower()") + "; c) olvida " + c("strip()") + " (aunque " + c("split()") + " sin argumentos también descarta esos espacios); d) une letra por letra.</p>",
      "u10-t3"),
    Q("¿Qué imprime el siguiente código?" + code("""
notas = {"ana": 6.5, "luis": 3.8, "eva": 5.0}
aprobados = [n for n, v in notas.items() if v >= 4]
print(len(aprobados))
"""),
      ["1", "Se produce un error", "3", "2"], "d",
      "<p>" + c("items()") + " entrega pares (nombre, nota). Cumplen " + c("v >= 4") + " ana y eva: la lista tiene 2 nombres.</p><p>c) cuenta todo el diccionario; b) un diccionario sí se puede recorrer con " + c("items()") + ".</p>",
      "u10-t3"),
    Q("¿Qué imprime el siguiente código?" + code("""
def g(n):
    if n == 0:
        return 0
    return n % 10 + g(n // 10)

print(g(2026))
"""),
      ["4", "10", "2026", "6"], "b",
      "<p>" + c("n % 10") + " es el último dígito y " + c("n // 10") + " quita ese dígito: la función suma los dígitos, $6 + 2 + 0 + 2 = 10$.</p><p>d) es solo el último dígito; a) cuenta los dígitos; c) cree que la función reconstruye el número.</p>",
      "u10-t4"),
    Q("En una hoja de cálculo, la celda B2 contiene " + c("=$A2*B$1") + ". Se copia B2 y se pega en C3. ¿Qué fórmula queda en C3?",
      [c("=$A2*B$1"), c("=$A3*C$1"), c("=$B3*C$2"), c("=$A3*C$2")], "b",
      "<p>El signo " + c("$") + " fija lo que está justo después. En " + c("$A2") + " la columna A queda fija y la fila baja a 3. En " + c("B$1") + " la fila 1 queda fija y la columna avanza a C.</p><p>c) mueve lo que está fijado; d) mueve la fila fijada; a) no mueve nada.</p>",
      "u10-t5"),
    Q("El rango B2:B7 contiene 3,5; 4,0; 5,2; 6,1; 3,9; 4,5. ¿Qué entrega " + c('=CONTAR.SI(B2:B7;">=4")') + "?",
      ["2", "3", "4", "19,8"], "c",
      "<p>Cuenta las celdas que cumplen la condición: 4,0; 5,2; 6,1 y 4,5. Son 4 (el 4,0 entra porque la condición es mayor o igual).</p><p>b) excluye el 4,0; d) suma esos valores (eso hace " + c("SUMAR.SI") + "); a) cuenta solo los mayores que 5.</p>",
      "u10-t5"),
    Q("A1 vale 4, A2 vale 6, A3 está vacía y A4 vale 0. ¿Qué entrega " + c("=PROMEDIO(A1:A4)") + "?",
      ["2,5", "3,33", "5", "Error"], "b",
      "<p>" + c("PROMEDIO") + " ignora las celdas vacías pero sí cuenta los ceros: $(4 + 6 + 0)/3 = 3{,}33$.</p><p>a) cuenta la celda vacía como 0; c) ignora también el 0; d) una celda vacía no produce error.</p>",
      "u10-t5"),
    Q("A1 contiene el texto Fundamentals. ¿Qué entrega " + c('=CONCATENAR(IZQUIERDA(A1;3);"-";LARGO(A1))') + "?",
      ["Fun-12", "Fun-11", "als-12", "Fun-3"], "a",
      "<p>" + c("IZQUIERDA(A1;3)") + " da los 3 primeros caracteres, Fun, y " + c("LARGO(A1)") + " cuenta los caracteres de Fundamentals, 12.</p><p>c) usa " + c("DERECHA") + "; b) cuenta mal las letras; d) entrega el largo del texto recortado.</p>",
      "u10-t5"),
]

ETICA = [
    Q("¿Cuál de estas afirmaciones es un juicio normativo (dice cómo se debe actuar) y no uno descriptivo?",
      ["El 70 % de los ingenieros ha recibido regalos de proveedores.", "En algunas empresas los regalos de proveedores están prohibidos.", "Un ingeniero no debería aceptar regalos que puedan influir en su juicio.", "Muchos códigos de ética mencionan los regalos."], "c",
      "<p>Los juicios normativos dicen lo que se debe o no se debe hacer; la ética los examina y fundamenta. Las otras tres describen hechos que se pueden comprobar y no dicen qué es correcto.</p><p>La trampa es b): habla de una norma, pero solo informa que existe.</p>",
      "u11-t1"),
    Q("Según Aristóteles, ¿cómo se adquieren las virtudes morales, como la justicia o la templanza?",
      ["Se nace con ellas o no.", "Obedeciendo las leyes de la ciudad por temor al castigo.", "Estudiando teoría ética.", "Por la práctica: se llega a ser justo haciendo actos justos, hasta que es un hábito."], "d",
      "<p>Para Aristóteles la virtud moral es un hábito que se forma repitiendo actos, guiado por la prudencia. No es innata ni basta con conocerla; y el fin al que apunta es la vida buena (eudaimonía).</p><p>c) describe más bien las virtudes intelectuales; b) confunde virtud con obediencia.</p>",
      "u11-t2"),
    Q("Una empresa prueba un nuevo dispositivo en voluntarios sin contarles sus riesgos, porque si los conocieran muchos no participarían. Según Kant, ¿por qué es incorrecto?",
      ["Porque usa a las personas solo como medio, sin respetar su capacidad de decidir con información.", "Porque los resultados podrían ser malos para la empresa.", "Porque la mayoría de la sociedad lo desaprobaría.", "Porque no maximiza el bienestar total."], "a",
      "<p>La segunda formulación del imperativo categórico pide tratar a la humanidad siempre también como fin y nunca solo como medio. Engañar a alguien para que acepte un riesgo anula su consentimiento: lo usa como herramienta.</p><p>b) y d) juzgan por las consecuencias (utilitarismo); c) apela a la opinión de la mayoría.</p>",
      "u11-t3"),
    Q("¿Cuál es la crítica más conocida al utilitarismo?",
      ["Ignora las consecuencias de las acciones.", "Puede justificar imponer un daño grave a una minoría si eso aumenta el bienestar total.", "Depende de la costumbre de cada cultura.", "Solo considera el carácter de la persona."], "b",
      "<p>Como solo suma bienestar, el utilitarismo no protege por sí mismo los derechos de cada persona: un daño grave a pocos puede quedar compensado en la suma.</p><p>a) es al revés: solo mira las consecuencias; c) es una crítica al relativismo; d) describe la ética de la virtud.</p>",
      "u11-t3"),
    Q("En la teoría de John Rawls, el «velo de ignorancia» significa que:",
      ["Las personas deben ignorar las leyes injustas.", "La justicia consiste en que todos ignoren sus propios intereses para siempre.", "Los gobernantes no deben conocer la situación de los ciudadanos.", "Los principios de justicia se eligen sin saber qué lugar se ocupará en la sociedad."], "d",
      "<p>Es un experimento mental: se eligen las reglas de la sociedad sin saber si uno será rico o pobre, sano o enfermo. Así nadie elige principios que lo favorezcan, y Rawls concluye la igualdad de libertades y el principio de la diferencia.</p><p>b) exagera: el velo es una condición para elegir los principios, no una forma de vivir.</p>",
      "u11-t3"),
    Q("Según la idea de responsabilidad social de la empresa, ¿ante quiénes responde una empresa?",
      ["Solo ante sus accionistas.", "Solo ante el Estado, cumpliendo la ley.", "Ante todos los grupos que afecta: trabajadores, clientes, comunidad, proveedores y medioambiente.", "Solo ante sus clientes."], "c",
      "<p>La responsabilidad social pide responder a todos los grupos de interés que la empresa afecta, más allá de cumplir la ley y ganar dinero, aunque sin excluir esas dos cosas.</p><p>a), b) y d) reducen la responsabilidad a un solo grupo.</p>",
      "u11-t4"),
    Q("Según el Informe Brundtland (1987), el desarrollo sustentable es:",
      ["Crecer económicamente sin ningún impacto ambiental.", "Detener el crecimiento económico para proteger la naturaleza.", "Satisfacer las necesidades del presente sin comprometer la capacidad de las generaciones futuras de satisfacer las suyas.", "Usar solo energías renovables."], "c",
      "<p>Es la definición clásica del informe. Tiene tres dimensiones que se equilibran: económica, social y ambiental.</p><p>a) es imposible y no es lo que pide; b) olvida la dimensión económica y social; d) es una medida, no la definición.</p>",
      "u11-t4"),
    Q("Un colega le pide que firme unos planos que hizo otra persona de otra empresa, porque a él le falta la habilitación. Usted no los ha revisado. Según el Código de Ética del Colegio de Ingenieros, ¿qué corresponde?",
      ["Firmarlos, porque es un favor entre colegas.", "Firmarlos solo si se le paga por la firma.", "No firmarlos: solo se firman trabajos propios, de quienes están bajo su dependencia o después de revisarlos.", "Firmarlos y avisar después al Colegio."], "c",
      "<p>El código pide responder por lo que se firma y no prestar el nombre: firmar trabajos ajenos solo si se hicieron bajo su dependencia o tras revisarlos. Además, el que ejerce sin habilitación es algo que el código pide denunciar, no encubrir.</p><p>a), b) y d) prestan el nombre sin responder por el trabajo.</p>",
      "u11-t5"),
]

SIM = {
    "id": "s06",
    "num": "S6",
    "title": "Simulacro M3 Ingeniería 2",
    "file": "s06-simulacro-m3-2.html",
    "module": 3,
    "intro": "<p>Segundo simulacro de M3, con preguntas distintas de las del S5. El plan no le asigna semana: úsalo en la semana 8 como repaso del jueves 25 (M3 es a las 12:10, justo después de M1), o antes si en el S5 quedaste bajo 26.</p>",
    "ramos": [
        {"name": "Economía", "unit": "u09", "count": 12, "temas": "Frontera de posibilidades, decisión en el margen, desplazamientos de demanda, precio máximo, excedente del productor, elasticidad cruzada e ingreso, monopolio, anualidades, TIR, tasa efectiva", "questions": ECONOMIA},
        {"name": "Computación", "unit": "u10", "count": 12, "temas": "Python (cortocircuito, slicing, comprensiones, ciclos anidados, alcance de variables, métodos de strings, diccionarios, recursión) y hojas de cálculo (referencias mixtas, CONTAR.SI, PROMEDIO con vacías, funciones de texto)", "questions": COMPUTACION},
        {"name": "Ética", "unit": "u11", "count": 8, "temas": "Juicios normativos, Aristóteles, Kant, utilitarismo, Rawls, responsabilidad social, desarrollo sustentable, Código de Ética", "questions": ETICA},
    ],
}
