"""Unidad U3 · Álgebra Lineal (M1). Fuente del fragmento unidades/u03-algebra-lineal.html."""
from gen_unit import eq

UNIT = {
    "id": "u03",
    "num": "AL",
    "title": "Álgebra Lineal",
    "file": "u03-algebra-lineal.html",
    "module": 1,
    "weight": "4 preguntas de 30 en el módulo 1 · unos 20 minutos",
    "registro_ej": ["Guía 1'2027 P9", "Determinantes", "Concepto: puse det(2A) = 2 det(A)", "Al multiplicar una matriz n×n por k, el determinante se multiplica por kⁿ"],
    "mapa": {
        "key": "Álgebra Lineal trae 4 preguntas y casi todas son de propiedades: cuánto vale un determinante después de una operación, cuál es una base de un subespacio, qué matriz representa una transformación, qué afirmación sobre matrices es siempre verdadera. Con las propiedades claras se responden en dos o tres minutos sin hacer cuentas largas.",
        "goals": [
            "Escalonar una matriz, calcular su rango y decidir si un sistema tiene una, infinitas o ninguna solución.",
            "Usar las propiedades del determinante y de la inversa, la transpuesta y el producto.",
            "Encontrar una base y la dimensión de un subespacio escrito con parámetros.",
            "Armar la matriz de una transformación lineal en la base canónica, aunque te den las imágenes de otra base.",
            "Calcular valores y vectores propios, y saber cuándo una matriz es diagonalizable o definida positiva.",
        ],
        "exam": [
            "Sistemas y escalonamiento (indicadores 1 y 2): rango, número de soluciones según un parámetro, inversa.",
            "Propiedades de matrices y determinantes (indicador 4): det(kA), det(AB), afirmaciones del tipo I, II y III sobre matrices simétricas, elementales o definidas positivas.",
            "Subespacios y bases (indicador 6 y 7): base de un subespacio dado con parámetros.",
            "Transformaciones lineales y cambio de base (indicador 9): matriz de T a partir de las imágenes de unos vectores.",
            "Valores propios, diagonalización y simétricas (indicador 12).",
            "Para practicar con preguntas oficiales: Guía 1'2027 P8 y P9, Guía 2'2026 P8 y P9 (en tu repo privado).",
        ],
    },
    "teoria": [
        {
            "title": "Sistemas lineales, escalonamiento e inversa",
            "body": r"""<p>Para resolver o analizar $A\mathbf x = \mathbf b$ se escalona la matriz aumentada $[A\,|\,\mathbf b]$ con operaciones elementales (intercambiar filas, multiplicar una fila por un número distinto de 0, sumar a una fila un múltiplo de otra). El <b>rango</b> es el número de pivotes.</p>
<ul><li>Rango de A = rango de $[A|\mathbf b]$ = número de incógnitas: <b>solución única</b>.</li>
<li>Rango de A = rango de $[A|\mathbf b]$ &lt; número de incógnitas: <b>infinitas soluciones</b>, con tantos parámetros libres como incógnitas menos rango.</li>
<li>Rango de A &lt; rango de $[A|\mathbf b]$ (aparece una fila $0 = c$ con $c \ne 0$): <b>sin solución</b>.</li></ul>
<p><b>Interpretación geométrica:</b> en 3 variables cada ecuación es un plano. Solución única es un punto común; infinitas es una recta o un plano común; sin solución, planos paralelos o que se cortan de a pares sin punto común.</p>"""
            + eq("Inversa 2x2", r"\begin{pmatrix}a & b\\ c & d\end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix}d & -b\\ -c & a\end{pmatrix}",
                 "A es invertible si y solo si $\\det A \\ne 0$, si y solo si su rango es n, si y solo si $A\\mathbf x = \\mathbf 0$ solo tiene la solución nula.")
            + r"""<div class="why"><b>Atajo para sistemas con parámetro:</b> escalona dejando el parámetro en la última fila. El valor que anula el pivote es el único caso especial; después miras si esa fila queda $0 = 0$ (infinitas) o $0 = c$ (ninguna).</div>""",
            "hb": "Mathematics, Matrices y Matrix Properties (p. 57 y 58).",
        },
        {
            "title": "Determinantes y propiedades de matrices",
            "body": r"""<p>Para A y B de tamaño $n\times n$:</p>"""
            + eq("Propiedades del determinante", r"\det(kA) = k^n\det A,\quad \det(AB) = \det A\,\det B,\quad \det(A^T) = \det A,\quad \det(A^{-1}) = \frac{1}{\det A}",
                 "Intercambiar dos filas cambia el signo; multiplicar una fila por k multiplica el determinante por k; sumar a una fila un múltiplo de otra no lo cambia. El determinante de una triangular es el producto de la diagonal.")
            + r"""<p><b>Afirmaciones que se repiten:</b></p>
<ul><li>$AB \ne BA$ en general, aunque $\det(AB) = \det(BA)$.</li>
<li>La suma de dos simétricas es simétrica; el producto de dos simétricas <b>no siempre</b> es simétrico ($(AB)^T = B^TA^T = BA$).</li>
<li>La suma de dos definidas positivas es definida positiva: $\mathbf x^T(A + B)\mathbf x = \mathbf x^TA\mathbf x + \mathbf x^TB\mathbf x &gt; 0$.</li>
<li>La inversa de una matriz elemental es elemental (la operación inversa es del mismo tipo).</li>
<li>$(AB)^{-1} = B^{-1}A^{-1}$ y $(AB)^T = B^TA^T$: el orden se invierte.</li>
<li>$\det(A + B) \ne \det A + \det B$ en general.</li></ul>
<div class="why"><b>Para afirmaciones "siempre verdaderas":</b> busca un contraejemplo 2x2 sencillo (matrices diagonales o con un solo 1 fuera de la diagonal). Un contraejemplo basta para descartar.</div>""",
            "hb": "Determinants y Matrix Properties (p. 58).",
        },
        {
            "title": "Subespacios, bases y dimensión",
            "body": r"""<p>Un subespacio escrito como $H = \{a\mathbf v_1 + b\mathbf v_2 + \dots\}$ es el conjunto generado por esos vectores. Una <b>base</b> es un conjunto que lo genera y es linealmente independiente; la <b>dimensión</b> es cuántos vectores tiene.</p>
<p><b>Método:</b> separa el vector general por parámetro. Por ejemplo, $\begin{pmatrix}a + c + d\\ b + c\\ a + b + 2c + d\end{pmatrix} = a\begin{pmatrix}1\\0\\1\end{pmatrix} + b\begin{pmatrix}0\\1\\1\end{pmatrix} + c\begin{pmatrix}1\\1\\2\end{pmatrix} + d\begin{pmatrix}1\\0\\1\end{pmatrix}$. Pon esos vectores como columnas, escalona y quédate con las columnas pivote: ahí, $(1,1,2) = (1,0,1) + (0,1,1)$ y $d$ repite el primero, así que la base es $\{(1,0,1), (0,1,1)\}$ y la dimensión es 2.</p>"""
            + eq("Rango y nulidad", r"\dim\text{Col}(A) = \operatorname{rango}(A),\qquad \operatorname{rango}(A) + \dim\text{Nul}(A) = n\ \ (\text{número de columnas})")
            + r"""<ul><li>En $\mathbb R^n$, más de $n$ vectores siempre son dependientes; $n$ vectores son base si y solo si la matriz que forman tiene determinante distinto de 0.</li>
<li>Una base candidata tiene que estar dentro del subespacio: comprueba que cada vector se obtenga con algunos valores de los parámetros.</li></ul>""",
            "hb": "No hay sección específica; se apoya en Matrices (p. 57).",
        },
        {
            "title": "Transformaciones lineales y cambio de base",
            "body": r"""<p>La matriz de $T:\mathbb R^n \to \mathbb R^m$ en las bases canónicas tiene como columnas las imágenes de los vectores canónicos: $[T] = [\,T(\mathbf e_1)\ \cdots\ T(\mathbf e_n)\,]$, de tamaño $m\times n$.</p>"""
            + eq("Si te dan las imágenes de otra base", r"[T]\,P = Y\ \Rightarrow\ [T] = Y\,P^{-1}",
                 "P tiene como columnas los vectores dados y Y las imágenes correspondientes. Muchas veces es más rápido escribir cada $\\mathbf e_i$ como combinación de los vectores dados y usar linealidad.")
            + r"""<p><b>Ejemplo de linealidad:</b> si $T(1,0,0) = (1,2)$, $T(0,1,0) = (1,3)$ y $T(1,1,1) = (1,4)$, entonces $T(0,0,1) = T(1,1,1) - T(1,0,0) - T(0,1,0) = (-1,-1)$, y la matriz es $\begin{pmatrix}1 & 1 & -1\\ 2 & 3 & -1\end{pmatrix}$.</p>
<p><b>Cambio de base:</b> si B tiene como columnas los vectores de una base, las coordenadas de $\mathbf x$ en esa base son $[\mathbf x]_B = B^{-1}\mathbf x$, y la matriz de T en esa base es $B^{-1}[T]B$.</p>
<div class="why"><b>Control rápido:</b> la matriz de $T:\mathbb R^3 \to \mathbb R^2$ es 2x3. Las alternativas 3x2 se descartan sin calcular.</div>""",
            "hb": "Matrices (p. 57) para el producto y la inversa.",
        },
        {
            "title": "Valores propios, diagonalización y matrices simétricas",
            "body": r"""<p>$\lambda$ es valor propio de A si existe $\mathbf v \ne \mathbf 0$ con $A\mathbf v = \lambda\mathbf v$.</p>"""
            + eq("Polinomio característico", r"\det(A - \lambda I) = 0,\qquad \text{en 2x2: } \lambda^2 - (\operatorname{tr}A)\,\lambda + \det A = 0",
                 "La suma de los valores propios es la traza y su producto es el determinante. En una triangular, los valores propios son la diagonal.")
            + r"""<ul><li><b>Diagonalizable:</b> $A = PDP^{-1}$ con D diagonal de valores propios y P de vectores propios. Pasa si A tiene n vectores propios independientes; en particular, si tiene n valores propios distintos. Entonces $A^k = PD^kP^{-1}$.</li>
<li><b>Simétrica real:</b> siempre tiene valores propios reales, es diagonalizable y sus vectores propios de valores distintos son ortogonales ($A = QDQ^T$ con Q ortogonal).</li>
<li><b>Definida positiva:</b> simétrica con todos los valores propios positivos (equivale a $\mathbf x^TA\mathbf x &gt; 0$ para todo $\mathbf x \ne 0$). En 2x2: $a &gt; 0$ y $\det A &gt; 0$.</li></ul>
<div class="why"><b>Control rápido:</b> para verificar un vector propio, multiplica. $\begin{pmatrix}4 & 1\\ 2 & 3\end{pmatrix}\begin{pmatrix}1\\1\end{pmatrix} = \begin{pmatrix}5\\5\end{pmatrix}$, así que $(1,1)$ es vector propio de valor 5.</div>""",
            "hb": "Matrix Properties (p. 58). Los valores propios no tienen sección propia.",
        },
    ],
    "ejemplos": [
        {
            "title": "Inversa de una 2x2", "diff": 1,
            "stmt": "¿Cuál es la inversa de $A = \\begin{pmatrix}2 & 1\\\\ 5 & 3\\end{pmatrix}$?",
            "opts": ["$\\begin{pmatrix}3 & -1\\\\ -5 & 2\\end{pmatrix}$", "$\\begin{pmatrix}3 & 1\\\\ 5 & 2\\end{pmatrix}$", "$\\begin{pmatrix}2 & 5\\\\ 1 & 3\\end{pmatrix}$", "$\\begin{pmatrix}-3 & 1\\\\ 5 & -2\\end{pmatrix}$"],
            "predict": "El determinante es 6 − 5 = 1, así que la inversa tiene números enteros.",
            "hint": "Intercambia la diagonal, cambia el signo de la otra diagonal y divide por el determinante.",
            "steps": [("Paso 1 · Determinante", "$2\\cdot 3 - 1\\cdot 5 = 1$.", ""),
                      ("Paso 2 · Fórmula", "$\\begin{pmatrix}3 & -1\\\\ -5 & 2\\end{pmatrix}$.", ""),
                      ("Paso 3 · Control", "$A\\cdot A^{-1} = \\begin{pmatrix}6-5 & -2+2\\\\ 15-15 & -5+6\\end{pmatrix} = I$.", "")],
            "ans": "a", "final": "$\\begin{pmatrix}3 & -1\\\\ -5 & 2\\end{pmatrix}$.",
            "wrong": "b) no cambia los signos. c) es la transpuesta. d) cambia todos los signos: es $-A^{-1}$.",
        },
        {
            "title": "Sistema con parámetro", "diff": 2,
            "stmt": "Considere el sistema $x + y + z = 1$, $x + 2y + 3z = 2$, $2x + 3y + kz = 3$. ¿Para qué valor de k tiene infinitas soluciones?",
            "opts": ["k = 4", "k = 2", "k = 3", "Para ningún valor de k"],
            "predict": "Escalonando, el parámetro queda solo en la última fila: ese pivote decide.",
            "hint": "Resta la fila 1 a la 2 y dos veces la fila 1 a la 3, y después la nueva fila 2 a la 3.",
            "steps": [("Paso 1 · Escalonar", "$F_2 - F_1$: $(0, 1, 2 \\mid 1)$. $F_3 - 2F_1$: $(0, 1, k - 2 \\mid 1)$.", ""),
                      ("Paso 2 · Última fila", "$F_3 - F_2$: $(0, 0, k - 4 \\mid 0)$.", ""),
                      ("Paso 3 · Decidir", "Si $k = 4$ la fila queda $0 = 0$: rango 2 con 3 incógnitas, infinitas soluciones.", "Si $k \\ne 4$ hay solución única. Nunca queda $0 = c$ con $c \\ne 0$.")],
            "ans": "a", "final": "k = 4.",
            "wrong": "b) es el valor que anula un término intermedio ($k - 2$), no el pivote final. c) no anula nada. d) sí existe: k = 4.",
        },
        {
            "title": "Determinante de kA", "diff": 1,
            "stmt": "A es una matriz 4x4 con $\\det A = 2$. ¿Cuánto vale $\\det(3A)$?",
            "opts": ["162", "6", "24", "54"],
            "predict": "Multiplicar A por 3 multiplica cada una de las 4 filas por 3.",
            "hint": "$\\det(kA) = k^n\\det A$.",
            "steps": [("Paso 1 · Propiedad", "$\\det(3A) = 3^4\\det A = 81 \\cdot 2$.", "Cada fila aporta un factor 3."),
                      ("Paso 2 · Resultado", "162.", "")],
            "ans": "a", "final": "162.",
            "wrong": "b) multiplica solo una vez por 3. c) usa $3 \\cdot 4 \\cdot 2$. d) usa $3^3$, como si fuera 3x3.",
        },
        {
            "title": "Combinar propiedades del determinante", "diff": 2,
            "stmt": "A y B son 3x3 con $\\det A = 3$ y $\\det B = -2$. ¿Cuánto vale $\\det(2A^{-1}B^T)$?",
            "opts": ["−16/3", "−4/3", "−12", "16/3"],
            "predict": "El resultado es negativo, porque solo B aporta un signo menos.",
            "hint": "Separa: $\\det(2I)\\cdot\\det(A^{-1})\\cdot\\det(B^T)$.",
            "steps": [("Paso 1 · Factor 2", "$2^3 = 8$.", "3x3."),
                      ("Paso 2 · Inversa y transpuesta", "$\\det A^{-1} = 1/3$, $\\det B^T = -2$.", ""),
                      ("Paso 3 · Producto", "$8 \\cdot (1/3)\\cdot(-2) = -16/3$.", "")],
            "ans": "a", "final": "−16/3.",
            "wrong": "b) usa 2 en vez de $2^3$. c) usa $\\det A$ en vez de su recíproco. d) pierde el signo de B.",
        },
        {
            "title": "Base de un subespacio", "diff": 2,
            "stmt": "Sea $H = \\left\\{\\begin{pmatrix}a + 2b\\\\ b - c\\\\ a + b + c\\end{pmatrix} : a, b, c \\in \\mathbb R\\right\\}$. ¿Cuál es una base de H?",
            "opts": ["$\\{(1,0,1),\\ (0,-1,1)\\}$", "$\\{(1,0,1),\\ (2,1,1),\\ (0,-1,1)\\}$", "$\\{(1,0,0),\\ (0,1,0)\\}$", "$\\{(1,0,1)\\}$"],
            "predict": "Tres parámetros no garantizan dimensión 3: revisa si los vectores son independientes.",
            "hint": "Separa por parámetro y mira si alguno es combinación de los otros.",
            "steps": [("Paso 1 · Separar", "$a(1,0,1) + b(2,1,1) + c(0,-1,1)$.", ""),
                      ("Paso 2 · Dependencia", "$(2,1,1) = 2(1,0,1) - (0,-1,1)$.", "El vector de b sobra."),
                      ("Paso 3 · Base", "$\\{(1,0,1), (0,-1,1)\\}$, dimensión 2.", "Son independientes: no son múltiplos.")],
            "ans": "a", "final": "$\\{(1,0,1), (0,-1,1)\\}$.",
            "wrong": "b) genera H pero es dependiente. c) esos vectores no están en H: todo vector de H cumple $x - y - z = 0$ (el plano generado por la base correcta), y $(1,0,0)$ y $(0,1,0)$ no lo cumplen. d) tiene un solo vector: la dimensión es 2.",
        },
        {
            "title": "Matriz de una transformación desde otra base", "diff": 3,
            "stmt": "$T:\\mathbb R^2 \\to \\mathbb R^2$ es lineal con $T(1,1) = (3,1)$ y $T(1,-1) = (1,3)$. ¿Cuál es su matriz en la base canónica?",
            "opts": ["$\\begin{pmatrix}2 & 1\\\\ 2 & -1\\end{pmatrix}$", "$\\begin{pmatrix}3 & 1\\\\ 1 & 3\\end{pmatrix}$", "$\\begin{pmatrix}2 & 2\\\\ 1 & -1\\end{pmatrix}$", "$\\begin{pmatrix}4 & 2\\\\ 4 & -2\\end{pmatrix}$"],
            "predict": "La matriz pedida tiene como columnas $T(1,0)$ y $T(0,1)$, que no son los datos.",
            "hint": "$(1,0) = \\frac12[(1,1) + (1,-1)]$ y $(0,1) = \\frac12[(1,1) - (1,-1)]$.",
            "steps": [("Paso 1 · Primera columna", "$T(1,0) = \\frac12[(3,1) + (1,3)] = (2, 2)$.", "Linealidad."),
                      ("Paso 2 · Segunda columna", "$T(0,1) = \\frac12[(3,1) - (1,3)] = (1, -1)$.", ""),
                      ("Paso 3 · Control", "$\\begin{pmatrix}2 & 1\\\\ 2 & -1\\end{pmatrix}\\begin{pmatrix}1\\\\1\\end{pmatrix} = \\begin{pmatrix}3\\\\1\\end{pmatrix}$ ✓", "")],
            "ans": "a", "final": "$\\begin{pmatrix}2 & 1\\\\ 2 & -1\\end{pmatrix}$.",
            "wrong": "b) pone las imágenes dadas como columnas, como si los vectores dados fueran los canónicos. c) es la transpuesta. d) olvida dividir por 2.",
        },
        {
            "title": "Valores y vectores propios", "diff": 2,
            "stmt": "Sea $A = \\begin{pmatrix}4 & 1\\\\ 2 & 3\\end{pmatrix}$. ¿Cuál afirmación es CORRECTA?",
            "opts": ["Sus valores propios son 5 y 2, y $(1,1)$ es vector propio de 5.", "Sus valores propios son 4 y 3.", "Sus valores propios son 5 y 2, y $(1,1)$ es vector propio de 2.", "No es diagonalizable."],
            "predict": "La traza es 7 y el determinante 10: los valores propios suman 7 y multiplican 10.",
            "hint": "$\\lambda^2 - 7\\lambda + 10 = 0$.",
            "steps": [("Paso 1 · Polinomio", "$\\lambda^2 - 7\\lambda + 10 = (\\lambda - 5)(\\lambda - 2)$.", ""),
                      ("Paso 2 · Vector", "$A(1,1) = (5,5) = 5(1,1)$.", "")],
            "ans": "a", "final": "Valores propios 5 y 2; $(1,1)$ corresponde a 5.",
            "wrong": "b) lee la diagonal, pero A no es triangular. c) asigna mal el vector. d) dos valores propios distintos garantizan que es diagonalizable.",
        },
        {
            "title": "Matrices simétricas", "diff": 2,
            "stmt": "A es una matriz real simétrica de 3x3. ¿Cuál afirmación es SIEMPRE verdadera?",
            "opts": ["Sus valores propios son reales y A es diagonalizable.", "A es invertible.", "Sus valores propios son positivos.", "$A^2 = I$."],
            "predict": "Piensa en contraejemplos simples: la matriz nula es simétrica.",
            "hint": "Teorema espectral.",
            "steps": [("Paso 1 · Teorema espectral", "Toda simétrica real se escribe $A = QDQ^T$ con Q ortogonal y D real.", ""),
                      ("Paso 2 · Descartar", "La matriz nula es simétrica, no invertible, con valores propios 0, y $0^2 \\ne I$.", "Un contraejemplo descarta b), c) y d).")],
            "ans": "a", "final": "Valores propios reales y diagonalizable.",
            "wrong": "b) la matriz nula es simétrica y no invertible. c) eso es ser definida positiva, que es más fuerte. d) solo vale para algunas matrices, como reflexiones.",
        },
    ],
    "trampas": [
        ("det(kA) = k det(A)", "Es $k^n\\det A$. En una 3x3, $\\det(2A) = 8\\det A$. La alternativa con un solo factor k siempre está."),
        ("Contar parámetros como dimensión", "Un subespacio con 4 parámetros puede tener dimensión 2. Hay que eliminar los vectores dependientes antes de contar."),
        ("Producto de simétricas", "La suma de simétricas es simétrica; el producto no siempre. Prueba con $\\begin{pmatrix}1 & 0\\\\ 0 & 0\\end{pmatrix}$ y $\\begin{pmatrix}0 & 1\\\\ 1 & 0\\end{pmatrix}$."),
        ("Matriz de T con las imágenes dadas", "Si te dan T de vectores que no son canónicos, las imágenes no son las columnas de la matriz canónica. Hay que pasar por linealidad o por $YP^{-1}$."),
        ("Leer valores propios en la diagonal", "Solo vale en matrices triangulares o diagonales. En otro caso usa traza y determinante."),
        ("Olvidar invertir el orden", "$(AB)^{-1} = B^{-1}A^{-1}$ y $(AB)^T = B^TA^T$."),
    ],
    "practica": [
        {"q": "¿Cuál es el rango de $\\begin{pmatrix}1 & 2 & 3\\\\ 2 & 4 & 6\\\\ 1 & 0 & 1\\end{pmatrix}$?",
         "opts": ["2", "3", "1", "0"], "ans": "a",
         "fb": ["Correcta: la segunda fila es el doble de la primera y la tercera no es múltiplo de la primera.", "Las dos primeras filas son dependientes.", "Las filas 1 y 3 no son proporcionales.", "Solo la matriz nula tiene rango 0."]},
        {"q": "El sistema $x + 2y = 3$, $2x + 4y = k$ no tiene solución cuando:",
         "opts": ["k ≠ 6", "k = 6", "k = 0", "nunca"], "ans": "a",
         "fb": ["Correcta: las rectas son paralelas y solo coinciden si k = 6.", "Con k = 6 son la misma recta: infinitas soluciones.", "Con k = 0 tampoco hay solución, pero no es el único caso.", "Para k distinto de 6 no hay solución."]},
        {"q": "¿Cuánto vale el determinante de $\\begin{pmatrix}2 & 5 & 7\\\\ 0 & -1 & 4\\\\ 0 & 0 & 3\\end{pmatrix}$?",
         "opts": ["−6", "6", "−30", "4"], "ans": "a",
         "fb": ["Correcta: es triangular, así que es $2 \\cdot (-1) \\cdot 3$.", "Pierde el signo de −1.", "Multiplica también los elementos fuera de la diagonal.", "Suma la diagonal (es la traza)."]},
        {"q": "A y B son 2x2 con $\\det A = 4$ y $\\det B = 0{,}5$. ¿Cuánto vale $\\det(A^{-1}B)$?",
         "opts": ["0,125", "2", "8", "−2"], "ans": "a",
         "fb": ["Correcta: $(1/4)(0{,}5) = 0{,}125$.", "Es $\\det(AB)$.", "Es $\\det A / \\det B$.", "La inversa no cambia el signo."]},
        {"q": "Para matrices cuadradas A y B del mismo tamaño, ¿cuál afirmación es siempre verdadera?",
         "opts": ["$\\det(A^T) = \\det A$", "$AB = BA$", "$\\det(A + B) = \\det A + \\det B$", "$(AB)^{-1} = A^{-1}B^{-1}$"], "ans": "a",
         "fb": ["Correcta: transponer no cambia el determinante.", "El producto de matrices no es conmutativo en general.", "El determinante no es lineal en la suma.", "El orden se invierte: $B^{-1}A^{-1}$."]},
        {"q": "¿Los vectores $(1,0,1)$, $(0,1,1)$ y $(1,1,2)$ forman una base de $\\mathbb R^3$?",
         "opts": ["No, porque el tercero es la suma de los dos primeros.", "Sí, porque son 3 vectores en $\\mathbb R^3$.", "Sí, porque ninguno es múltiplo de otro.", "No, porque tienen componentes repetidas."], "ans": "a",
         "fb": ["Correcta: son dependientes y el determinante de la matriz que forman es 0.", "Tres vectores no bastan: tienen que ser independientes.", "Que no sean múltiplos de a pares no asegura independencia.", "Las componentes repetidas no importan."]},
        {"q": "¿Cuál es la matriz canónica de la rotación de 90° en sentido antihorario en $\\mathbb R^2$?",
         "opts": ["$\\begin{pmatrix}0 & -1\\\\ 1 & 0\\end{pmatrix}$", "$\\begin{pmatrix}0 & 1\\\\ -1 & 0\\end{pmatrix}$", "$\\begin{pmatrix}1 & 0\\\\ 0 & -1\\end{pmatrix}$", "$\\begin{pmatrix}-1 & 0\\\\ 0 & -1\\end{pmatrix}$"], "ans": "a",
         "fb": ["Correcta: $\\mathbf e_1 \\mapsto (0,1)$ y $\\mathbf e_2 \\mapsto (-1,0)$.", "Es la rotación en sentido horario.", "Es la reflexión respecto del eje X.", "Es la rotación de 180°."]},
        {"q": "¿Cuáles son los valores propios de $\\begin{pmatrix}3 & 1\\\\ 0 & -2\\end{pmatrix}$?",
         "opts": ["3 y −2", "3 y 1", "1 y −6", "3 y 2"], "ans": "a",
         "fb": ["Correcta: en una triangular son los elementos de la diagonal.", "Toma la primera fila.", "Son la traza y el determinante, no los valores propios.", "Pierde el signo."]},
        {"q": "¿Cuál de estas matrices es definida positiva?",
         "opts": ["$\\begin{pmatrix}2 & 1\\\\ 1 & 2\\end{pmatrix}$", "$\\begin{pmatrix}1 & 2\\\\ 2 & 1\\end{pmatrix}$", "$\\begin{pmatrix}0 & 1\\\\ 1 & 0\\end{pmatrix}$", "$\\begin{pmatrix}-1 & 0\\\\ 0 & 2\\end{pmatrix}$"], "ans": "a",
         "fb": ["Correcta: valores propios 1 y 3, o bien $a = 2 &gt; 0$ y $\\det = 3 &gt; 0$.", "Su determinante es −3: tiene un valor propio negativo.", "Valores propios 1 y −1.", "Tiene un valor propio negativo en la diagonal."]},
        {"q": "Una matriz A de 3x5 tiene rango 3. ¿Cuál es la dimensión de su espacio nulo?",
         "opts": ["2", "3", "0", "5"], "ans": "a",
         "fb": ["Correcta: rango + nulidad = número de columnas = 5.", "Es el rango.", "Solo si el rango fuera 5, imposible con 3 filas.", "Es el número de columnas."]},
    ],
    "formulas": [
        ("Sistemas e inversa", [
            ("rango(A) = rango([A|b]) = n", "solución única", "n incógnitas"),
            ("rango(A) = rango([A|b]) &lt; n", "infinitas soluciones", "n − rango parámetros"),
            ("rango(A) &lt; rango([A|b])", "sin solución", "fila 0 = c"),
            ("$\\frac{1}{ad-bc}\\begin{pmatrix}d & -b\\\\ -c & a\\end{pmatrix}$", "inversa 2x2", "$ad - bc \\ne 0$"),
        ]),
        ("Determinantes", [
            ("$\\det(kA) = k^n\\det A$", "escalar por matriz", "A de n×n"),
            ("$\\det(AB) = \\det A\\det B$", "producto", "cuadradas"),
            ("$\\det A^{-1} = 1/\\det A$", "inversa", "A invertible"),
            ("$\\det A^T = \\det A$", "transpuesta", "siempre"),
        ]),
        ("Subespacios y transformaciones", [
            ("rango + nulidad = n", "teorema del rango", "n columnas"),
            ("$[T] = [T(\\mathbf e_1) \\cdots T(\\mathbf e_n)]$", "matriz canónica", "T lineal"),
            ("$[T] = YP^{-1}$", "desde imágenes de otra base", "P invertible"),
        ]),
        ("Valores propios", [
            ("$\\det(A - \\lambda I) = 0$", "valores propios", "A cuadrada"),
            ("$\\lambda_1 + \\lambda_2 = \\operatorname{tr}A$, $\\lambda_1\\lambda_2 = \\det A$", "atajo 2x2", "siempre"),
            ("$A = PDP^{-1}$", "diagonalización", "n vectores propios independientes"),
            ("$A = QDQ^T$", "simétrica real", "Q ortogonal"),
        ]),
    ],
}
