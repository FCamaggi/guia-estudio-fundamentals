"""Diagnóstico de la semana 1. Fuente del fragmento unidades/d01-diagnostico.html.

55 preguntas propias, 5 por ramo, distintas de las de práctica y simulacros.
"""


def Q(q, opts, ans, sol, sec):
    return {"q": q, "opts": opts, "ans": ans, "sol": sol, "sec": sec}


CALCULO = [
    Q(r"¿En qué intervalo es creciente la función $f(x) = \dfrac{x}{x^2+1}$?",
      [r"$(-\infty, -1)$", r"$(-1, 1)$", r"$(0, \infty)$", "En todos los reales"], "b",
      r"<p>$f'(x) = \dfrac{(x^2+1) - 2x^2}{(x^2+1)^2} = \dfrac{1-x^2}{(x^2+1)^2}$. El denominador es positivo, así que $f' > 0$ cuando $x^2 < 1$: entre −1 y 1.</p><p>c) confunde que la función sea positiva con que crezca.</p>".replace("f' > 0", "f' &gt; 0").replace("x^2 < 1", "x^2 &lt; 1"), "u01-t2"),
    Q(r"El gráfico de una función pasa por el origen, tiene asíntota vertical $x = -1$ y asíntota horizontal $y = 2$. ¿Cuál puede ser?",
      [r"$f(x) = \dfrac{2x}{x+1}$", r"$f(x) = \dfrac{2x}{x-1}$", r"$f(x) = \dfrac{2x^2}{x+1}$", r"$f(x) = \dfrac{2}{x+1}$"], "a",
      r"<p>El denominador se anula en $x=-1$, el cociente de los coeficientes de $x$ es 2 y $f(0)=0$.</p><p>b) tiene la asíntota en $x = 1$; c) no tiene asíntota horizontal porque el grado de arriba es mayor; d) tiende a 0 y no pasa por el origen.</p>", "u01-t1"),
    Q("¿Cuál de estas integrales converge?",
      [r"$\displaystyle\int_1^\infty \frac{dx}{x}$", r"$\displaystyle\int_1^\infty \frac{dx}{\sqrt{x}}$", r"$\displaystyle\int_0^1 \frac{dx}{\sqrt{x}}$", r"$\displaystyle\int_0^1 \frac{dx}{x^2}$"], "c",
      r"<p>$\int_1^\infty x^{-p}dx$ converge si $p$ es mayor que 1, y $\int_0^1 x^{-p}dx$ converge si $p$ es menor que 1. Solo c) cumple: $\int_0^1 x^{-1/2}dx = [2\sqrt x]_0^1 = 2$.</p><p>La trampa es usar la regla del infinito en una integral cuyo problema está en 0.</p>", "u01-t4"),
    Q("¿Cuál es el volumen del sólido limitado por los planos coordenados y el plano $x + y + z = 2$?",
      ["4", r"$\dfrac{8}{3}$", "2", r"$\dfrac{4}{3}$"], "d",
      r"<p>$V = \int_0^2\int_0^{2-x}(2-x-y)\,dy\,dx = \int_0^2 \dfrac{(2-x)^2}{2}dx = \dfrac{8}{6} = \dfrac43$.</p><p>Chequeo: es una pirámide de base 2 (triángulo de catetos 2 y 2) y altura 2, $\frac13\cdot2\cdot2 = \frac43$. a) es base por altura sin el tercio.</p>", "u01-t6"),
    Q("La temperatura de una placa es $T(x,y) = 100 - x^2 - 2y^2$. En el punto (2, 1), ¿cuál es la máxima rapidez de cambio de T por unidad de distancia?",
      ["4", "8", r"$4\sqrt{2}$", r"$2\sqrt{2}$"], "c",
      r"<p>Es el módulo del gradiente: $\nabla T = (-2x, -4y) = (-4, -4)$, con $|\nabla T| = \sqrt{32} = 4\sqrt2$.</p><p>b) suma las componentes en vez de usar Pitágoras; a) toma solo una.</p>", "u01-t7"),
]

