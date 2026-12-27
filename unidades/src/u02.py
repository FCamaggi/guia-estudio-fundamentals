"""Unidad U2 · Ecuaciones Diferenciales (M1). Fuente del fragmento unidades/u02-edo.html."""
from gen_unit import eq

UNIT = {
    "id": "u02",
    "num": "EDO",
    "title": "Ecuaciones Diferenciales",
    "file": "u02-edo.html",
    "module": 1,
    "weight": "4 preguntas de 30 en el módulo 1 · unos 20 minutos",
    "registro_ej": ["Guía 1'2027 P6", "Modelar con EDO", "Concepto: usé la concentración de entrada como tasa de entrada", "Tasa de entrada = concentración × caudal; tasa de salida = (y/V) × caudal"],
    "mapa": {
        "key": "Ecuaciones Diferenciales trae 4 preguntas y casi ninguna pide resolver una ecuación larga. Lo que más sale es plantear el modelo (un estanque de mezcla, enfriamiento, crecimiento), clasificar una ecuación (orden y si es lineal) y reconocer qué soluciones puede tener una lineal con coeficientes constantes a partir de las raíces de su ecuación característica.",
        "goals": [
            "Escribir la EDO de un problema de mezcla, enfriamiento o crecimiento a partir del enunciado.",
            "Decir el orden de una EDO y si es lineal o no lineal.",
            "Resolver una EDO separable y una lineal de primer orden con factor integrante.",
            "Escribir la solución general de una lineal homogénea con coeficientes constantes según sus raíces, y decidir si una función puede ser solución.",
            "Resolver un sistema lineal 2x2 con valores y vectores propios y reconocer su comportamiento.",
        ],
        "exam": [
            "Modelar (indicador 2): un estanque con entrada y salida de salmuera, una ley de enfriamiento o una tasa proporcional a algo. Se elige la ecuación correcta entre cuatro.",
            "Clasificar y elegir método (indicador 3): orden, linealidad, cuál ecuación es de segundo orden no lineal.",
            "Lineales con coeficientes constantes y sistemas (indicador 6): cuál función NO puede ser solución de una ecuación de cierto orden, solución general, sistemas 2x2.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P6 y P7, Guía 2'2026 P6 y P7 (en tu repo privado).",
        ],
    },
    "teoria": [
        {
            "title": "Modelar con ecuaciones diferenciales",
            "body": r"""<p>Una EDO de modelo dice cómo cambia una cantidad: <b>tasa de cambio = lo que entra − lo que sale</b>, o <b>tasa proporcional a algo</b>. El trabajo es traducir cada frase a un término.</p>"""
            + eq("Estanque de mezcla", r"\frac{dy}{dt} = c_{\text{in}}\,q_{\text{in}} - \frac{y(t)}{V(t)}\,q_{\text{out}},\qquad V(t) = V_0 + (q_{\text{in}} - q_{\text{out}})\,t",
                 "$y$ es la cantidad de sal (kg), $c_{\\text{in}}$ la concentración que entra (kg/L), $q$ los caudales (L/min). Si los caudales son iguales, el volumen es constante.")
            + r"""<ul><li><b>Enfriamiento de Newton:</b> la tasa es proporcional a la diferencia con el ambiente: $T' = -k(T - A) = k(A - T)$, con $k &gt; 0$. Si el enunciado dice "proporcional al cubo de la diferencia", es $T' = k(A - T)^3$: el signo tiene que hacer que T se acerque a A.</li>
<li><b>Crecimiento exponencial:</b> $P' = kP$, solución $P = P_0e^{kt}$.</li>
<li><b>Logístico:</b> $P' = kP(1 - P/M)$, crece casi exponencial al principio y se estabiliza en la capacidad $M$.</li></ul>
<div class="why"><b>Control de signo:</b> pregúntate qué pasa si T es mayor que A. El cuerpo se enfría, así que $T'$ tiene que ser negativo. Reemplaza en cada alternativa y descarta las que dan el signo contrario.</div>""",
            "hb": "Differential Equations (p. 51 y 52) muestra las formas estándar; el modelo hay que plantearlo.",
        },
        {
            "title": "Clasificar una EDO",
            "body": r"""<ul><li><b>Orden:</b> la derivada más alta que aparece.</li>
<li><b>Lineal:</b> la función y sus derivadas aparecen solo a la primera potencia, multiplicadas por funciones de x (no de y), y nunca dentro de otra función. La forma general es $a_n(x)y^{(n)} + \dots + a_1(x)y' + a_0(x)y = g(x)$.</li>
<li><b>Homogénea</b> (en el sentido lineal): $g(x) = 0$.</li></ul>
<p>Hace <b>no lineal</b> a una ecuación cualquiera de estos términos: $y^2$, $y\,y'$, $(y')^2$, $\sin y$, $e^y$, $\tan(xy)$, $\sqrt y$. En cambio $\sin(x)\,y'$, $e^x y$ o $x^2 y''$ son lineales: los coeficientes pueden ser cualquier función de x.</p>"""
            + r"""<div class="why"><b>Atajo:</b> busca la y "atrapada". Si y aparece dentro de una función, multiplicada por sí misma o por una derivada, la ecuación es no lineal. Si solo aparece sola, multiplicada por funciones de x, es lineal.</div>""",
            "hb": "Differential Equations (p. 51) define la forma lineal de orden n.",
        },
        {
            "title": "Primer orden: separables y lineales",
            "body": r"""<p><b>Separable:</b> si $y' = g(x)h(y)$, se separa e integra a cada lado.</p>"""
            + eq("Separable", r"\int \frac{dy}{h(y)} = \int g(x)\,dx + C",
                 "Ejemplo: $y' = 2xy \\Rightarrow \\ln|y| = x^2 + C \\Rightarrow y = Ce^{x^2}$.")
            + eq("Lineal de primer orden", r"y' + p(x)\,y = q(x),\qquad \mu(x) = e^{\int p(x)\,dx},\qquad y = \frac{1}{\mu}\left(\int \mu\,q\,dx + C\right)",
                 "Con p y q constantes: $y' + ay = b \\Rightarrow y = \\frac{b}{a} + Ce^{-at}$. El valor $b/a$ es el equilibrio al que tiende la solución si $a &gt; 0$.")
            + r"""<p><b>Equilibrios</b> de una autónoma $y' = f(y)$: los valores con $f(y) = 0$. Es estable si $f$ pasa de positiva a negativa al cruzarlo (las soluciones cercanas se acercan).</p>
<div class="why"><b>Control rápido:</b> deriva la alternativa y reemplázala en la ecuación junto con la condición inicial. Suele tomar menos tiempo que resolver.</div>""",
            "hb": "First-Order Linear Homogeneous and Nonhomogeneous Differential Equations (p. 51).",
        },
        {
            "title": "Lineales homogéneas con coeficientes constantes",
            "body": r"""<p>Para $a_ny^{(n)} + \dots + a_1y' + a_0y = 0$ se prueba $y = e^{rx}$ y sale la <b>ecuación característica</b> $a_nr^n + \dots + a_1r + a_0 = 0$. Cada raíz aporta soluciones:</p>
<ul><li>Raíz real $r$ simple: $e^{rx}$.</li>
<li>Raíz real $r$ con multiplicidad $m$: $e^{rx}, xe^{rx}, \dots, x^{m-1}e^{rx}$.</li>
<li>Par complejo $\alpha \pm \beta i$: $e^{\alpha x}\cos\beta x$ y $e^{\alpha x}\sin\beta x$.</li></ul>"""
            + eq("Segundo orden", r"y'' + by' + cy = 0:\quad r = \frac{-b\pm\sqrt{b^2-4c}}{2}\ \Rightarrow\ \begin{cases} C_1e^{r_1x} + C_2e^{r_2x} & \Delta &gt; 0\\ (C_1 + C_2x)e^{rx} & \Delta = 0\\ e^{\alpha x}(C_1\cos\beta x + C_2\sin\beta x) & \Delta &lt; 0\end{cases}")
            + r"""<p><b>¿Puede ser solución?</b> Una ecuación de orden $n$ tiene exactamente $n$ raíces contando multiplicidad. Para que una función sea solución, las raíces que necesita tienen que caber en $n$:</p>
<ul><li>$x + x^2$ necesita $r = 0$ triple (1, x, x²): cabe en orden 3.</li>
<li>$x^5 e^{-x}$ necesita $r = -1$ con multiplicidad 6: no cabe en orden 3.</li>
<li>$\sin x + e^{x}$ necesita $\pm i$ y $1$: tres raíces, cabe en orden 3.</li></ul>
<div class="why"><b>Atajo:</b> cuenta cuántas raíces (con multiplicidad) pide cada término y súmalas. Si la suma supera el orden, esa función no puede ser solución.</div>""",
            "hb": "Second-order linear homogeneous differential equations with constant coefficients (p. 51 y 52).",
        },
        {
            "title": "No homogéneas y sistemas lineales",
            "body": r"""<p><b>No homogénea:</b> $y = y_h + y_p$. La parte particular se prueba con la forma del lado derecho (coeficientes indeterminados):</p>
<ul><li>$g = $ polinomio de grado k: $y_p$ polinomio de grado k.</li>
<li>$g = e^{ax}$: $y_p = Ae^{ax}$, multiplicado por x si $a$ ya es raíz característica.</li>
<li>$g = \cos\omega x$ o $\sin\omega x$: $y_p = A\cos\omega x + B\sin\omega x$.</li></ul>"""
            + eq("Sistema lineal", r"\mathbf x' = A\mathbf x,\qquad \mathbf x(t) = c_1e^{\lambda_1t}\mathbf v_1 + c_2e^{\lambda_2t}\mathbf v_2",
                 "$\\lambda_i$ y $\\mathbf v_i$ son valores y vectores propios de A (si son distintos). El caso 3x3 es igual con tres términos.")
            + r"""<ul><li>Valores propios negativos: todas las soluciones van a 0 (estable).</li>
<li>Uno positivo y uno negativo: punto silla (inestable).</li>
<li>Complejos $\alpha \pm \beta i$: oscila; si $\alpha &lt; 0$ la oscilación se amortigua, si $\alpha = 0$ son órbitas cerradas (centro).</li></ul>
<div class="why"><b>Control rápido:</b> en una solución de sistema, cada vector que acompaña a $e^{\lambda t}$ tiene que cumplir $A\mathbf v = \lambda\mathbf v$. Multiplica y verás de inmediato si la alternativa es correcta.</div>""",
            "hb": "Differential Equations (p. 52) y Laplace Transforms (p. 56) como método alternativo.",
        },
    ],
    "ejemplos": [
        {
            "title": "Estanque de salmuera", "diff": 2,
            "stmt": "Un estanque tiene 200 L de agua pura. Entra salmuera con 0,5 kg de sal por litro a 4 L/min y la mezcla, bien agitada, sale a 4 L/min. Si $y(t)$ es la sal en el estanque (kg), ¿qué ecuación modela la situación?",
            "opts": ["$y' = 2 - \\dfrac{y}{50}$", "$y' = 0{,}5 - \\dfrac{y}{200}$", "$y' = 2 - 4y$", "$y' = 4 - \\dfrac{y}{50}$"],
            "predict": "Entra sal a razón de 0,5 × 4 kg/min. Lo que sale depende de la concentración del estanque, y/200.",
            "hint": "Entrada = concentración × caudal. Salida = (y/V) × caudal.",
            "steps": [("Paso 1 · Entrada", "$0{,}5 \\times 4 = 2$ kg/min.", ""),
                      ("Paso 2 · Salida", "$\\dfrac{y}{200}\\times 4 = \\dfrac{y}{50}$ kg/min.", "Como entra y sale lo mismo, el volumen sigue en 200 L."),
                      ("Paso 3 · Balance", "$y' = 2 - y/50$.", "")],
            "ans": "a", "final": "$y' = 2 - y/50$.",
            "wrong": "b) no multiplica por el caudal. c) olvida dividir por el volumen. d) usa el caudal (4) como entrada de sal.",
        },
        {
            "title": "¿Cuál es lineal de segundo orden?", "diff": 1,
            "stmt": "¿Cuál de las siguientes ecuaciones es de segundo orden y lineal?",
            "opts": ["$y'' + x^2y' + e^xy = \\sin x$", "$y'' + y\\,y' = 0$", "$y' + y^2 = x$", "$(y'')^2 + y = 0$"],
            "predict": "Busca la que tenga y'' y donde y nunca quede multiplicada por sí misma ni por una derivada.",
            "hint": "Los coeficientes pueden depender de x; lo que no puede pasar es que y o sus derivadas aparezcan en productos o potencias.",
            "steps": [("Paso 1 · Orden", "c) es de primer orden; las otras tres tienen y''.", ""),
                      ("Paso 2 · Linealidad", "b) tiene $y\\,y'$ y d) tiene $(y'')^2$: no lineales. a) solo tiene $y''$, $y'$, $y$ multiplicados por funciones de x.", "")],
            "ans": "a", "final": "$y'' + x^2y' + e^xy = \\sin x$.",
            "wrong": "b) el producto $y\\,y'$ la hace no lineal. c) es de primer orden y además no lineal. d) la derivada al cuadrado la hace no lineal.",
        },
        {
            "title": "Separable con condición inicial", "diff": 1,
            "stmt": "¿Cuál es la solución de $y' = 2xy$ con $y(0) = 3$?",
            "opts": ["$y = 3e^{x^2}$", "$y = e^{x^2} + 2$", "$y = 3e^{2x}$", "$y = 3 + x^2$"],
            "predict": "Las cuatro valen 3 en x = 0: hay que derivar o resolver.",
            "hint": "Separa: $dy/y = 2x\\,dx$.",
            "steps": [("Paso 1 · Integrar", "$\\ln|y| = x^2 + C \\Rightarrow y = Ke^{x^2}$.", ""),
                      ("Paso 2 · Condición", "$y(0) = K = 3$.", "")],
            "ans": "a", "final": "$y = 3e^{x^2}$.",
            "wrong": "b) suma la constante en vez de multiplicarla; no cumple la ecuación. c) integra $2$ en vez de $2x$. d) cumple $y' = 2x$, no $y' = 2xy$.",
        },
        {
            "title": "Lineal de primer orden con coeficientes constantes", "diff": 2,
            "stmt": "¿Cuál es la solución de $y' + 2y = 4$ con $y(0) = 0$?",
            "opts": ["$y = 2(1 - e^{-2t})$", "$y = 4(1 - e^{-2t})$", "$y = 2e^{-2t}$", "$y = 2(1 - e^{2t})$"],
            "predict": "Cuando t crece la solución tiene que tender al equilibrio $4/2 = 2$.",
            "hint": "$y = b/a + Ce^{-at}$.",
            "steps": [("Paso 1 · Forma general", "$y = 2 + Ce^{-2t}$.", "Equilibrio $4/2 = 2$ más la homogénea."),
                      ("Paso 2 · Condición", "$0 = 2 + C \\Rightarrow C = -2$.", "")],
            "ans": "a", "final": "$y = 2(1 - e^{-2t})$.",
            "wrong": "b) tiende a 4, que no es el equilibrio. c) vale 2 en t = 0. d) tiene el exponente con el signo cambiado y se aleja del equilibrio.",
        },
        {
            "title": "Raíces complejas", "diff": 2,
            "stmt": "¿Cuál es la solución general de $y'' + 2y' + 5y = 0$?",
            "opts": ["$e^{-x}(C_1\\cos 2x + C_2\\sin 2x)$", "$C_1e^{-x} + C_2e^{2x}$", "$e^{x}(C_1\\cos 2x + C_2\\sin 2x)$", "$C_1\\cos 5x + C_2\\sin 5x$"],
            "predict": "El discriminante $4 - 20$ es negativo: la solución oscila.",
            "hint": "Resuelve $r^2 + 2r + 5 = 0$.",
            "steps": [("Paso 1 · Raíces", "$r = \\dfrac{-2 \\pm \\sqrt{-16}}{2} = -1 \\pm 2i$.", ""),
                      ("Paso 2 · Solución", "$\\alpha = -1$, $\\beta = 2$: $e^{-x}(C_1\\cos 2x + C_2\\sin 2x)$.", "")],
            "ans": "a", "final": "$e^{-x}(C_1\\cos 2x + C_2\\sin 2x)$.",
            "wrong": "b) trata la parte real y la imaginaria como dos raíces reales. c) cambia el signo de la parte real. d) usa $\\beta = 5$ e ignora el término $2y'$.",
        },
        {
            "title": "¿Cuál no puede ser solución?", "diff": 3,
            "stmt": "Considere $y''' + Ay'' + By' + Cy = 0$, con A, B y C constantes. ¿Cuál de las siguientes NO puede ser solución para ningún valor de A, B y C?",
            "opts": ["$y = e^{2x} + xe^{2x}$", "$y = 1 + x + x^2$", "$y = \\sin x + e^{x}$", "$y = x^3 + 1$"],
            "predict": "Una ecuación de tercer orden tiene tres raíces características. Cuenta cuántas necesita cada alternativa.",
            "hint": "$x^k$ necesita la raíz 0 con multiplicidad $k + 1$.",
            "steps": [("Paso 1 · Contar raíces", "a) 2 doble (2 raíces). b) 0 triple (3). c) $\\pm i$ y 1 (3).", "Todas caben en tres."),
                      ("Paso 2 · La que no cabe", "d) $x^3$ exige la raíz 0 con multiplicidad 4.", "Necesita 1, x, x², x³ como soluciones: cuatro raíces.")],
            "ans": "d", "final": "$y = x^3 + 1$.",
            "wrong": "a) cabe con raíz 2 doble más cualquier otra raíz. b) es exactamente la raíz 0 triple ($y''' = 0$). c) sale de $(r - 1)(r^2 + 1) = 0$.",
        },
        {
            "title": "Enfriamiento de Newton", "diff": 2,
            "stmt": "Un café a 90 °C se deja en una sala a 20 °C y sigue la ley de enfriamiento de Newton. A los 10 minutos está a 55 °C. ¿A qué temperatura estará a los 20 minutos?",
            "opts": ["37,5 °C", "20,0 °C", "27,5 °C", "45,0 °C"],
            "predict": "La diferencia con la sala (70 °C) se redujo a la mitad en 10 minutos.",
            "hint": "$T - 20 = 70e^{-kt}$; no hace falta calcular k.",
            "steps": [("Paso 1 · Forma", "$T(t) = 20 + 70e^{-kt}$.", "Solución de $T' = -k(T - 20)$."),
                      ("Paso 2 · Usar el dato", "$55 - 20 = 35 = 70e^{-10k} \\Rightarrow e^{-10k} = 1/2$.", ""),
                      ("Paso 3 · A los 20 min", "$T = 20 + 70 \\cdot (1/2)^2 = 37{,}5$ °C.", "")],
            "ans": "a", "final": "37,5 °C.",
            "wrong": "b) supone enfriamiento lineal: bajó 35 °C en 10 minutos y bajaría otros 35. c) divide 55 por 2, como si la temperatura (y no la diferencia con la sala) se redujera a la mitad. d) toma la mitad de la temperatura inicial.",
        },
        {
            "title": "Sistema 2x2 con valores propios", "diff": 3,
            "stmt": "¿Cuál es la solución general de $\\mathbf x' = A\\mathbf x$ con $A = \\begin{pmatrix}1 & 2\\\\ 2 & 1\\end{pmatrix}$?",
            "opts": ["$c_1e^{3t}\\begin{pmatrix}1\\\\1\\end{pmatrix} + c_2e^{-t}\\begin{pmatrix}1\\\\-1\\end{pmatrix}$", "$c_1e^{3t}\\begin{pmatrix}1\\\\-1\\end{pmatrix} + c_2e^{-t}\\begin{pmatrix}1\\\\1\\end{pmatrix}$", "$c_1e^{t}\\begin{pmatrix}1\\\\2\\end{pmatrix} + c_2e^{t}\\begin{pmatrix}2\\\\1\\end{pmatrix}$", "$c_1e^{-3t}\\begin{pmatrix}1\\\\1\\end{pmatrix} + c_2e^{t}\\begin{pmatrix}1\\\\-1\\end{pmatrix}$"],
            "predict": "Basta multiplicar A por cada vector: tiene que dar el mismo vector por el número del exponente.",
            "hint": "$\\det(A - \\lambda I) = (1 - \\lambda)^2 - 4 = 0$.",
            "steps": [("Paso 1 · Valores propios", "$1 - \\lambda = \\pm 2 \\Rightarrow \\lambda = 3$ o $\\lambda = -1$.", ""),
                      ("Paso 2 · Vectores", "$A(1, 1) = (3, 3)$ y $A(1, -1) = (-1, 1)$.", "Se comprueba $A\\mathbf v = \\lambda\\mathbf v$ directamente.")],
            "ans": "a", "final": "$c_1e^{3t}(1, 1) + c_2e^{-t}(1, -1)$.",
            "wrong": "b) asigna cada vector al valor propio del otro. c) usa las columnas de A como vectores propios. d) cambia los signos de los valores propios.",
        },
    ],
    "trampas": [
        ("Concentración en vez de tasa en mezclas", "La sal que entra por minuto es concentración por caudal. Poner solo la concentración (0,3 en vez de 0,6) es la alternativa trampa más común."),
        ("Olvidar dividir por el volumen", "La concentración de salida es y/V. Si los caudales no son iguales, V cambia con el tiempo y la ecuación queda con $V_0 + (q_{in} - q_{out})t$ en el denominador."),
        ("Signo en enfriamiento", "Si T es mayor que el ambiente, T' tiene que ser negativo. $T' = k(A - T)$ y $T' = -k(T - A)$ son la misma ecuación; $T' = k(T - A)$ con $k &gt; 0$ hace que se aleje."),
        ("Coeficientes con x creen hacerla no lineal", "$\\sin(x)\\,y'$ o $e^xy$ son lineales. Lo que rompe la linealidad son productos o funciones de y."),
        ("Contar mal la multiplicidad", "$x^k e^{rx}$ necesita la raíz r con multiplicidad $k + 1$, no k. Un polinomio de grado k necesita la raíz 0 con multiplicidad $k + 1$."),
        ("Parte real con signo cambiado", "Con raíces $\\alpha \\pm \\beta i$, el factor es $e^{\\alpha x}$. Para $r^2 + 2r + 5$, $\\alpha = -1$: la solución decae."),
    ],
    "practica": [
        {"q": "La ecuación $y''' + x\\,y' = \\cos x$ es:",
         "opts": ["de tercer orden y lineal", "de tercer orden y no lineal", "de primer orden y lineal", "de segundo orden y no lineal"], "ans": "a",
         "fb": ["Correcta: la derivada más alta es y''' y el coeficiente x no rompe la linealidad.", "El término $x\\,y'$ es lineal: x es coeficiente.", "El orden lo da la derivada más alta.", "No aparece y''; y no hay productos de y."]},
        {"q": "Una población crece a una tasa proporcional a la población y a lo que le falta para llegar a la capacidad M. ¿Qué ecuación la describe?",
         "opts": ["$P' = kP(M - P)$", "$P' = k(M - P)$", "$P' = kP$", "$P' = kP^2M$"], "ans": "a",
         "fb": ["Correcta: es el modelo logístico, equivalente a $kMP(1 - P/M)$.", "Solo considera lo que falta, no la población.", "Crecimiento exponencial sin capacidad.", "No se estabiliza en M."]},
        {"q": "¿Cuál es la solución general de $y'' - 5y' + 6y = 0$?",
         "opts": ["$C_1e^{2x} + C_2e^{3x}$", "$C_1e^{-2x} + C_2e^{-3x}$", "$(C_1 + C_2x)e^{5x}$", "$C_1\\cos 6x + C_2\\sin 6x$"], "ans": "a",
         "fb": ["Correcta: $r^2 - 5r + 6 = (r - 2)(r - 3)$.", "Cambia el signo de las raíces.", "Trata −5 como raíz doble.", "Ignora el término $y'$ y toma 6 como frecuencia."]},
        {"q": "¿Cuál es la solución general de $y'' - 4y' + 4y = 0$?",
         "opts": ["$(C_1 + C_2x)e^{2x}$", "$C_1e^{2x} + C_2e^{-2x}$", "$C_1e^{2x}$", "$e^{2x}(C_1\\cos x + C_2\\sin x)$"], "ans": "a",
         "fb": ["Correcta: raíz doble r = 2, así que la segunda solución es $xe^{2x}$.", "Esas raíces son de $r^2 - 4 = 0$.", "Falta la segunda solución independiente.", "El discriminante es 0, no negativo."]},
        {"q": "¿Cuál es la solución general de $y'' + 9y = 0$?",
         "opts": ["$C_1\\cos 3x + C_2\\sin 3x$", "$C_1e^{3x} + C_2e^{-3x}$", "$C_1\\cos 9x + C_2\\sin 9x$", "$(C_1 + C_2x)e^{3x}$"], "ans": "a",
         "fb": ["Correcta: $r = \\pm 3i$.", "Esa es la solución de $y'' - 9y = 0$.", "La frecuencia es la raíz de 9.", "No hay raíz real doble."]},
        {"q": "¿Cuál es la solución general de $y' + \\dfrac{y}{x} = x^2$ para $x &gt; 0$?",
         "opts": ["$y = \\dfrac{x^3}{4} + \\dfrac{C}{x}$", "$y = \\dfrac{x^3}{3} + C$", "$y = \\dfrac{x^3}{4} + Cx$", "$y = x^3 + \\dfrac{C}{x}$"], "ans": "a",
         "fb": ["Correcta: $\\mu = x$, $(xy)' = x^3$, $xy = x^4/4 + C$.", "Integra $x^2$ e ignora el término $y/x$.", "Multiplica la constante por x en vez de dividir.", "Olvida dividir $x^4$ por 4 al integrar."]},
        {"q": "Para $y' = y(3 - y)$, ¿cuál equilibrio es estable?",
         "opts": ["y = 3", "y = 0", "Ambos", "Ninguno"], "ans": "a",
         "fb": ["Correcta: $f$ es positiva entre 0 y 3 y negativa sobre 3, así que las soluciones se acercan a 3.", "Cerca de 0, una solución positiva crece y se aleja.", "y = 0 es inestable.", "y = 3 atrae a las soluciones cercanas."]},
        {"q": "¿Cuál es una solución particular de $y'' + y = e^{2x}$?",
         "opts": ["$y_p = e^{2x}/5$", "$y_p = e^{2x}$", "$y_p = e^{2x}/4$", "$y_p = xe^{2x}$"], "ans": "a",
         "fb": ["Correcta: con $y_p = Ae^{2x}$, $4A + A = 1$.", "Da $5e^{2x}$, no $e^{2x}$.", "Olvida el término $y$.", "Solo se multiplica por x si 2 es raíz característica, y no lo es."]},
        {"q": "El sistema $\\mathbf x' = A\\mathbf x$ con $A = \\begin{pmatrix}0 & 1\\\\ -4 & 0\\end{pmatrix}$ tiene soluciones que:",
         "opts": ["oscilan sin crecer ni decaer", "decaen a cero", "crecen sin límite", "son constantes"], "ans": "a",
         "fb": ["Correcta: los valores propios son $\\pm 2i$, con parte real 0.", "Haría falta parte real negativa.", "Haría falta parte real positiva.", "Solo las soluciones de equilibrio (x = 0) son constantes."]},
        {"q": "¿Cuál es la solución de $y' = y^2$ con $y(0) = 1$?",
         "opts": ["$y = \\dfrac{1}{1 - x}$", "$y = e^{x}$", "$y = \\dfrac{1}{1 + x}$", "$y = 1 + x^2$"], "ans": "a",
         "fb": ["Correcta: $-1/y = x + C$, con $C = -1$.", "Resuelve $y' = y$.", "Error de signo al integrar $y^{-2}$.", "No cumple $y' = y^2$."]},
    ],
    "formulas": [
        ("Modelos", [
            ("$y' = c_{in}q_{in} - (y/V)q_{out}$", "mezcla en estanque", "mezcla homogénea"),
            ("$T' = -k(T - A)$", "enfriamiento de Newton", "$k &gt; 0$"),
            ("$P' = kP(1 - P/M)$", "logístico", "capacidad M"),
        ]),
        ("Primer orden", [
            ("$\\int dy/h(y) = \\int g(x)\\,dx$", "separable", "$y' = g(x)h(y)$"),
            ("$\\mu = e^{\\int p\\,dx}$", "factor integrante", "$y' + p(x)y = q(x)$"),
            ("$y = b/a + Ce^{-at}$", "lineal con coeficientes constantes", "$y' + ay = b$"),
        ]),
        ("Coeficientes constantes", [
            ("$C_1e^{r_1x} + C_2e^{r_2x}$", "raíces reales distintas", "$\\Delta &gt; 0$"),
            ("$(C_1 + C_2x)e^{rx}$", "raíz doble", "$\\Delta = 0$"),
            ("$e^{\\alpha x}(C_1\\cos\\beta x + C_2\\sin\\beta x)$", "raíces $\\alpha\\pm\\beta i$", "$\\Delta &lt; 0$"),
            ("$x^ke^{rx}$", "necesita r con multiplicidad k + 1", "orden ≥ k + 1"),
        ]),
        ("Sistemas", [
            ("$\\sum c_ie^{\\lambda_it}\\mathbf v_i$", "solución de $\\mathbf x' = A\\mathbf x$", "valores propios distintos"),
            ("$A\\mathbf v = \\lambda\\mathbf v$", "control de cada término", "siempre"),
        ]),
    ],
}
