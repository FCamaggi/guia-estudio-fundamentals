"""Unidad U4 · Probabilidades y Estadística (M1). Fuente del fragmento unidades/u04-probabilidades.html."""
from gen_unit import eq

UNIT = {
    "id": "u04",
    "num": "PE",
    "title": "Probabilidades y Estadística",
    "file": "u04-probabilidades.html",
    "module": 1,
    "weight": "12 preguntas de 30 en el módulo 1 · unos 60 minutos",
    "registro_ej": ["Guía 2'2026 P14", "Intervalos de confianza", "Cálculo: usé z = 1,96 en un intervalo de 90 %", "90 % usa 1,645; 95 % usa 1,96; 99 % usa 2,576"],
    "mapa": {
        "key": "Probabilidades y Estadística es el ramo que más pesa en el módulo 1: 12 de las 30 preguntas. Casi todas se resuelven con una fórmula y la calculadora, y el enunciado muchas veces entrega la fórmula. Lo que da puntos es reconocer el tipo de pregunta en el primer minuto (probabilidad total, normal, Poisson, densidad conjunta, intervalo, chi cuadrado o regresión) y saber dónde está la tabla en el Handbook.",
        "goals": [
            "Calcular probabilidades con complemento, probabilidad condicional, probabilidad total y Bayes.",
            "Usar una densidad para sacar probabilidades, esperanza y varianza; estandarizar una normal y leer la tabla.",
            "Reconocer un proceso de Poisson y calcular la probabilidad de un conteo o de un tiempo de espera.",
            "Obtener una densidad marginal o condicional desde una densidad conjunta.",
            "Construir intervalos de confianza para una media y una proporción, y decidir un test chi cuadrado de bondad de ajuste.",
            "Calcular la recta de regresión y el coeficiente de correlación desde las sumas.",
        ],
        "exam": [
            "Probabilidad total o condicional (indicador 1): un problema en dos etapas, como un control que detecta un porcentaje y otro que detecta lo que se escapó.",
            "Variables aleatorias y distribuciones (indicador 1): normal con media y desviación dadas, Poisson o exponencial, esperanza de una densidad.",
            "Densidad conjunta (indicador 2): marginal o condicional. El enunciado suele recordar la fórmula de la integral.",
            "Estimación (indicador 3): intervalo de confianza para una media con σ conocida o para una proporción. Casi siempre preguntan por 90 % o 95 %.",
            "Bondad de ajuste (indicador 3): tabla de frecuencias observadas y esperadas, y decidir con qué significancia se rechaza.",
            "Regresión lineal (indicador 4): entregan las cinco sumas y piden la recta estimada.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P10 a P15 y Guía 2'2026 P10 a P15 (en tu repo privado).",
        ],
        "extra": '<details class="prereq"><summary>Valores de z que conviene saber de memoria</summary><p>Intervalo de 90 %: $z = 1{,}645$. De 95 %: $z = 1{,}96$. De 99 %: $z = 2{,}576$. Para colas: $P(Z &gt; 1) \\approx 0{,}159$, $P(Z &gt; 1{,}5) \\approx 0{,}067$, $P(Z &gt; 2) \\approx 0{,}023$. La tabla está en el Handbook (Unit Normal Distribution, p. 76), pero saberlos ahorra tiempo y te deja descartar alternativas al tiro.</p></details>',
    },
    "teoria": [
        {
            "title": "Reglas de probabilidad, probabilidad total y Bayes",
            "body": r"""<p>Las preguntas de probabilidad del Fundamentals son casi siempre un proceso en etapas: un pórtico y luego un control, una población dividida por edades, un proveedor y luego un defecto. Lo más rápido es dibujar un <b>árbol</b>: cada rama lleva su probabilidad condicional y la probabilidad de un camino es el producto de sus ramas.</p>"""
            + eq("Complemento, unión y condicional", r"P(A^c) = 1 - P(A),\qquad P(A\cup B) = P(A) + P(B) - P(A\cap B),\qquad P(A\mid B) = \frac{P(A\cap B)}{P(B)}",
                 "Si A y B son independientes, $P(A\\cap B) = P(A)P(B)$. Excluyentes (no pueden ocurrir juntos) no es lo mismo que independientes.")
            + eq("Probabilidad total y Bayes", r"P(A) = \sum_i P(A\mid B_i)\,P(B_i),\qquad P(B_j\mid A) = \frac{P(A\mid B_j)\,P(B_j)}{\sum_i P(A\mid B_i)\,P(B_i)}",
                 "Los $B_i$ deben ser una partición: no se traslapan y cubren todos los casos (por ejemplo, tramos de edad que suman 100 %).")
            + r"""<div class="why"><b>Atajo:</b> cuando preguntan por "que no ocurra nada", multiplica las probabilidades de que cada etapa falle. Si el primer control detecta 62 % y el segundo 35 % de lo que quedó, escapan $0{,}38 \times 0{,}65$.</div>""",
            "hb": "Engineering Probability and Statistics, Laws of Probability (p. 64) y Bayes' Theorem (p. 65).",
        },
        {
            "title": "Variables aleatorias, esperanza y varianza",
            "body": r"""<p>Una variable discreta tiene una función de probabilidad $p(x)$ que suma 1; una continua tiene una densidad $f(x)$ que integra 1, y la probabilidad es un área: $P(a&lt;X&lt;b) = \int_a^b f(x)\,dx$. En una continua, $P(X = a) = 0$, así que da lo mismo usar $&lt;$ o $\le$.</p>"""
            + eq("Esperanza y varianza", r"E[X] = \sum x\,p(x) \ \text{ o } \int x f(x)\,dx,\qquad V(X) = E[X^2] - E[X]^2,\qquad \sigma = \sqrt{V(X)}",
                 "Propiedades: $E[aX+b] = aE[X]+b$ y $V(aX+b) = a^2V(X)$. La esperanza siempre cae dentro del soporte: si $1 &lt; w &lt; 2$, $E[W]$ está entre 1 y 2.")
            + r"""<p><b>Binomial</b> $(n, p)$: número de éxitos en $n$ ensayos independientes. $P(X=k) = \binom{n}{k}p^k(1-p)^{n-k}$, $E = np$, $V = np(1-p)$.</p>
<p><b>Uniforme</b> en $(a, b)$: $f = 1/(b-a)$, $E = (a+b)/2$, $V = (b-a)^2/12$.</p>""",
            "hb": "Probability Density Function y Expected Values (p. 65 y 66), Binomial Distribution (p. 66) y la tabla Probability and Density Functions: Means and Variances (p. 84).",
        },
        {
            "title": "Normal, Poisson y exponencial",
            "body": r"""<p><b>Normal</b> $N(\mu, \sigma)$. Todo se lleva a la normal estándar $Z$ y se lee la tabla.</p>"""
            + eq("Estandarizar", r"Z = \frac{X-\mu}{\sigma},\qquad P(X &gt; a) = 1 - \Phi\!\left(\frac{a-\mu}{\sigma}\right),\qquad x_p = \mu + z_p\,\sigma",
                 "$\\Phi$ es la acumulada de la normal estándar. En la tabla del Handbook, $F(x)$ es $\\Phi$ y $R(x) = 1 - F(x)$ es la cola derecha.")
            + r"""<p><b>Proceso de Poisson</b> con tasa $\lambda$ eventos por unidad de tiempo. Hay dos preguntas posibles:</p>
<ul><li><b>Cuántos eventos en un tiempo $t$:</b> $N \sim \text{Poisson}(\lambda t)$, $P(N=k) = e^{-\lambda t}(\lambda t)^k/k!$, con media y varianza $\lambda t$.</li>
<li><b>Cuánto esperar al próximo evento:</b> $T \sim \text{Exponencial}(\lambda)$, $P(T \le t) = 1 - e^{-\lambda t}$, con media $1/\lambda$. Da lo mismo si acaba de ocurrir un evento: la exponencial no tiene memoria.</li></ul>"""
            + r"""<div class="why"><b>Cuidado con las unidades:</b> si la tasa es 8,2 por día y preguntan por 30 minutos, usa $t = 30/1440$ día o pasa la tasa a $8{,}2/48$ por media hora. El error más común es mezclar horas con días.</div>""",
            "hb": "The Central Limit Theorem y la normal (p. 67), Unit Normal Distribution (tabla, p. 76) y Poisson y exponencial en la tabla de la p. 84.",
        },
        {
            "title": "Distribuciones conjuntas: marginal, condicional e independencia",
            "body": r"""<p>Con dos variables continuas, la densidad conjunta $f(x,y)$ integra 1 sobre el soporte. De ella salen las demás:</p>"""
            + eq("Marginal y condicional", r"f_X(x) = \int f(x,y)\,dy,\qquad f_Y(y) = \int f(x,y)\,dx,\qquad f_{Y\mid X=x}(y) = \frac{f(x,y)}{f_X(x)}",
                 "Para la marginal de X se integra en $y$ (la variable que sobra). La condicional es una función de $y$ con $x$ fijo, y también integra 1.")
            + r"""<p><b>Independencia:</b> X e Y son independientes si $f(x,y) = f_X(x)f_Y(y)$ para todo punto. En la práctica: la densidad se separa como producto de algo en $x$ por algo en $y$ y el soporte es un rectángulo. $f = 4xy$ en $(0,1)^2$ es independiente; $f = x + y$ no lo es.</p>
<p><b>Covarianza:</b> $\text{Cov}(X,Y) = E[XY] - E[X]E[Y]$, y $V(X+Y) = V(X) + V(Y) + 2\,\text{Cov}(X,Y)$.</p>
<div class="why"><b>Control de 10 segundos:</b> integra tu respuesta en su soporte. Una marginal o condicional que no integra 1 está mal, y eso elimina alternativas sin terminar el cálculo.</div>""",
            "hb": "Expected Values y Combinations of Random Variables (p. 65 y 66). La fórmula de la marginal suele venir en el enunciado.",
        },
        {
            "title": "Intervalos de confianza",
            "body": r"""<p>Un intervalo de confianza es <i>estimador ± (valor crítico) × (error estándar)</i>. El error estándar de una media es $\sigma/\sqrt{n}$, no $\sigma$.</p>"""
            + eq("Media con σ conocida, media con σ desconocida y proporción", r"\bar x \pm z_{\alpha/2}\frac{\sigma}{\sqrt n},\qquad \bar x \pm t_{\alpha/2,\,n-1}\frac{s}{\sqrt n},\qquad \hat p \pm z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}}",
                 "Con σ poblacional conocida se usa $z$ aunque $n$ sea chico. Con $s$ muestral se usa $t$ con $n-1$ grados de libertad (tabla de la p. 77, columna $\\alpha/2$).")
            + r"""<ul><li>Más confianza da un intervalo <b>más ancho</b>; más datos lo hacen más angosto (el ancho baja como $1/\sqrt n$).</li>
<li>El intervalo siempre está centrado en el estimador: si $\bar x = 2988{,}1$, el punto medio de la alternativa correcta es 2988,1.</li></ul>
<div class="why"><b>Atajo:</b> calcula solo la semiamplitud $z\sigma/\sqrt n$ y compárala con las alternativas. Las incorrectas suelen ser la misma cuenta con otro $z$ (1,645, 1,96, 2,576) o sin la raíz de $n$.</div>""",
            "hb": "Confidence Intervals, Sample Distributions and Sample Size (p. 74 y 75), con las tablas normal (p. 76) y t de Student (p. 77).",
        },
        {
            "title": "Test chi cuadrado de bondad de ajuste",
            "body": r"""<p>Sirve para decidir si unos datos siguen una distribución propuesta (uniforme, binomial, la que diga $H_0$). Se compara lo observado $O_i$ con lo esperado $E_i = n\,p_i$ en cada categoría.</p>"""
            + eq("Estadístico y regla de decisión", r"\chi^2 = \sum_{i=1}^{k}\frac{(O_i - E_i)^2}{E_i},\qquad \text{rechazo } H_0 \text{ si } \chi^2 &gt; \chi^2_{\alpha,\;k-1-m}",
                 "$k$ categorías y $m$ parámetros estimados con los mismos datos (0 si la distribución viene totalmente dada). Para la uniforme en 4 valores, $k - 1 = 3$ grados de libertad.")
            + r"""<ul><li>Lógica de cualquier test: se rechaza $H_0$ cuando el estadístico cae más allá del valor crítico, o cuando el valor p es menor que $\alpha$.</li>
<li>Si no se rechaza al 10 %, tampoco se rechaza al 5 % ni al 1 % (los valores críticos crecen al bajar $\alpha$). Si se rechaza al 1 %, también al 5 % y al 10 %.</li></ul>
<div class="why"><b>Valores críticos que más salen:</b> con 3 grados de libertad, 6,25 (10 %), 7,81 (5 %) y 11,34 (1 %). Con 2, 4,61, 5,99 y 9,21.</div>""",
            "hb": "Hypothesis Testing (p. 70) y Critical Values of χ² Distribution (tabla, p. 79).",
        },
        {
            "title": "Regresión lineal y correlación",
            "body": r"""<p>El examen entrega $n$ y las sumas $\sum x$, $\sum y$, $\sum x^2$, $\sum y^2$ y $\sum xy$, y pide la recta $\hat y = \hat a + \hat b x$ por mínimos cuadrados.</p>"""
            + eq("Mínimos cuadrados", r"S_{xx} = \sum x^2 - \frac{(\sum x)^2}{n},\quad S_{xy} = \sum xy - \frac{\sum x\sum y}{n},\quad \hat b = \frac{S_{xy}}{S_{xx}},\quad \hat a = \bar y - \hat b\,\bar x",
                 "Primero la pendiente, después el intercepto. $S_{yy}$ se calcula igual que $S_{xx}$ y solo hace falta para la correlación.")
            + eq("Correlación y R²", r"r = \frac{S_{xy}}{\sqrt{S_{xx}S_{yy}}},\qquad -1 \le r \le 1,\qquad R^2 = r^2",
                 "$r$ tiene el signo de la pendiente. $R^2$ es la fracción de la variabilidad de $y$ que explica la recta.")
            + r"""<div class="why"><b>Control rápido:</b> la recta pasa por $(\bar x, \bar y)$. Reemplaza $\bar x$ en cada alternativa: la que da $\bar y$ es la correcta. Con la Casio también puedes cargar los datos en modo REG si te dan la tabla completa, pero con sumas es más rápido a mano.</div>""",
            "hb": "Linear Regression and Goodness of Fit, Least Squares (p. 69 y 70).",
        },
    ],
    "ejemplos": [
        {
            "title": "Dos controles en serie", "diff": 1,
            "stmt": "En una línea de producción, el control visual detecta el 70 % de las piezas defectuosas. Las defectuosas que no detecta pasan a un control por rayos X, que detecta el 40 % de ellas. ¿Cuál es la probabilidad de que una pieza defectuosa no sea detectada por ninguno de los dos controles?",
            "opts": ["0,18", "0,12", "0,28", "0,82"],
            "predict": "Tiene que ser menor que 0,30, que es lo que se escapa del primer control.",
            "hint": "Para escapar tiene que fallar el primer control y, después, el segundo.",
            "steps": [("Paso 1 · Escapa del primero", "$1 - 0{,}70 = 0{,}30$.", "Complemento."),
                      ("Paso 2 · Escapa del segundo dado que llegó", "$1 - 0{,}40 = 0{,}60$.", "El 40 % es condicional: se aplica solo a las que llegaron al segundo control."),
                      ("Paso 3 · Camino completo", "$0{,}30 \\times 0{,}60 = 0{,}18$.", "Se multiplican las ramas del árbol.")],
            "ans": "a", "final": "0,18.",
            "wrong": "b) multiplica 0,30 por 0,40: es la probabilidad de que la detecte el segundo control. c) multiplica 0,70 por 0,40, como si los dos controles revisaran todas las piezas y hubiera que pasar por ambos. d) es la probabilidad de que sí sea detectada.",
        },
        {
            "title": "Bayes con tres proveedores", "diff": 2,
            "stmt": "Una empresa compra un repuesto a tres proveedores: A entrega el 50 %, B el 30 % y C el 20 %. Las tasas de defectuosos son 2 % en A, 3 % en B y 5 % en C. Se elige un repuesto al azar y resulta defectuoso. ¿Cuál es el valor más cercano a la probabilidad de que venga de C?",
            "opts": ["0,345", "0,050", "0,200", "0,029"],
            "predict": "C es el que más falla, así que su probabilidad debería subir sobre su 20 % original.",
            "hint": "Calcula primero la probabilidad total de defectuoso y después divide la rama de C.",
            "steps": [("Paso 1 · Probabilidad total", "$P(D) = 0{,}5(0{,}02) + 0{,}3(0{,}03) + 0{,}2(0{,}05) = 0{,}010 + 0{,}009 + 0{,}010 = 0{,}029$.", "Los tres proveedores forman una partición."),
                      ("Paso 2 · Bayes", "$P(C \\mid D) = 0{,}010/0{,}029 = 0{,}345$.", "Rama de C sobre el total.")],
            "ans": "a", "final": "Aproximadamente 0,345.",
            "wrong": "b) es $P(D\\mid C)$, la condicional al revés. c) es la probabilidad sin la información del defecto. d) es $P(D)$, la probabilidad total.",
        },
        {
            "title": "Cola de una normal", "diff": 1,
            "stmt": "El peso neto de un paquete de café es una variable normal con media 500 g y desviación estándar 20 g. ¿Cuál es el valor más cercano a la probabilidad de que un paquete pese menos de 470 g?",
            "opts": ["0,067", "0,433", "0,933", "0,159"],
            "predict": "470 g está por debajo de la media, así que la probabilidad es menor que 0,5.",
            "hint": "Estandariza y busca la cola izquierda.",
            "steps": [("Paso 1 · Estandarizar", "$z = (470 - 500)/20 = -1{,}5$.", ""),
                      ("Paso 2 · Tabla", "$P(Z &lt; -1{,}5) = P(Z &gt; 1{,}5) = R(1{,}5) = 0{,}0668$.", "Por simetría, la cola izquierda de −1,5 es igual a la cola derecha de 1,5.")],
            "ans": "a", "final": "Aproximadamente 0,067.",
            "wrong": "b) es el área entre la media y z = 1,5 (0,5 − 0,067). c) es $P(X &gt; 470)$. d) usa z = −1, como si la desviación fuera 30 g.",
        },
        {
            "title": "Tiempo de espera en un proceso de Poisson", "diff": 2,
            "stmt": "A una estación de carga llegan autos eléctricos según un proceso de Poisson con tasa 6 por hora. Acaba de llegar un auto. ¿Cuál es el valor más cercano a la probabilidad de que el próximo llegue dentro de los siguientes 15 minutos?",
            "opts": ["0,777", "0,223", "0,250", "0,950"],
            "predict": "En promedio llega uno cada 10 minutos, así que en 15 minutos lo más probable es que sí llegue: más de 0,5.",
            "hint": "El tiempo hasta la próxima llegada es exponencial. Pasa todo a la misma unidad de tiempo.",
            "steps": [("Paso 1 · Unidades", "15 min = 0,25 h, así que $\\lambda t = 6 \\times 0{,}25 = 1{,}5$.", ""),
                      ("Paso 2 · Exponencial", "$P(T \\le 0{,}25) = 1 - e^{-1{,}5} = 1 - 0{,}223 = 0{,}777$.", "Que acabe de llegar uno no cambia nada: la exponencial no tiene memoria.")],
            "ans": "a", "final": "Aproximadamente 0,777.",
            "wrong": "b) es $e^{-1{,}5}$, la probabilidad de que no llegue nadie. c) trata 15 min como un cuarto de probabilidad. d) usa 30 minutos ($1 - e^{-3}$).",
        },
        {
            "title": "Marginal desde una conjunta", "diff": 2,
            "stmt": "Las variables X e Y tienen densidad conjunta $f(x,y) = x + y$ para $0 &lt; x &lt; 1$ y $0 &lt; y &lt; 1$. ¿Cuál es la densidad marginal de X?",
            "opts": ["$f_X(x) = x + \\tfrac12$, $0 &lt; x &lt; 1$", "$f_X(x) = x + y$, $0 &lt; x &lt; 1$", "$f_X(x) = x$, $0 &lt; x &lt; 1$", "$f_X(x) = 2x + \\tfrac12$, $0 &lt; x &lt; 1$"],
            "predict": "La marginal de X no puede depender de y. Eso descarta una alternativa sin calcular.",
            "hint": "Integra la conjunta en y entre 0 y 1.",
            "steps": [("Paso 1 · Integrar en y", "$\\int_0^1 (x + y)\\,dy = x + \\tfrac12$.", "La variable que sobra es la que se integra."),
                      ("Paso 2 · Control", "$\\int_0^1 (x + \\tfrac12)\\,dx = \\tfrac12 + \\tfrac12 = 1$.", "Una densidad integra 1.")],
            "ans": "a", "final": "$f_X(x) = x + 1/2$.",
            "wrong": "b) no integró nada. c) olvida el aporte de y. d) integra 2 y no 1: no es densidad.",
        },
        {
            "title": "Intervalo para una proporción", "diff": 2,
            "stmt": "En una muestra de 400 hogares, 140 tienen paneles solares. ¿Cuál es el intervalo más cercano al de 95 % de confianza para la proporción poblacional de hogares con paneles?",
            "opts": ["[0,311 ; 0,389]", "[0,303 ; 0,397]", "[0,289 ; 0,411]", "[0,326 ; 0,374]"],
            "predict": "Todos los intervalos están centrados en 0,35. Lo que cambia es la semiamplitud.",
            "hint": "Semiamplitud = 1,96 por el error estándar de la proporción.",
            "steps": [("Paso 1 · Estimador", "$\\hat p = 140/400 = 0{,}35$.", ""),
                      ("Paso 2 · Error estándar", "$\\sqrt{0{,}35 \\times 0{,}65/400} = 0{,}0238$.", ""),
                      ("Paso 3 · Semiamplitud", "$1{,}96 \\times 0{,}0238 = 0{,}047$, intervalo $[0{,}303 ; 0{,}397]$.", "95 % usa $z = 1{,}96$.")],
            "ans": "b", "final": "[0,303 ; 0,397].",
            "wrong": "a) usa z = 1,645 (90 %). c) usa z = 2,576 (99 %). d) usa z = 1.",
        },
        {
            "title": "Chi cuadrado con tres categorías", "diff": 3,
            "stmt": "Se pregunta a 90 personas cuál de tres sabores prefieren, y responden 40, 28 y 22. Se quiere testear la hipótesis nula de que los tres sabores son igual de preferidos. Con $\\chi^2_{0{,}10;2} = 4{,}61$, $\\chi^2_{0{,}05;2} = 5{,}99$ y $\\chi^2_{0{,}01;2} = 9{,}21$, ¿qué se concluye?",
            "opts": ["No se rechaza con 10 % de significancia.", "Se rechaza con 10 % pero no con 5 %.", "Se rechaza con 5 % pero no con 1 %.", "Se rechaza con 1 %."],
            "predict": "Las diferencias con 30 no son enormes: el estadístico debería quedar cerca de los valores críticos chicos.",
            "hint": "Esperado 30 en cada categoría. Calcula el estadístico y compáralo con los tres valores.",
            "steps": [("Paso 1 · Esperados", "$E_i = 90/3 = 30$.", "Bajo $H_0$ las tres son igual de probables."),
                      ("Paso 2 · Estadístico", "$\\chi^2 = (100 + 4 + 64)/30 = 5{,}6$.", "$(40-30)^2 = 100$, $(28-30)^2 = 4$, $(22-30)^2 = 64$."),
                      ("Paso 3 · Comparar", "$4{,}61 &lt; 5{,}6 &lt; 5{,}99$.", "Grados de libertad: 3 categorías − 1 = 2.")],
            "ans": "b", "final": "Se rechaza con 10 % pero no con 5 %.",
            "wrong": "a) el estadístico sí supera 4,61. c) y d) exigirían superar 5,99 o 9,21.",
        },
        {
            "title": "Recta de regresión desde las sumas", "diff": 3,
            "stmt": "Para 10 locales se registró la inversión en publicidad $x$ (millones) y las ventas $y$ (millones): $\\sum x = 50$, $\\sum y = 120$, $\\sum x^2 = 290$, $\\sum xy = 660$. ¿Cuál es la recta de regresión estimada?",
            "opts": ["$\\hat y = 4{,}5 + 1{,}5x$", "$\\hat y = 1{,}5 + 4{,}5x$", "$\\hat y = 12 + 1{,}5x$", "$\\hat y = 0{,}62 + 2{,}28x$"],
            "predict": "La recta pasa por $(\\bar x, \\bar y) = (5, 12)$: puedes probar cada alternativa.",
            "hint": "Calcula $S_{xx}$ y $S_{xy}$, luego la pendiente y al final el intercepto.",
            "steps": [("Paso 1 · Sumas corregidas", "$S_{xx} = 290 - 50^2/10 = 40$, $S_{xy} = 660 - 50 \\cdot 120/10 = 60$.", ""),
                      ("Paso 2 · Pendiente", "$\\hat b = 60/40 = 1{,}5$.", ""),
                      ("Paso 3 · Intercepto", "$\\hat a = 12 - 1{,}5 \\times 5 = 4{,}5$.", "$\\hat a = \\bar y - \\hat b\\bar x$.")],
            "ans": "a", "final": "$\\hat y = 4{,}5 + 1{,}5x$.",
            "wrong": "b) intercambia intercepto y pendiente. c) usa $\\bar y$ como intercepto sin restar $\\hat b\\bar x$. d) usa $\\sum xy/\\sum x^2$ como pendiente, sin corregir por las medias.",
        },
    ],
    "trampas": [
        ("Confundir P(A|B) con P(B|A)", "Si te dan la tasa de defectos de cada proveedor y preguntan de qué proveedor viene un defectuoso, eso es Bayes. La alternativa trampa es la tasa de defectos de ese proveedor."),
        ("Olvidar la raíz de n", "El error estándar de una media es $\\sigma/\\sqrt n$. Un intervalo que usa $\\sigma$ sola sale varias veces más ancho y casi siempre está entre las alternativas."),
        ("Usar el z equivocado", "90 % es 1,645, 95 % es 1,96 y 99 % es 2,576. Las alternativas suelen ser la misma cuenta con los tres valores, así que un z mal recordado te lleva directo a una incorrecta."),
        ("Mezclar unidades de tiempo en Poisson", "La tasa y el tiempo tienen que estar en la misma unidad. 8,2 por día durante 30 minutos es $\\lambda t = 8{,}2/48$, no $8{,}2 \\times 30$."),
        ("Integrar en la variable equivocada", "La marginal de X se obtiene integrando en y. Si tu respuesta todavía tiene y, o no integra 1 en su soporte, está mal."),
        ("Grados de libertad del chi cuadrado", "Son categorías menos 1 (menos los parámetros estimados). Con 4 categorías y distribución uniforme dada, son 3, no 4."),
        ("Intercepto antes que pendiente", "En regresión, $\\hat a$ depende de $\\hat b$. Usar $\\bar y$ como intercepto es la trampa más común."),
    ],
    "practica": [
        {"q": "Una variable continua W tiene densidad $f(w) = 3w^2$ para $0 &lt; w &lt; 1$. ¿Cuál es $E[W]$?",
         "opts": ["0,75", "0,50", "1,00", "0,33"], "ans": "a",
         "fb": ["Correcta: $\\int_0^1 3w^3\\,dw = 3/4$.", "Es el punto medio del soporte, que sería la esperanza de una uniforme.", "Es la integral de la densidad, no de $w f(w)$.", "Es $\\int_0^1 w^2\\,dw$, sin el 3."]},
        {"q": "Una variable discreta toma los valores 0, 1 y 2 con probabilidades 0,2, 0,5 y 0,3. ¿Cuál es su varianza?",
         "opts": ["0,49", "1,70", "0,70", "1,10"], "ans": "a",
         "fb": ["Correcta: $E = 1{,}1$, $E[X^2] = 1{,}7$, $V = 1{,}7 - 1{,}21 = 0{,}49$.", "Es $E[X^2]$, falta restar $E[X]^2$.", "Es la desviación estándar.", "Es la esperanza."]},
        {"q": "El 20 % de los clientes de una tienda paga con efectivo. Si llegan 5 clientes independientes, ¿cuál es la probabilidad de que exactamente uno pague con efectivo?",
         "opts": ["0,410", "0,200", "0,328", "0,737"], "ans": "a",
         "fb": ["Correcta: $5 \\times 0{,}2 \\times 0{,}8^4 = 0{,}4096$.", "Es p, sin el modelo binomial.", "Es la probabilidad de que ninguno pague con efectivo.", "Es la probabilidad de que a lo más uno pague con efectivo."]},
        {"q": "El tiempo de un trámite es normal con media 70 min y desviación estándar 8 min. ¿Qué tiempo es superado solo por el 5 % de los trámites?",
         "opts": ["83,2 min", "85,7 min", "78,0 min", "56,8 min"], "ans": "a",
         "fb": ["Correcta: $70 + 1{,}645 \\times 8 = 83{,}2$.", "Usa 1,96, que deja 2,5 % en cada cola.", "Usa z = 1.", "Es el percentil 5, en la cola izquierda."]},
        {"q": "Con $n = 25$ datos de una normal con $\\sigma = 10$ conocida, la media muestral es 40. ¿Cuál es el intervalo de 95 % de confianza para $\\mu$?",
         "opts": ["[36,1 ; 43,9]", "[20,4 ; 59,6]", "[36,7 ; 43,3]", "[35,9 ; 44,1]"], "ans": "a",
         "fb": ["Correcta: $40 \\pm 1{,}96 \\times 10/5$.", "Olvida dividir por $\\sqrt{25}$.", "Usa 1,645, que es 90 %.", "Usa t con 24 grados de libertad, pero σ es conocida."]},
        {"q": "Una muestra de 16 datos de una normal da $\\bar x = 12$ y $s = 4$. ¿Cuál es el intervalo de 95 % de confianza para la media, con $t_{0{,}025;15} = 2{,}131$?",
         "opts": ["[9,87 ; 14,13]", "[10,04 ; 13,96]", "[11,47 ; 12,53]", "[3,47 ; 20,53]"], "ans": "a",
         "fb": ["Correcta: $12 \\pm 2{,}131 \\times 4/4$.", "Usa z = 1,96 aunque σ es desconocida.", "Divide s por n en vez de $\\sqrt n$.", "Olvida dividir por $\\sqrt n$."]},
        {"q": "La densidad conjunta de X e Y es $f(x,y) = 4xy$ en $0 &lt; x &lt; 1$, $0 &lt; y &lt; 1$. ¿Son independientes?",
         "opts": ["Sí, porque $f$ es $2x$ por $2y$ y el soporte es un cuadrado.", "No, porque $f$ depende de x y de y.", "No, porque la covarianza es $E[XY]$.", "No se puede saber sin calcular $P(X &lt; Y)$."], "ans": "a",
         "fb": ["Correcta: las marginales son $2x$ y $2y$ y su producto es la conjunta.", "Toda conjunta depende de las dos; lo que importa es si se separa en un producto.", "La covarianza es $E[XY] - E[X]E[Y]$, y aquí vale 0.", "La independencia se ve en la forma de la densidad."]},
        {"q": "Con la densidad $f(x,y) = x + y$ en $(0,1)^2$, ¿cuál es la densidad condicional de Y dado $X = 0{,}5$?",
         "opts": ["$0{,}5 + y$, $0 &lt; y &lt; 1$", "$(0{,}5 + y)/2$, $0 &lt; y &lt; 1$", "$y + \\tfrac12 x$, $0 &lt; y &lt; 1$", "$2(0{,}5 + y)$, $0 &lt; y &lt; 1$"], "ans": "a",
         "fb": ["Correcta: $f_X(0{,}5) = 0{,}5 + 0{,}5 = 1$, así que la condicional es la conjunta con x = 0,5.", "Divide por 2 sin calcular la marginal; no integra 1.", "Mezcla x e y y no fija x.", "Multiplica en vez de dividir; integra 2."]},
        {"q": "Entre la temperatura máxima diaria y el consumo de calefacción de una ciudad se obtiene $r = -0{,}95$. ¿Qué se puede afirmar?",
         "opts": ["Hay una relación lineal fuerte: a más temperatura, menos consumo.", "La relación es débil porque r es negativo.", "La recta explica el 95 % de la variabilidad del consumo.", "La temperatura causa la baja del consumo."], "ans": "a",
         "fb": ["Correcta: |r| cerca de 1 es relación lineal fuerte y el signo da la dirección.", "El signo indica dirección, no fuerza.", "Eso lo dice $R^2 = 0{,}9025$, no r.", "La correlación no prueba causalidad."]},
        {"q": "Las fallas de un servidor siguen un proceso de Poisson con tasa 3 por día. ¿Cuál es el valor más cercano a la probabilidad de que en un día haya exactamente 2 fallas?",
         "opts": ["0,224", "0,050", "0,423", "0,149"], "ans": "a",
         "fb": ["Correcta: $e^{-3}\\,3^2/2! = 0{,}224$.", "Es la probabilidad de 0 fallas.", "Es la probabilidad de a lo más 2 fallas.", "Es la probabilidad de exactamente 1 falla."]},
    ],
    "formulas": [
        ("Probabilidad", [
            ("$P(A^c) = 1 - P(A)$", "complemento", "siempre"),
            ("$P(A\\mid B) = P(A\\cap B)/P(B)$", "condicional", "$P(B) &gt; 0$"),
            ("$P(A) = \\sum P(A\\mid B_i)P(B_i)$", "probabilidad total", "los $B_i$ son una partición"),
            ("$P(B_j\\mid A) = P(A\\mid B_j)P(B_j)/P(A)$", "Bayes", "los $B_i$ son una partición"),
        ]),
        ("Variables aleatorias", [
            ("$E[X] = \\int x f(x)\\,dx$", "esperanza", "variable continua"),
            ("$V(X) = E[X^2] - E[X]^2$", "varianza", "siempre"),
            ("$\\binom{n}{k}p^k(1-p)^{n-k}$", "binomial; media $np$, varianza $np(1-p)$", "ensayos independientes"),
            ("$Z = (X - \\mu)/\\sigma$", "estandarizar una normal", "X normal"),
            ("$e^{-\\lambda t}(\\lambda t)^k/k!$", "Poisson: k eventos en un tiempo t", "proceso de Poisson"),
            ("$1 - e^{-\\lambda t}$", "exponencial: próximo evento antes de t", "proceso de Poisson"),
        ]),
        ("Conjuntas", [
            ("$f_X(x) = \\int f(x,y)\\,dy$", "marginal", "se integra la otra variable"),
            ("$f(y\\mid x) = f(x,y)/f_X(x)$", "condicional", "$f_X(x) &gt; 0$"),
            ("$\\text{Cov} = E[XY] - E[X]E[Y]$", "covarianza", "siempre; 0 si son independientes"),
        ]),
        ("Inferencia", [
            ("$\\bar x \\pm z\\,\\sigma/\\sqrt n$", "IC media", "σ conocida"),
            ("$\\bar x \\pm t_{n-1}\\,s/\\sqrt n$", "IC media", "σ desconocida, datos normales"),
            ("$\\hat p \\pm z\\sqrt{\\hat p(1-\\hat p)/n}$", "IC proporción", "n grande"),
            ("$\\chi^2 = \\sum (O - E)^2/E$", "bondad de ajuste, $k - 1 - m$ g.l.", "esperados de 5 o más"),
        ]),
        ("Regresión", [
            ("$\\hat b = S_{xy}/S_{xx}$", "pendiente", "mínimos cuadrados"),
            ("$\\hat a = \\bar y - \\hat b\\bar x$", "intercepto", "después de la pendiente"),
            ("$r = S_{xy}/\\sqrt{S_{xx}S_{yy}}$", "correlación, entre −1 y 1", "relación lineal"),
        ]),
    ],
}