EDO = [
    Q("Un estanque tiene 100 L de agua. Entra salmuera con 20 g/L a 5 L/min y sale mezcla a 5 L/min. Si $A(t)$ son los gramos de sal, ¿qué ecuación la describe?",
      [r"$A' = 100 - 5A$", r"$A' = 100 - \dfrac{A}{20}$", r"$A' = 20 - \dfrac{A}{20}$", r"$A' = 100 + \dfrac{A}{20}$"], "b",
      r"<p>Entra $20\times5 = 100$ g/min. Sale la concentración $A/100$ por 5 L/min, es decir $A/20$. Entonces $A' = 100 - A/20$.</p><p>a) olvida dividir por el volumen; c) usa la concentración de entrada sin multiplicar por el caudal; d) suma lo que sale.</p>", "u02-t1"),
    Q("¿Cuál de estas ecuaciones es separable pero no lineal?",
      [r"$y' = x\,y^2$", r"$y' = x + y$", r"$y' = x^2 y$", r"$y'' + y = 0$"], "a",
      r"<p>$y' = xy^2$ se separa como $dy/y^2 = x\,dx$ y no es lineal por el $y^2$.</p><p>b) es lineal y no separable; c) es separable, pero también lineal; d) es lineal de segundo orden.</p>", "u02-t2"),
    Q("¿Cuál es la solución de $y' + 3y = 6$ con $y(0) = 5$?",
      [r"$y = 5e^{-3t}$", r"$y = 6 - e^{-3t}$", r"$y = 2 + 3e^{-3t}$", r"$y = 2 + 3e^{3t}$"], "c",
      r"<p>El equilibrio es $y = 6/3 = 2$ y la parte homogénea es $Ce^{-3t}$. Con $y(0) = 2 + C = 5$ resulta $C = 3$.</p><p>b) cumple la condición inicial, pero tiende a 6 y no a 2; d) tiene el signo del exponente al revés.</p>", "u02-t3"),
    Q("¿Cuál es la solución general de $y'' + 2y' + 5y = 0$?",
      [r"$C_1e^{-t} + C_2e^{-5t}$", r"$e^{t}(C_1\cos 2t + C_2 \operatorname{sen} 2t)$", r"$C_1\cos 2t + C_2 \operatorname{sen} 2t$", r"$e^{-t}(C_1\cos 2t + C_2 \operatorname{sen} 2t)$"], "d",
      r"<p>$r^2 + 2r + 5 = 0$ da $r = \dfrac{-2 \pm\sqrt{4-20}}{2} = -1 \pm 2i$. La parte real va en la exponencial y la imaginaria en el seno y el coseno.</p><p>c) olvida el amortiguamiento; b) cambia su signo.</p>", "u02-t4"),
    Q(r"El sistema $\mathbf{x}' = \begin{pmatrix} -2 & 1 \\ 1 & -2 \end{pmatrix}\mathbf{x}$ tiene en el origen:".replace("&", "&amp;"),
      ["Un punto silla", "Un nodo estable", "Un nodo inestable", "Un centro"], "b",
      r"<p>Valores propios: $(\lambda+2)^2 = 1$, es decir $\lambda = -1$ y $\lambda = -3$. Los dos son reales y negativos: todas las soluciones van al origen.</p><p>a) requiere signos distintos; d) requiere valores imaginarios puros.</p>", "u02-t5"),
]

