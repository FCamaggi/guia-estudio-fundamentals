"""Unidad U1 · Cálculo I, II y III (M1). Fuente del fragmento unidades/u01-calculo.html."""
from gen_unit import eq

UNIT = {
    "id": "u01",
    "num": "C1-3",
    "title": "Cálculo I, II y III",
    "file": "u01-calculo.html",
    "module": 1,
    "weight": "10 preguntas de 30 en el módulo 1 (Cálculo I 2, Cálculo II 4, Cálculo III 4) · unos 50 minutos",
    "registro_ej": ["Guía 1'2027 P4", "Integrales múltiples", "Concepto: los límites de la integral interior no calzaban con el orden dx dy", "Los límites de la integral de adentro pueden depender solo de la variable de afuera"],
    "mapa": {
        "key": "Las preguntas de Cálculo del Fundamentals son de reconocer más que de calcular largo: qué gráfico corresponde a una fórmula, dónde es cóncava una función, qué integral representa un área o un volumen, si una integral impropia converge, cuál es la recta o el plano, hacia dónde crece más una función. Muchas veces basta plantear bien y descartar; casi nunca hace falta terminar una integral difícil.",
        "goals": [
            "Asociar un gráfico con su fórmula usando intersecciones, asíntotas y monotonía.",
            "Usar la primera y la segunda derivada para crecimiento, extremos, concavidad e inflexión.",
            "Plantear áreas entre curvas y volúmenes de revolución, y decidir si una integral impropia o una serie converge.",
            "Escribir la ecuación de una recta o un plano en el espacio a partir de puntos y vectores.",
            "Plantear integrales dobles con los límites correctos y calcular volúmenes y centros de masa.",
            "Calcular el gradiente, la derivada direccional y reconocer curvas de nivel.",
        ],
        "exam": [
            "Cálculo I (2 preguntas): reconocer el gráfico de una función exponencial, logarítmica o racional; concavidad, extremos o asíntotas.",
            "Cálculo II (4): área entre curvas o cuál integral la representa, convergencia de una integral impropia o serie, recta o plano en el espacio, volumen de revolución.",
            "Cálculo III (4): cuál integral doble representa un volumen (orden y límites), centro de masa de una lámina, derivada direccional o dirección de mayor crecimiento, curvas de nivel.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P1 a P5 y Guía 2'2026 P1 a P5 (en tu repo privado).",
        ],
        "extra": '<details class="prereq"><summary>Derivadas e integrales que no conviene buscar</summary><p>$(e^{ax})\' = ae^{ax}$, $(\\ln x)\' = 1/x$, $(x^n)\' = nx^{n-1}$, regla del producto y del cociente, regla de la cadena. $\\int x^n dx = x^{n+1}/(n+1)$, $\\int dx/x = \\ln|x|$, $\\int e^{ax}dx = e^{ax}/a$, por partes $\\int u\\,dv = uv - \\int v\\,du$. Están en el Handbook (Derivatives, p. 48, e Indefinite Integrals, p. 49), pero buscarlas toma tiempo.</p></details>',
    },
    "teoria": [
        {
            "title": "Reconocer el gráfico de una función",
            "body": r"""<p>Cuando la pregunta muestra un gráfico y pide la fórmula, no hace falta graficar las cuatro alternativas: basta revisar tres datos del gráfico contra cada fórmula.</p>
<ol><li><b>Un punto fácil:</b> ¿pasa por el origen?, ¿cuánto vale en $x = 0$? Evalúa cada alternativa en ese punto.</li>
<li><b>Asíntotas:</b> una exponencial $a + be^{-x}$ tiende a $a$ cuando $x\to\infty$; un logaritmo $\ln(x - c)$ tiene asíntota vertical en $x = c$ y no tiene asíntota horizontal; una racional $\frac{p(x)}{q(x)}$ tiene asíntotas verticales donde $q = 0$.</li>
<li><b>Dominio y monotonía:</b> $\ln$ y $\sqrt{\ }$ no existen a la izquierda de cierto punto; si el gráfico sigue hacia $x \to -\infty$, descártalas.</li></ol>"""
            + eq("Asíntotas", r"x = c \text{ vertical si } \lim_{x\to c} f(x) = \pm\infty,\qquad y = L \text{ horizontal si } \lim_{x\to\pm\infty} f(x) = L",
                 "Para una racional con el mismo grado arriba y abajo, $L$ es el cociente de los coeficientes principales: $\\frac{2x+1}{x-3} \\to 2$.")
            + r"""<div class="why"><b>Atajo:</b> $1 - e^{-x}$ vale 0 en el origen, crece y se acerca a 1; $e^{-x}$ vale 1 y baja a 0; $\ln(x+1)$ vale 0 en el origen pero crece sin límite y no existe para $x \le -1$. Esas tres formas aparecen una y otra vez.</div>""",
            "hb": "Mathematics: Logarithms (p. 35) y Conic Sections (p. 43 a 45) para formas típicas.",
        },
        {
            "title": "Derivadas: crecimiento, extremos y concavidad",
            "body": r"""<ul><li>$f' &gt; 0$: crece; $f' &lt; 0$: decrece. Un punto crítico ($f' = 0$) es máximo si $f'$ pasa de + a −, mínimo si pasa de − a +.</li>
<li>$f'' &gt; 0$: cóncava hacia arriba (forma de U); $f'' &lt; 0$: cóncava hacia abajo. Un punto de inflexión es donde $f''$ cambia de signo.</li>
<li>Criterio de la segunda derivada: si $f'(c) = 0$ y $f''(c) &lt; 0$, es máximo local; si $f''(c) &gt; 0$, mínimo local.</li></ul>"""
            + eq("Reglas que más se usan", r"(uv)' = u'v + uv',\qquad \left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2},\qquad \big(f(g(x))\big)' = f'(g(x))\,g'(x)")
            + r"""<p><b>Ejemplo de forma:</b> para $g(x) = \frac{\ln x}{x}$, $g'' = \frac{2\ln x - 3}{x^3}$, que cambia de signo en $\ln x = 3/2$, o sea $x = e^{3/2}$. Factorizar la segunda derivada y estudiar el signo de cada factor es más rápido que probar puntos.</p>
<div class="why"><b>Cuidado:</b> $f'' = 0$ en un punto no basta para que sea inflexión: tiene que cambiar de signo. $f(x) = x^4$ tiene $f''(0) = 0$ y no tiene inflexión.</div>""",
            "hb": "Differential Calculus: Test for a Maximum, Minimum y Point of Inflection (p. 45) y tabla de Derivatives (p. 48).",
        },
        {
            "title": "Áreas entre curvas y volúmenes de revolución",
            "body": r"""<p>Para el área entre dos curvas: (1) encuentra dónde se cortan, (2) decide cuál va arriba en cada tramo, (3) integra arriba menos abajo.</p>"""
            + eq("Área", r"A = \int_a^b \big(f_{\text{arriba}}(x) - f_{\text{abajo}}(x)\big)\,dx = \int_a^b |f(x) - g(x)|\,dx",
                 "Si las curvas se cruzan dentro del intervalo, hay que partir la integral. Integrar $f - g$ sin valor absoluto entre dos cruces puede dar 0 aunque el área no sea 0.")
            + r"""<p>A veces conviene integrar en $y$: para la región entre $y = \sqrt x$, $y = x - 2$ y el eje X, con $x$ escrito en función de $y$ el área es $\int_0^2 \big((y + 2) - y^2\big)dy$, una sola integral en vez de dos.</p>"""
            + eq("Volumen de revolución", r"\text{Discos (eje X): } V = \pi\int_a^b f(x)^2\,dx,\qquad \text{Cascarones (eje Y): } V = 2\pi\int_a^b x\,f(x)\,dx",
                 "Con dos curvas, los discos se vuelven arandelas: $\\pi\\int (R^2 - r^2)\\,dx$, con radio exterior $R$ e interior $r$.")
            + r"""<div class="why"><b>Control rápido:</b> un área siempre es positiva. Si la región es simétrica (por ejemplo entre $y = x^3$ e $y = x$ en $[-1, 1]$), el área total es el doble de la mitad, y $\int_{-1}^{1}(x^3 - x)\,dx = 0$ es la alternativa trampa.</div>""",
            "hb": "Integral Calculus (p. 47), Indefinite Integrals (p. 49) y Mensuration of Areas and Volumes (p. 39 a 42) para comprobar con figuras conocidas.",
        },
        {
            "title": "Integrales impropias y series",
            "body": r"""<p>Una integral impropia converge si el límite existe y es finito. Casi todas las preguntas se reducen a compararla con una integral $p$.</p>"""
            + eq("Criterio p", r"\int_1^\infty \frac{dx}{x^p} \text{ converge} \iff p &gt; 1,\qquad \int_0^1 \frac{dx}{x^p} \text{ converge} \iff p &lt; 1,\qquad \sum_{n\ge1}\frac{1}{n^p} \text{ converge} \iff p &gt; 1",
                 "Un logaritmo en el numerador no cambia el resultado en el infinito: $\\int_1^\\infty \\frac{\\ln x}{x^p}dx$ converge exactamente cuando $p &gt; 1$.")
            + r"""<ul><li><b>Geométrica:</b> $\sum ar^n$ converge si $|r| &lt; 1$, y vale $\frac{a}{1-r}$ desde $n = 0$.</li>
<li><b>Comparación al límite:</b> si $a_n$ se comporta como $1/n^p$ para $n$ grande, converge si y solo si $p &gt; 1$. Ejemplo: $\frac{n}{n^2 + 1} \sim \frac1n$ diverge; $\frac{n}{n^3 + 1} \sim \frac{1}{n^2}$ converge.</li>
<li><b>Razón:</b> si $|a_{n+1}/a_n| \to L &lt; 1$ converge, si $L &gt; 1$ diverge. Útil con factoriales y potencias $n$.</li>
<li><b>Término general:</b> si $a_n \not\to 0$, diverge. Pero $a_n \to 0$ no garantiza convergencia: la armónica $\sum 1/n$ diverge.</li></ul>""",
            "hb": "Progression and Series y Properties of Series (p. 50).",
        },
        {
            "title": "Rectas y planos en el espacio",
            "body": r"""<p>Una <b>recta</b> se define con un punto $P_0$ y un vector director $\mathbf v$. Un <b>plano</b> se define con un punto y un vector normal $\mathbf n$.</p>"""
            + eq("Recta y plano", r"(x, y, z) = (x_0, y_0, z_0) + t\,(v_1, v_2, v_3),\qquad n_1(x - x_0) + n_2(y - y_0) + n_3(z - z_0) = 0",
                 "Recta por dos puntos A y B: director $\\mathbf v = B - A$. Plano por tres puntos: normal $\\mathbf n = \\overrightarrow{AB} \\times \\overrightarrow{AC}$.")
            + r"""<ul><li>Recta paralela a un vector: usa ese vector como director. Recta perpendicular a un plano: usa la normal del plano como director.</li>
<li>Plano perpendicular a una recta: usa el director de la recta como normal.</li>
<li>Dos planos son paralelos si sus normales son paralelas; perpendiculares si $\mathbf n_1\cdot\mathbf n_2 = 0$.</li></ul>"""
            + eq("Producto punto, cruz y distancia punto-plano", r"\mathbf a\cdot\mathbf b = |\mathbf a||\mathbf b|\cos\theta,\qquad \mathbf a\times\mathbf b \perp \mathbf a,\mathbf b,\qquad d = \frac{|n_1x_1 + n_2y_1 + n_3z_1 + d_0|}{|\mathbf n|}",
                 "En la distancia, el plano está escrito como $n_1x + n_2y + n_3z + d_0 = 0$.")
            + r"""<div class="why"><b>Control rápido:</b> en $t = 0$ la paramétrica correcta tiene que dar el punto pedido, y los coeficientes de $t$ tienen que ser el vector pedido (o un múltiplo). Eso descarta alternativas en segundos.</div>""",
            "hb": "Vectors (p. 59) para producto punto y cruz; Straight Line (p. 35) para el caso plano.",
        },
        {
            "title": "Integrales dobles: límites, volúmenes y centros de masa",
            "body": r"""<p>La pregunta típica no pide calcular, sino elegir la integral bien planteada. La regla: <b>los límites de la integral de afuera son constantes, y los de adentro pueden depender solo de la variable de afuera</b>.</p>
<ul><li>En $\int_a^b\int_{g_1(x)}^{g_2(x)} f\,dy\,dx$ la integral de adentro es en $y$, con límites en función de $x$.</li>
<li>En $\int_c^d\int_{h_1(y)}^{h_2(y)} f\,dx\,dy$ la de adentro es en $x$, con límites en función de $y$.</li>
<li>Para el triángulo $x \ge 0$, $y \ge 0$, $x + y \le 1$: $\int_0^1\int_0^{1-x} \cdots\,dy\,dx$ o $\int_0^1\int_0^{1-y} \cdots\,dx\,dy$. Una integral con límites $1 - y$ y diferencial interior $dy$ está mal planteada.</li></ul>"""
            + eq("Volumen, área y centro de masa", r"V = \iint_D f(x,y)\,dA,\qquad A = \iint_D dA,\qquad \bar x = \frac{1}{M}\iint_D x\,\rho\,dA,\quad \bar y = \frac{1}{M}\iint_D y\,\rho\,dA",
                 "$M = \\iint_D \\rho\\,dA$. Con densidad constante, el centro de masa es el centroide y $\\rho$ se cancela.")
            + r"""<p><b>Coordenadas polares:</b> $x = r\cos\theta$, $y = r\sin\theta$, $dA = r\,dr\,d\theta$. Útiles para discos y sectores; el factor $r$ es lo que más se olvida.</p>
<div class="why"><b>Control rápido:</b> el centro de masa está dentro de la región y más cerca de donde hay más área. Para la región bajo $y = 1 - x^2$ en el primer cuadrante, hay más área cerca del eje Y y abajo, así que $\bar x &lt; 1/2$ y $\bar y &lt; 1/2$.</div>""",
            "hb": "Integral Calculus (p. 47) y, en Statics, Centroids of Masses, Areas, Lengths, and Volumes (p. 108).",
        },
        {
            "title": "Gradiente, derivada direccional y curvas de nivel",
            "body": r"""<p>El gradiente junta las derivadas parciales. Apunta hacia donde la función crece más rápido, y su magnitud es esa tasa máxima.</p>"""
            + eq("Gradiente y derivada direccional", r"\nabla f = \left(\frac{\partial f}{\partial x}, \frac{\partial f}{\partial y}, \frac{\partial f}{\partial z}\right),\qquad D_{\mathbf u}f = \nabla f\cdot\frac{\mathbf u}{|\mathbf u|}",
                 "La dirección tiene que ser unitaria: divide el vector por su norma. La derivada direccional máxima vale $|\\nabla f|$ y la mínima $-|\\nabla f|$.")
            + r"""<ul><li><b>Mayor crecimiento:</b> la dirección de $\nabla f$ en el punto. <b>Mayor decrecimiento:</b> $-\nabla f$.</li>
<li><b>Curvas de nivel</b> de $f(x, y)$: el conjunto $f(x,y) = k$. Para $x^2 + y^2$ son circunferencias, para $x^2 + 4y^2$ elipses, para $xy$ hipérbolas, para $ax + by$ rectas paralelas.</li>
<li>El gradiente es perpendicular a la curva de nivel que pasa por el punto.</li></ul>
<div class="why"><b>Trampa clásica:</b> $f(x,y,z) = x^2 + y^2 + 2z$ en el origen tiene $\nabla f = (0, 0, 2)$. En la dirección $(1,1,1)$, $D_{\mathbf u}f = 2/\sqrt3$. La alternativa sin normalizar da 2, y la que suma las derivadas sin evaluar da otro número.</div>""",
            "hb": "Vectors, Gradient, Divergence, and Curl (p. 59) y The Partial Derivative (p. 45).",
        },
    ],
    "ejemplos": [
        {
            "title": "Fórmula de un gráfico", "diff": 1,
            "stmt": "Una función pasa por el origen, es creciente en todo $\\mathbb R$ y se acerca a la recta $y = 2$ cuando $x \\to \\infty$. ¿Cuál puede ser su expresión?",
            "opts": ["$f(x) = 2 - 2e^{-x}$", "$f(x) = 2e^{-x}$", "$f(x) = \\ln(x + 1)$", "$f(x) = 2 - \\dfrac{1}{x}$"],
            "predict": "Revisa primero f(0) en cada alternativa.",
            "hint": "Valor en 0, dominio y límite en el infinito.",
            "steps": [("Paso 1 · Valor en 0", "$2 - 2e^0 = 0$, $2e^0 = 2$, $\\ln 1 = 0$, y $2 - 1/x$ no está definida en 0.", "Descarta b) y d)."),
                      ("Paso 2 · Asíntota", "$2 - 2e^{-x} \\to 2$; $\\ln(x+1) \\to \\infty$.", "El logaritmo no tiene asíntota horizontal y además no existe para $x \\le -1$.")],
            "ans": "a", "final": "$f(x) = 2 - 2e^{-x}$.",
            "wrong": "b) vale 2 en el origen y decrece. c) pasa por el origen pero no tiene asíntota horizontal. d) no está definida en x = 0.",
        },
        {
            "title": "Concavidad con la segunda derivada", "diff": 2,
            "stmt": "Sea $f(x) = x\\,e^{-x}$. ¿En qué intervalo es cóncava hacia abajo?",
            "opts": ["$(-\\infty, 2)$", "$(2, \\infty)$", "$(-\\infty, 1)$", "$(1, \\infty)$"],
            "predict": "El punto crítico (x = 1) y el de inflexión (x = 2) son distintos: no los confundas.",
            "hint": "Deriva dos veces con la regla del producto y factoriza $e^{-x}$.",
            "steps": [("Paso 1 · Primera derivada", "$f' = e^{-x} - xe^{-x} = (1 - x)e^{-x}$.", ""),
                      ("Paso 2 · Segunda derivada", "$f'' = -e^{-x} - (1 - x)e^{-x} = (x - 2)e^{-x}$.", "Producto de $(1-x)$ por $e^{-x}$."),
                      ("Paso 3 · Signo", "$e^{-x} &gt; 0$ siempre, así que $f'' &lt; 0$ cuando $x &lt; 2$.", "Cóncava hacia abajo es $f'' &lt; 0$.")],
            "ans": "a", "final": "$(-\\infty, 2)$.",
            "wrong": "b) es donde es cóncava hacia arriba. c) y d) usan el punto crítico x = 1, que viene de $f'$, no de $f''$.",
        },
        {
            "title": "Área entre una parábola y una recta", "diff": 1,
            "stmt": "¿Cuál es el área de la región encerrada por $y = x^2$ e $y = 2x$?",
            "opts": ["4/3", "8/3", "4", "2/3"],
            "predict": "Las curvas se cortan en x = 0 y x = 2. El área tiene que ser menor que la del triángulo bajo la recta (4).",
            "hint": "Entre 0 y 2, ¿cuál está arriba?",
            "steps": [("Paso 1 · Cortes", "$x^2 = 2x \\Rightarrow x = 0$ o $x = 2$.", ""),
                      ("Paso 2 · Arriba menos abajo", "En $x = 1$: $2x = 2 &gt; x^2 = 1$, la recta va arriba.", ""),
                      ("Paso 3 · Integrar", "$\\int_0^2 (2x - x^2)\\,dx = 4 - 8/3 = 4/3$.", "")],
            "ans": "a", "final": "4/3.",
            "wrong": "b) es solo el área bajo la parábola. c) es solo el área bajo la recta. d) es la mitad del resultado.",
        },
        {
            "title": "Volumen por discos", "diff": 2,
            "stmt": "La región bajo $y = \\sqrt x$ entre $x = 0$ y $x = 4$ gira alrededor del eje X. ¿Cuál es el volumen del sólido?",
            "opts": ["$8\\pi$", "$16\\pi/3$", "$64\\pi/3$", "$128\\pi/5$"],
            "predict": "Con discos se integra el radio al cuadrado, y aquí el cuadrado de $\\sqrt x$ es simplemente $x$.",
            "hint": "$V = \\pi\\int_0^4 f(x)^2\\,dx$.",
            "steps": [("Paso 1 · Radio", "El radio de cada disco es $\\sqrt x$, su área $\\pi x$.", ""),
                      ("Paso 2 · Integrar", "$\\pi\\int_0^4 x\\,dx = \\pi\\cdot 8 = 8\\pi$.", "")],
            "ans": "a", "final": "$8\\pi$.",
            "wrong": "b) es $\\pi$ por el área de la región ($16/3$), sin elevar al cuadrado. c) usa $x^2$ como radio al cuadrado. d) gira en torno al eje Y con cascarones ($2\\pi\\int_0^4 x\\sqrt x\\,dx$): es otro sólido.",
        },
        {
            "title": "¿Cuál serie converge?", "diff": 2,
            "stmt": "¿Cuál de las siguientes series converge?",
            "opts": ["$\\sum_{n\\ge1} \\dfrac{n}{n^2 + 1}$", "$\\sum_{n\\ge1} \\dfrac{1}{\\sqrt n}$", "$\\sum_{n\\ge1} \\left(\\dfrac{2}{3}\\right)^n$", "$\\sum_{n\\ge1} (1{,}1)^n$"],
            "predict": "Busca la que se parezca a una geométrica con razón menor que 1 o a una serie p con p mayor que 1.",
            "hint": "Compara cada término con $1/n^p$ o con $r^n$.",
            "steps": [("Paso 1 · Comparar", "a) se comporta como $1/n$ (p = 1); b) es p = 1/2.", "Ambas divergen."),
                      ("Paso 2 · Geométricas", "c) tiene $r = 2/3 &lt; 1$ y converge (suma 2); d) tiene $r = 1{,}1 &gt; 1$ y diverge.", "")],
            "ans": "c", "final": "$\\sum (2/3)^n$.",
            "wrong": "a) su término tiende a 0, pero como $1/n$: diverge igual que la armónica. b) serie p con p = 1/2 ≤ 1. d) el término ni siquiera tiende a 0.",
        },
        {
            "title": "Plano perpendicular a una recta", "diff": 2,
            "stmt": "¿Cuál es la ecuación del plano que pasa por $P(1, 0, 2)$ y es perpendicular a la recta $x = 1 + 2t$, $y = 3 - t$, $z = t$?",
            "opts": ["$2x - y + z = 4$", "$2x - y + z = 0$", "$x + 2z = 5$", "$2x + y + z = 5$"],
            "predict": "El director de la recta es la normal del plano; después basta revisar que P cumpla la ecuación.",
            "hint": "Normal $\\mathbf n = (2, -1, 1)$.",
            "steps": [("Paso 1 · Normal", "El director de la recta es $(2, -1, 1)$: los coeficientes de t.", "Perpendicular a la recta significa que la recta es normal al plano."),
                      ("Paso 2 · Ecuación", "$2(x - 1) - (y - 0) + (z - 2) = 0 \\Rightarrow 2x - y + z = 4$.", ""),
                      ("Paso 3 · Control", "$2(1) - 0 + 2 = 4$. ✓", "")],
            "ans": "a", "final": "$2x - y + z = 4$.",
            "wrong": "b) tiene la normal correcta pero pasa por el origen, no por P. c) usa el punto P como normal. d) cambia el signo de la componente y; P da 4, no 5.",
        },
        {
            "title": "Cambiar el orden de integración", "diff": 2,
            "stmt": "La región D está limitada por $y = x^2$ e $y = 1$. ¿Cuál integral representa $\\iint_D f\\,dA$ con el orden $dx\\,dy$?",
            "opts": ["$\\int_0^1\\int_{-\\sqrt y}^{\\sqrt y} f\\,dx\\,dy$", "$\\int_{-1}^{1}\\int_{x^2}^{1} f\\,dx\\,dy$", "$\\int_0^1\\int_0^{\\sqrt y} f\\,dx\\,dy$", "$\\int_0^1\\int_{y^2}^{1} f\\,dx\\,dy$"],
            "predict": "Con dx adentro, los límites interiores son funciones de y, y los exteriores son números.",
            "hint": "Para un y fijo entre 0 y 1, ¿entre qué valores de x estás dentro de la región?",
            "steps": [("Paso 1 · Rango de y", "La región va de $y = 0$ (vértice de la parábola) a $y = 1$.", ""),
                      ("Paso 2 · Para y fijo", "$x^2 \\le y \\Rightarrow -\\sqrt y \\le x \\le \\sqrt y$.", "Despejar x de la parábola da dos ramas.")],
            "ans": "a", "final": "$\\int_0^1\\int_{-\\sqrt y}^{\\sqrt y} f\\,dx\\,dy$.",
            "wrong": "b) los límites interiores dependen de x pero el diferencial interior es dx: está mal planteada (sería correcta con dy dx). c) solo cubre la mitad derecha. d) invierte la parábola.",
        },
        {
            "title": "Derivada direccional", "diff": 3,
            "stmt": "Sea $f(x, y) = x^2y + y^3$. ¿Cuál es la derivada direccional de f en el punto (1, 2) en la dirección del vector $(3, 4)$?",
            "opts": ["12,8", "64", "13,6", "17"],
            "predict": "El vector (3, 4) tiene norma 5: hay que dividir por 5. La respuesta no puede superar $|\\nabla f|$.",
            "hint": "Gradiente en el punto, producto punto con el unitario.",
            "steps": [("Paso 1 · Gradiente", "$\\nabla f = (2xy,\\ x^2 + 3y^2) = (4,\\ 13)$ en (1, 2).", ""),
                      ("Paso 2 · Unitario", "$\\mathbf u = (3, 4)/5$.", ""),
                      ("Paso 3 · Producto punto", "$(4 \\cdot 3 + 13 \\cdot 4)/5 = 64/5 = 12{,}8$.", "")],
            "ans": "a", "final": "12,8.",
            "wrong": "b) no normaliza la dirección. c) es $|\\nabla f|$, la derivada direccional máxima. d) suma las componentes del gradiente.",
        },
    ],
    "trampas": [
        ("Confundir punto crítico con punto de inflexión", "Los puntos críticos salen de $f' = 0$; los de inflexión, de donde $f''$ cambia de signo. Las alternativas trampa usan el valor equivocado."),
        ("Integrar f − g a través de un cruce", "Si las curvas se cruzan dentro del intervalo, $\\int (f - g)$ resta áreas y puede dar 0. Para el área hay que partir o usar valor absoluto."),
        ("Olvidar elevar al cuadrado en discos", "El volumen por discos es $\\pi\\int f^2$, no $\\pi\\int f$. Esa alternativa casi siempre está."),
        ("Creer que término a 0 basta para converger", "$\\sum 1/n$ diverge aunque $1/n \\to 0$. Tener un logaritmo en el numerador tampoco cambia el criterio p."),
        ("Límites interiores con la variable equivocada", "En $\\int\\int \\cdots\\,dx\\,dy$, los límites de adentro dependen de y. Si dependen de x, la integral está mal planteada aunque la región parezca la misma."),
        ("No normalizar la dirección", "La derivada direccional usa un vector unitario. Sin dividir por la norma el resultado sale multiplicado por $|\\mathbf u|$."),
        ("Punto y vector cambiados en una recta", "En $P_0 + t\\mathbf v$, el término constante es el punto y el coeficiente de t es el director. Las alternativas trampa intercambian signos o quitan el punto."),
    ],
    "practica": [
        {"q": "¿Cuál es la derivada de $f(x) = \\ln(x^2 + 1)$ en $x = 1$?",
         "opts": ["1", "1/2", "2", "ln 2"], "ans": "a",
         "fb": ["Correcta: $f' = 2x/(x^2+1) = 2/2 = 1$.", "Olvida la derivada interior $2x$.", "Usa solo la derivada interior.", "Es el valor de la función, no de su derivada."]},
        {"q": "¿Cuáles son las asíntotas de $f(x) = \\dfrac{2x + 1}{x - 3}$?",
         "opts": ["Vertical x = 3 y horizontal y = 2", "Vertical x = −1/2 y horizontal y = 2", "Vertical x = 3 y horizontal y = 0", "Vertical x = 3 y sin horizontal"], "ans": "a",
         "fb": ["Correcta: el denominador se anula en 3 y los grados son iguales, con cociente 2/1.", "−1/2 es donde se anula el numerador: ahí la función vale 0.", "y = 0 sería si el grado de abajo fuera mayor.", "Con grados iguales siempre hay asíntota horizontal."]},
        {"q": "¿Cuánto vale $\\int_1^\\infty \\dfrac{\\ln x}{x^2}\\,dx$?",
         "opts": ["1", "Diverge", "1/2", "e"], "ans": "a",
         "fb": ["Correcta: por partes, $[-\\ln x/x - 1/x]_1^\\infty = 0 - (0 - 1) = 1$.", "Converge: es del tipo $\\ln x/x^p$ con p = 2 &gt; 1.", "Error al integrar por partes.", "No hay razón para que aparezca e."]},
        {"q": "¿Cuál es una ecuación paramétrica de la recta que pasa por A(1, 2, 0) y B(3, 1, 4)?",
         "opts": ["$(1, 2, 0) + t(2, -1, 4)$", "$(1, 2, 0) + t(3, 1, 4)$", "$(2, -1, 4) + t(1, 2, 0)$", "$(1, 2, 0) + t(4, 3, 4)$"], "ans": "a",
         "fb": ["Correcta: director $B - A = (2, -1, 4)$ y punto A.", "Usa B como director; esa recta no pasa por B.", "Intercambia punto y director.", "Suma A + B en vez de restar."]},
        {"q": "¿Cuál es el área entre la parábola $y = 4 - x^2$ y el eje X?",
         "opts": ["32/3", "16/3", "8", "64/3"], "ans": "a",
         "fb": ["Correcta: $\\int_{-2}^{2}(4 - x^2)\\,dx = 16 - 16/3 = 32/3$.", "Es solo la mitad (de 0 a 2).", "Toma la mitad del rectángulo de 4 por 4 que encierra la parábola; el segmento parabólico ocupa 2/3 de ese rectángulo, no la mitad.", "Es el doble del área."]},
        {"q": "La región bajo $y = x$ entre $x = 0$ y $x = 2$ gira en torno al eje X. ¿Cuál es el volumen?",
         "opts": ["$8\\pi/3$", "$2\\pi$", "$4\\pi$", "$16\\pi/3$"], "ans": "a",
         "fb": ["Correcta: $\\pi\\int_0^2 x^2\\,dx = 8\\pi/3$, el volumen de un cono de radio 2 y altura 2.", "Es $\\pi$ por el área del triángulo; falta elevar al cuadrado.", "Integra $x$ en vez de $x^2$ y multiplica por $2\\pi$.", "Usa cascarones en torno al eje Y ($2\\pi\\int_0^2 x\\cdot x\\,dx$): es el volumen de otro sólido."]},
        {"q": "¿Cuál es el centro de masa de una lámina de densidad constante con forma de triángulo de vértices (0, 0), (2, 0) y (0, 2)?",
         "opts": ["(2/3, 2/3)", "(1, 1)", "(1/3, 1/3)", "(4/3, 4/3)"], "ans": "a",
         "fb": ["Correcta: es el promedio de los vértices, (0 + 2 + 0)/3 en cada coordenada.", "Es el punto medio de la hipotenusa, que queda en el borde.", "Usa los vértices de un triángulo de catetos 1.", "Queda fuera del triángulo: x + y = 8/3 &gt; 2."]},
        {"q": "¿Qué forma tienen las curvas de nivel $f(x,y) = k$, con $k &gt; 0$, de $f(x, y) = x^2 + 4y^2$?",
         "opts": ["Elipses centradas en el origen", "Circunferencias centradas en el origen", "Hipérbolas", "Rectas paralelas"], "ans": "a",
         "fb": ["Correcta: $x^2/k + y^2/(k/4) = 1$, con semiejes distintos.", "Serían circunferencias si los coeficientes de $x^2$ e $y^2$ fueran iguales.", "Las hipérbolas aparecen con signos distintos o con $xy$.", "Las rectas aparecen con funciones lineales."]},
        {"q": "Sea $f(x, y) = x^2y$. ¿En qué dirección crece más rápido f en el punto (1, −1)?",
         "opts": ["(−2, 1)", "(2, 1)", "(2, −1)", "(1, −1)"], "ans": "a",
         "fb": ["Correcta: $\\nabla f = (2xy, x^2) = (-2, 1)$.", "Olvida el signo de y en $2xy$.", "Es $-\\nabla f$, la dirección de mayor decrecimiento.", "Es el punto, no el gradiente."]},
        {"q": "¿Cuánto vale $\\int_0^1\\int_0^2 (x + y)\\,dy\\,dx$?",
         "opts": ["3", "2", "4", "1,5"], "ans": "a",
         "fb": ["Correcta: la integral interior da $2x + 2$ y luego $\\int_0^1 (2x + 2)\\,dx = 1 + 2 = 3$.", "Integra solo la parte en y.", "Usa 2 como límite de las dos integrales.", "Es el resultado dividido por el área del rectángulo (el promedio de x + y)."]},
    ],
    "formulas": [
        ("Cálculo I", [
            ("$f' &gt; 0$ / $f' &lt; 0$", "crece / decrece", "en un intervalo"),
            ("$f'' &gt; 0$ / $f'' &lt; 0$", "cóncava hacia arriba / abajo", "inflexión si $f''$ cambia de signo"),
            ("$\\lim_{x\\to\\pm\\infty} f = L$", "asíntota horizontal y = L", "límite finito"),
        ]),
        ("Cálculo II", [
            ("$\\int_a^b (f - g)\\,dx$", "área entre curvas", "f arriba de g en todo el intervalo"),
            ("$\\pi\\int_a^b f^2\\,dx$", "volumen por discos, eje X", "región pegada al eje"),
            ("$2\\pi\\int_a^b x f\\,dx$", "volumen por cascarones, eje Y", "$x \\ge 0$"),
            ("$\\int_1^\\infty x^{-p}dx$, $\\sum n^{-p}$", "convergen", "$p &gt; 1$"),
            ("$\\sum_{n\\ge0} ar^n = a/(1-r)$", "serie geométrica", "$|r| &lt; 1$"),
            ("$P_0 + t\\mathbf v$", "recta en el espacio", "$\\mathbf v$ director"),
            ("$\\mathbf n\\cdot(X - P_0) = 0$", "plano", "$\\mathbf n$ normal"),
        ]),
        ("Cálculo III", [
            ("$\\iint_D f\\,dA$", "volumen bajo $z = f$", "$f \\ge 0$ en D"),
            ("$\\bar x = \\frac1M\\iint x\\rho\\,dA$", "centro de masa", "$M = \\iint\\rho\\,dA$"),
            ("$dA = r\\,dr\\,d\\theta$", "polares", "regiones circulares"),
            ("$\\nabla f = (f_x, f_y, f_z)$", "dirección de mayor crecimiento", "f diferenciable"),
            ("$D_{\\mathbf u}f = \\nabla f\\cdot\\mathbf u$", "derivada direccional", "$|\\mathbf u| = 1$"),
        ]),
    ],
}