ALGEBRA = [
    Q("Un sistema lineal homogéneo tiene 3 ecuaciones y 5 incógnitas. ¿Qué se puede asegurar?",
      ["No tiene solución", "Tiene solución única", "Tiene infinitas soluciones", "Depende de los coeficientes"], "c",
      "<p>Un sistema homogéneo siempre tiene la solución cero. El rango es a lo más 3, así que quedan al menos 5 − 3 = 2 variables libres: infinitas soluciones.</p>", "u03-t1"),
    Q("Una matriz A de 3×3 tiene determinante 2. Se intercambian dos filas y luego se multiplica una fila por 3. ¿Cuál es el nuevo determinante?",
      ["−6", "6", "−54", "54"], "a",
      "<p>Intercambiar filas cambia el signo y multiplicar <b>una</b> fila por 3 multiplica el determinante por 3: $2\\cdot(-1)\\cdot3 = -6$.</p><p>c) usa $3^3$, que corresponde a multiplicar toda la matriz.</p>", "u03-t2"),
    Q("¿Cuál es la dimensión del subespacio de $\\mathbb{R}^4$ formado por los vectores $(x, y, z, w)$ con $x + y = 0$ y $z = w$?",
      ["1", "2", "3", "4"], "b",
      "<p>Hay 4 variables y 2 condiciones independientes: 4 − 2 = 2. Una base es $(1,-1,0,0)$ y $(0,0,1,1)$.</p>", "u03-t3"),
    Q("$T$ es lineal, con $T(1,0) = (2,1)$ y $T(1,1) = (0,3)$. ¿Cuánto vale $T(3,1)$?",
      ["(6, 4)", "(2, 4)", "(6, 6)", "(4, 5)"], "d",
      "<p>$(3,1) = 2(1,0) + 1(1,1)$. Entonces $T(3,1) = 2(2,1) + (0,3) = (4,5)$.</p><p>c) usa los coeficientes 3 y 1 como si $(1,1)$ fuera $(0,1)$.</p>", "u03-t4"),
    Q("¿Cuál de estas matrices <b>no</b> es diagonalizable?",
      [r"$\begin{pmatrix} 2 &amp; 0 \\ 0 &amp; 2 \end{pmatrix}$", r"$\begin{pmatrix} 1 &amp; 2 \\ 2 &amp; 1 \end{pmatrix}$", r"$\begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 1 \end{pmatrix}$", r"$\begin{pmatrix} 1 &amp; 1 \\ 0 &amp; 3 \end{pmatrix}$"], "c",
      "<p>c) tiene el valor propio 1 repetido y un solo vector propio independiente, $(1,0)$: le falta uno.</p><p>a) ya es diagonal, aunque repita valor propio; b) es simétrica; d) tiene dos valores propios distintos.</p>", "u03-t5"),
]

PROB = [
    Q("Se sabe que $P(A) = 0{,}6$, $P(B) = 0{,}5$ y $P(A \\cup B) = 0{,}8$. ¿Cuánto vale $P(A\\,|\\,B)$?",
      ["0,30", "0,50", "0,60", "0,75"], "c",
      "<p>$P(A\\cap B) = 0{,}6 + 0{,}5 - 0{,}8 = 0{,}3$ y $P(A|B) = 0{,}3/0{,}5 = 0{,}6$.</p><p>a) es la intersección sin dividir; b) divide por $P(A)$: es $P(B|A)$.</p>", "u04-t1"),
    Q("Las llamadas a una central siguen un proceso de Poisson con media 2 por hora. ¿Cuál es la probabilidad de recibir al menos una llamada en 30 minutos?",
      ["0,368", "0,632", "0,865", "0,135"], "b",
      "<p>En media hora la media es 1. $P(\\text{al menos una}) = 1 - e^{-1} = 0{,}632$.</p><p>a) es la de no recibir ninguna; c) usa la media de una hora completa.</p>", "u04-t3"),
    Q("La densidad conjunta de X e Y es $f(x,y) = 2$ para $0 &lt; y &lt; x &lt; 1$ y cero fuera. ¿Cuál es la densidad marginal de X en $(0, 1)$?",
      ["$2x$", "$2(1-x)$", "1", "2"], "a",
      "<p>Se integra sobre y, que va de 0 a x: $f_X(x) = \\int_0^x 2\\,dy = 2x$. Chequeo: su integral entre 0 y 1 es 1.</p><p>b) es la marginal de Y; d) olvida integrar.</p>", "u04-t4"),
    Q("Un intervalo de confianza de 95 % para una media, con σ conocida, resulta muy ancho. Para reducir su ancho a la mitad con la misma confianza, el tamaño de la muestra debe:",
      ["Duplicarse", "Reducirse a la mitad", "Aumentar en 50 %", "Cuadruplicarse"], "d",
      "<p>El ancho es $2z\\sigma/\\sqrt n$. Para dividirlo por 2, $\\sqrt n$ debe duplicarse y $n$ multiplicarse por 4.</p>", "u04-t5"),
    Q("En una regresión se tiene $\\bar x = 4$, $\\bar y = 10$, $S_{xx} = 50$ y $S_{xy} = 100$. ¿Cuál es la recta estimada?",
      ["$\\hat y = 10 + 2x$", "$\\hat y = 2 + 2x$", "$\\hat y = 8 + 0{,}5x$", "$\\hat y = -2 + 2x$"], "b",
      "<p>Pendiente: $S_{xy}/S_{xx} = 2$. Intercepto: $\\bar y - 2\\bar x = 10 - 8 = 2$.</p><p>a) usa $\\bar y$ como intercepto; c) invierte la pendiente.</p>", "u04-t7"),
]

QUIMICA = [
    Q("¿Qué masa de NaCl (M = 58,5 g/mol) se necesita para preparar 500 mL de solución 0,20 mol/L?",
      ["2,93 g", "11,7 g", "5,85 g", "58,5 g"], "c",
      "<p>$n = 0{,}20\\times0{,}500 = 0{,}10$ mol y $m = 0{,}10\\times58{,}5 = 5{,}85$ g.</p><p>b) olvida que es medio litro.</p>", "u05-t1"),
    Q("En el diagrama de fases del agua, la curva sólido-líquido tiene pendiente negativa. ¿Qué le puede pasar al hielo a −1 °C si se aumenta mucho la presión sin cambiar la temperatura?",
      ["Se puede fundir", "Se sublima", "Sigue sólido a cualquier presión", "Pasa directamente a gas"], "a",
      "<p>Subir la presión es moverse hacia arriba en el diagrama. Con pendiente negativa, desde el sólido cerca de 0 °C se cruza la curva y se llega al líquido. Es una rareza del agua: el líquido es más denso que el hielo.</p><p>b) y d) ocurren al bajar la presión, no al subirla.</p>", "u05-t2"),
    Q("Para $\\mathrm{A(g) \\rightleftharpoons 2\\,B(g)}$, en el equilibrio $[A] = 0{,}20$ M y $[B] = 0{,}40$ M. ¿Cuánto vale $K_c$?",
      ["2,0", "0,80", "1,25", "4,0"], "b",
      "<p>$K_c = [B]^2/[A] = 0{,}16/0{,}20 = 0{,}80$.</p><p>a) olvida el cuadrado; c) invierte la expresión; d) multiplica por 2 en vez de elevar al cuadrado.</p>", "u05-t3"),
    Q("Una solución 0,10 M de un ácido débil HA tiene pH 3,0. ¿Cuál es aproximadamente su $K_a$?",
      ["$1{,}0\\times10^{-3}$", "$1{,}0\\times10^{-4}$", "$1{,}0\\times10^{-2}$", "$1{,}0\\times10^{-5}$"], "d",
      "<p>$[\\mathrm{H^+}] = 10^{-3}$ M. $K_a \\approx (10^{-3})^2/0{,}10 = 10^{-5}$.</p><p>a) confunde $K_a$ con $[\\mathrm{H^+}]$; c) es la fracción disociada, 1 %.</p>", "u05-t4"),
    Q("En una celda galvánica, ¿qué ocurre en el ánodo?",
      ["Hay reducción y llegan electrones por el circuito", "Hay reducción y salen electrones hacia el circuito", "Hay oxidación y salen electrones hacia el circuito", "Hay oxidación y llegan electrones por el circuito"], "c",
      "<p>En el ánodo siempre hay oxidación: la especie pierde electrones, que salen por el circuito hacia el cátodo, donde ocurre la reducción.</p>", "u05-t5"),
]

DINAMICA = [
    Q("La velocidad de una partícula es $v(t) = 3t^2 - 6t$ (m/s, con t en s). Parte del reposo en $t = 0$. ¿Cuál es su aceleración cuando vuelve a estar en reposo?",
      ["0", "6 m/s²", "−6 m/s²", "12 m/s²"], "b",
      "<p>$v = 3t(t-2) = 0$ en $t = 2$ s. $a = 6t - 6 = 6$ m/s².</p><p>a) supone que velocidad cero implica aceleración cero; c) es la aceleración en $t = 0$.</p>", "u06-t1"),
    Q("Una caja de 10 kg se arrastra con una fuerza horizontal de 60 N sobre un piso con roce cinético $\\mu_k = 0{,}30$. Con g = 10 m/s², ¿cuál es su aceleración?",
      ["3,0 m/s²", "6,0 m/s²", "5,7 m/s²", "9,0 m/s²"], "a",
      "<p>Roce: $0{,}30\\times100 = 30$ N. $a = (60-30)/10 = 3{,}0$ m/s².</p><p>b) olvida el roce; c) resta 0,30 × 10 = 3 N, sin la gravedad en la normal; d) suma el roce.</p>", "u06-t2"),
    Q("Una masa de 2,0 kg cuelga de una cuerda y se suelta desde la posición horizontal. Con g = 10 m/s², ¿cuál es la tensión de la cuerda en el punto más bajo?",
      ["20 N", "40 N", "50 N", "60 N"], "d",
      "<p>Energía: $v^2 = 2gL$. En el punto más bajo $T - mg = mv^2/L = 2mg$, así que $T = 3mg = 60$ N, sin importar el largo.</p><p>a) es solo el peso; b) es solo la fuerza centrípeta.</p>", "u06-t3"),
    Q("Un cuerpo de 6,0 kg en reposo estalla en dos trozos. Uno, de 2,0 kg, sale a 6,0 m/s. ¿Cuánta energía cinética total tienen los trozos?",
      ["18 J", "36 J", "54 J", "108 J"], "c",
      "<p>Momentum total cero: el de 4,0 kg sale a $2\\times6/4 = 3{,}0$ m/s. $K = \\frac12(2)(36) + \\frac12(4)(9) = 36 + 18 = 54$ J.</p><p>a) y b) cuentan un solo trozo; d) olvida el ½.</p>", "u06-t4"),
    Q("Un bloque de 2,0 kg cuelga de una cuerda enrollada en una polea que es un disco macizo de 4,0 kg y gira sin roce. Con g = 10 m/s², ¿con qué aceleración baja el bloque? ($I = \\frac12MR^2$)",
      ["10 m/s²", "5,0 m/s²", "3,3 m/s²", "6,7 m/s²"], "b",
      "<p>$mg - T = ma$ y $TR = \\frac12MR^2\\cdot\\frac{a}{R}$, de donde $T = \\frac12Ma$. Entonces $a = \\dfrac{mg}{m + M/2} = \\dfrac{20}{4} = 5{,}0$ m/s².</p><p>a) ignora la inercia de la polea; c) usa $I = MR^2$, la de un aro.</p>", "u06-t5"),
]

TERMO = [
    Q("La temperatura de un cuerpo sube 45 °F. ¿Cuántos kelvin sube?",
      ["7,2 K", "25 K", "45 K", "280 K"], "b",
      "<p>Una <b>diferencia</b> no lleva el 32: $45\\times5/9 = 25$ °C = 25 K.</p><p>a) resta 32 como si fuera una temperatura; d) además suma 273.</p>", "u07-t1"),
    Q("Un calentador de 500 W calienta 1,0 kg de agua desde 20 °C hasta 70 °C sin pérdidas. Con $c = 4{,}2$ kJ/(kg·K), ¿cuánto demora?",
      ["7 minutos", "42 segundos", "10 minutos", "14 minutos"], "a",
      "<p>$Q = 1{,}0\\times4{,}2\\times50 = 210$ kJ. $t = 210\\,000/500 = 420$ s = 7 min.</p><p>b) pierde un factor 10; c) usa 70 °C en vez de la diferencia de 50 °C.</p>", "u07-t2"),
    Q("Un gas ideal se expande isotérmicamente y absorbe 400 J de calor. ¿Qué se puede afirmar?",
      ["Su energía interna aumenta 400 J", "Hace 200 J de trabajo y su energía interna aumenta 200 J", "No hace trabajo", "Hace 400 J de trabajo y su energía interna no cambia"], "d",
      "<p>En un gas ideal U depende solo de T: si es isotérmico, $\\Delta U = 0$. Por la primera ley, $W = Q = 400$ J.</p><p>a) sería a volumen constante.</p>", "u07-t3"),
    Q("¿Cuál de estos dispositivos cíclicos es imposible según la segunda ley?",
      ["Uno que usa trabajo para llevar calor de un lugar frío a uno caliente", "Uno que toma calor de un foco caliente, entrega trabajo y bota calor a uno frío", "Uno que toma calor de un solo foco y lo convierte todo en trabajo", "Uno que convierte todo el trabajo que recibe en calor"], "c",
      "<p>Es el enunciado de Kelvin-Planck: ningún ciclo puede convertir en trabajo todo el calor de un solo foco. No viola la primera ley, por eso engaña.</p><p>a) es un refrigerador; b) es una máquina térmica; d) es una estufa eléctrica: trabajo a calor sí puede ser completo.</p>", "u07-t4"),
    Q("En cada ciclo, una máquina térmica absorbe 900 J del foco caliente y entrega 540 J al foco frío. ¿Cuál es su eficiencia?",
      ["60 %", "40 %", "67 %", "36 %"], "b",
      "<p>$W = 900 - 540 = 360$ J y $\\eta = 360/900 = 0{,}40$.</p><p>a) divide el calor botado por el absorbido; c) divide el trabajo por el calor botado.</p>", "u07-t5"),
]

EYM = [
    Q("Una superficie cerrada encierra cargas de +3,0 nC y −1,0 nC. Afuera hay otra de +5,0 nC. ¿Cuál es el flujo eléctrico neto a través de ella? ($\\varepsilon_0 = 8{,}85\\times10^{-12}$ C²/(N·m²))",
      ["790 N·m²/C", "452 N·m²/C", "226 N·m²/C", "0"], "c",
      "<p>Solo cuenta la carga encerrada: $2{,}0\\times10^{-9}/8{,}85\\times10^{-12} = 226$ N·m²/C.</p><p>a) incluye la carga de afuera; b) suma los módulos, 4,0 nC.</p>", "u08-t1"),
    Q("Se suelta un electrón en reposo dentro de un campo eléctrico. ¿Hacia dónde se mueve?",
      ["En el sentido del campo, hacia menor potencial", "Contra el campo, hacia mayor potencial", "Contra el campo, hacia menor potencial", "Sobre una superficie equipotencial"], "b",
      "<p>Por su carga negativa la fuerza es opuesta a $\\vec E$. El campo apunta hacia donde baja el potencial, así que el electrón va hacia mayor potencial, y su energía potencial disminuye.</p><p>a) describe a un protón.</p>", "u08-t2"),
    Q("Si se duplica el voltaje aplicado a un capacitor, la energía que almacena:",
      ["No cambia", "Se duplica", "Se reduce a la mitad", "Se cuadruplica"], "d",
      "<p>$U = \\frac12CV^2$ y C depende solo de la geometría y el material, no del voltaje. Al duplicar V, la energía se multiplica por 4.</p>", "u08-t3"),
    Q("Dos resistencias iguales se conectan primero en serie y después en paralelo a la misma batería ideal. ¿Cuánta más potencia total entrega la batería en paralelo?",
      ["4 veces", "2 veces", "La misma", "La mitad"], "a",
      "<p>$P = V^2/R_{eq}$. En serie $R_{eq} = 2R$ y en paralelo $R/2$: la resistencia baja 4 veces y la potencia sube 4 veces.</p>", "u08-t4"),
    Q("Se acerca el polo norte de un imán a una espira conductora, a lo largo de su eje. ¿Qué ocurre?",
      ["La espira atrae al imán", "No hay corriente porque la espira está quieta", "La corriente inducida crea un polo norte frente al imán y lo repele", "La corriente inducida crea un polo sur frente al imán y lo repele"], "c",
      "<p>Ley de Lenz: el flujo aumenta y la corriente se opone a ese aumento, con un polo norte enfrentado al imán. Los polos iguales se repelen, por eso hay que hacer trabajo para acercarlo.</p><p>b) lo que importa es que cambie el flujo, no que se mueva la espira.</p>", "u08-t6"),
]

ECONOMIA = [
    Q("Una helada destruye parte de la cosecha de paltas. Si la demanda no cambia, en el nuevo equilibrio:",
      ["Sube el precio y baja la cantidad", "Suben el precio y la cantidad", "Baja el precio y sube la cantidad", "Bajan el precio y la cantidad"], "a",
      "<p>La oferta se desplaza hacia la izquierda y el equilibrio se mueve a lo largo de la demanda: precio mayor y cantidad menor.</p><p>b) sería un aumento de la demanda.</p>", "u09-t2"),
    Q("Al subir el precio de 100 a 110, la cantidad demandada baja de 200 a 190. Usando los valores iniciales como base, ¿cuál es la elasticidad precio?",
      ["−2,0", "−0,5", "−1,0", "−0,05"], "b",
      "<p>La cantidad cae 5 % y el precio sube 10 %: $-5/10 = -0{,}5$, demanda inelástica.</p><p>a) invierte el cociente; c) divide los cambios absolutos.</p>", "u09-t3"),
    Q("La demanda es $P = 50 - Q$ y el precio de mercado es 20. ¿Cuál es el excedente del consumidor?",
      ["900", "600", "450", "1050"], "c",
      "<p>A ese precio se compran $Q = 30$. El excedente es el triángulo entre la demanda y el precio: $\\frac12(50-20)(30) = 450$.</p><p>a) olvida el ½; b) es el gasto, 20 × 30; d) suma el gasto y el excedente.</p>", "u09-t4"),
    Q("Un monopolio enfrenta la demanda $P = 80 - 2Q$ y tiene costo marginal constante de 20. ¿Qué precio cobra?",
      ["20", "30", "65", "50"], "d",
      "<p>$IM = 80 - 4Q = 20$ da $Q = 15$, y en la demanda $P = 80 - 30 = 50$.</p><p>a) es el precio competitivo.</p>", "u09-t5"),
    Q("Un proyecto cuesta 500 hoy y entrega 300 en un año y 330 en dos años. Con una tasa de 10 % anual, ¿cuál es su VAN?",
      ["130", "45", "73", "−45"], "b",
      "<p>$-500 + 300/1{,}1 + 330/1{,}21 = -500 + 272{,}7 + 272{,}7 = 45{,}5$.</p><p>a) suma sin descontar; c) descuenta los dos flujos un solo año.</p>", "u09-t6"),
]

COMPUTACION = [
    Q("¿Qué imprime <code>print(17 % 5, 17 // 5)</code>?",
      ["3 2", "2 3", "2 3.4", "3.4 2"], "b",
      "<p><code>%</code> es el resto y <code>//</code> la división entera: 17 = 5 × 3 + 2. Imprime <code>2 3</code>.</p>", "u10-t1"),
    Q("¿Qué imprime el siguiente código?<code class=\"cb\">s = 0\nfor i in range(1, 6):\n    if i == 4:\n        break\n    s += i\nprint(s)</code>",
      ["15", "10", "6", "11"], "c",
      "<p>Suma 1 + 2 + 3 y al llegar a 4 el <code>break</code> termina el ciclo antes de sumarlo: 6.</p><p>b) suma el 4 antes de salir; d) es lo que daría <code>continue</code>.</p>", "u10-t2"),
    Q("¿Qué imprime el siguiente código?<code class=\"cb\">x = [3, 1, 2]\ny = x.sort()\nprint(y)</code>",
      ["None", "[1, 2, 3]", "[3, 1, 2]", "Un error"], "a",
      "<p><code>sort()</code> ordena la lista <code>x</code> en el lugar y no devuelve nada, así que <code>y</code> queda en <code>None</code>. Para obtener una lista nueva se usa <code>sorted(x)</code>.</p>", "u10-t3"),
    Q("¿Qué imprime el siguiente código?<code class=\"cb\">def f(n):\n    if n == 0:\n        return 1\n    return n + f(n - 1)\nprint(f(4))</code>",
      ["10", "24", "9", "11"], "d",
      "<p>$4 + 3 + 2 + 1 + f(0)$, y el caso base vale 1: 11.</p><p>a) supone que el caso base vale 0; b) multiplica en vez de sumar.</p>", "u10-t4"),
    Q("En una hoja, A1:A4 contiene 5, 12, 20 y 10, y B1:B4 contiene 1, 2, 3 y 4. ¿Qué entrega <code>=SUMAR.SI(A1:A4;\"&gt;10\";B1:B4)</code>?",
      ["32", "5", "9", "2"], "b",
      "<p>Las filas con A mayor que 10 son la segunda y la tercera: suma B2 + B3 = 2 + 3 = 5.</p><p>a) suma la columna A; c) incluye el 10, que no es mayor que 10; d) cuenta las filas en vez de sumarlas.</p>", "u10-t5"),
]

ETICA = [
    Q("¿Qué sostiene el relativismo moral cultural?",
      ["Que ninguna persona puede actuar bien", "Que lo correcto depende de cada cultura y no hay un criterio válido para todas", "Que las costumbres distintas demuestran que hay una moral universal", "Que lo correcto es lo que produce más bienestar"], "b",
      "<p>El relativismo pasa de un hecho (las culturas tienen normas distintas) a una tesis (no hay criterio para compararlas). Una crítica clásica es que el hecho no prueba la tesis.</p><p>d) es el utilitarismo.</p>", "u11-t1"),
    Q("Para Aristóteles, ¿cómo se adquieren las virtudes morales?",
      ["Se nace con ellas", "Se aprenden solo estudiando teoría", "Con la práctica repetida, hasta que se vuelven hábito", "Obedeciendo la ley por temor"], "c",
      "<p>Nos hacemos justos practicando la justicia. La virtud moral es un hábito, un término medio entre dos excesos, elegido con prudencia.</p><p>b) corresponde más a las virtudes intelectuales.</p>", "u11-t2"),
    Q("Alguien pide dinero prestado y promete devolverlo sabiendo que no lo hará. ¿Por qué lo condena Kant?",
      ["Porque la máxima no se puede universalizar: si todos lo hicieran, nadie creería en promesas", "Porque el daño total supera al beneficio total", "Porque una persona virtuosa no lo haría", "Porque es contrario a la ley del país"], "a",
      "<p>Es un ejemplo del propio Kant: la máxima se destruye a sí misma al volverse ley universal. Además usa al otro solo como medio.</p><p>b) es el argumento utilitarista; c) es el de la ética de la virtud.</p>", "u11-t3"),
    Q("¿Cuál es la idea central del principio de responsabilidad de Hans Jonas?",
      ["La empresa responde solo ante sus dueños", "La técnica es neutral y no requiere ética", "Cada generación decide sin considerar a las demás", "Actuar de modo que los efectos permitan que siga habiendo una vida humana auténtica en el futuro"], "d",
      "<p>Jonas sostiene que el poder de la técnica moderna alcanza a quienes aún no nacen, y por eso extiende la responsabilidad a las generaciones futuras.</p>", "u11-t4"),
    Q("Un ingeniero evalúa ofertas para una licitación y descubre que una es de la empresa de su hermana. ¿Qué corresponde hacer?",
      ["Evaluarla con más exigencia para compensar", "Seguir sin decir nada si cree ser imparcial", "Informar el conflicto de interés y dejar que otro evalúe", "Descartar la oferta sin explicar el motivo"], "c",
      "<p>El conflicto de interés existe aunque se actúe de buena fe. Lo profesional es declararlo a quien encargó el trabajo y abstenerse de decidir.</p><p>a) y d) perjudican a un oferente por razones ajenas a su propuesta.</p>", "u11-t5"),
]

SIM = {
    "id": "d01", "num": "D", "title": "Diagnóstico inicial", "file": "d01-diagnostico.html",
    "parts": [
        {"id": "d01m1", "module": 1, "minutes": 100, "ramos": [
            {"name": "Cálculo I, II y III", "unit": "u01", "questions": CALCULO},
            {"name": "Ecuaciones Diferenciales", "unit": "u02", "questions": EDO},
            {"name": "Álgebra Lineal", "unit": "u03", "questions": ALGEBRA},
            {"name": "Probabilidades y Estadística", "unit": "u04", "questions": PROB}]},
        {"id": "d01m2", "module": 2, "minutes": 88, "ramos": [
            {"name": "Química", "unit": "u05", "questions": QUIMICA},
            {"name": "Dinámica", "unit": "u06", "questions": DINAMICA},
            {"name": "Termodinámica", "unit": "u07", "questions": TERMO},
            {"name": "Electricidad y Magnetismo", "unit": "u08", "questions": EYM}]},
        {"id": "d01m3", "module": 3, "minutes": 54, "ramos": [
            {"name": "Economía", "unit": "u09", "questions": ECONOMIA},
            {"name": "Computación", "unit": "u10", "questions": COMPUTACION},
            {"name": "Ética", "unit": "u11", "questions": ETICA}]},
    ],
}
