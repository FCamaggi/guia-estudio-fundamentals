"""Unidad U6 · Dinámica (M2). Fuente del fragmento unidades/u06-dinamica.html."""
from gen_unit import eq

UNIT = {
    "id": "u06",
    "num": "DIN",
    "title": "Dinámica",
    "file": "u06-dinamica.html",
    "weight": "12 preguntas de 48 en el módulo 2 · unos 52 minutos",
    "registro_ej": ["Guía 1'2027 P18", "Leyes de Newton", "Concepto: puse el roce en el mismo sentido para los dos bloques", "El roce se opone al movimiento relativo, con sentido contrario en cada bloque"],
    "mapa": {
        "key": "Las preguntas de Dinámica del Fundamentals se resuelven casi siempre con una de cuatro herramientas: una relación geométrica derivada en el tiempo (vínculos), un diagrama de cuerpo libre con la segunda ley, un balance de energía o una conservación de momentum. Lo difícil es elegir la herramienta en el primer minuto; los cálculos son cortos.",
        "goals": [
            "Plantear un vínculo geométrico y derivarlo para relacionar velocidades o tasas de cambio.",
            "Dibujar el diagrama de cuerpo libre de bloques, poleas y planos con roce y obtener aceleraciones y fuerzas.",
            "Usar trabajo y energía (con resortes y roce) y la condición de contacto en curvas.",
            "Aplicar impulso, conservación de momentum y choques.",
            "Resolver rotación de cuerpo rígido en el plano: momento de inercia, torque, energía y rodadura.",
            "Revisar dimensiones para descartar alternativas.",
        ],
        "exam": [
            "Cinemática y vínculos (unidades 2 y 5 del curso): cuerdas y poleas, ángulos que cambian, partícula en lanzamiento vertical. Aparece en todas las guías.",
            "Leyes de Newton (unidad 3): bloques apilados con roce, planos inclinados, resortes. Suelen pedir una aceleración relativa o una fuerza de roce.",
            "Trabajo y energía (unidad 4): teorema trabajo-energía con un gráfico de K, resorte con roce, fuerza normal en una curva.",
            "Cuerpo rígido (unidad 6): placa o barra con fuerzas, reacción en un pivote, aceleración del centro de masa.",
            "Dimensiones (unidad 7): identificar una magnitud por sus dimensiones o detectar una equivalencia de unidades incorrecta.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P16 a P21, Guía 2'2026 P16 a P21 y Guía 2'2025 P16 a P21.",
        ],
        "extra": '<details class="prereq"><summary>Momentos de inercia que conviene saber de memoria</summary><p>Barra delgada de largo $L$: $mL^2/12$ por el centro y $mL^2/3$ por un extremo. Disco o cilindro macizo: $mR^2/2$. Aro o cilindro hueco delgado: $mR^2$. Esfera maciza: $\\tfrac{2}{5}mR^2$. Placa rectangular $a\\times b$ por el centro, eje perpendicular: $m(a^2+b^2)/12$. Teorema de Steiner: $I = I_{cm} + md^2$. Están en el Handbook (Dynamics, Mass Moment of Inertia, p. 123 y 124).</p></details>',
    },
    "teoria": [
        {
            "title": "Cinemática y vínculos",
            "body": """<p>Velocidad y aceleración son derivadas de la posición: $v = dx/dt$, $a = dv/dt$. Con aceleración constante:</p>"""
            + eq("Movimiento con aceleración constante", r"v = v_0 + at,\qquad x = x_0 + v_0 t + \tfrac12 a t^2,\qquad v^2 = v_0^2 + 2a\,\Delta x")
            + """<p>En un lanzamiento vertical la aceleración es $g$ hacia abajo <b>en todo momento</b>, incluido el punto más alto (ahí la velocidad es cero, no la aceleración). En un proyectil, el movimiento horizontal tiene velocidad constante y el vertical aceleración $-g$.</p>"""
            + eq("Movimiento circular", r"a_n = \frac{v^2}{R} = \omega^2 R \ \text{(hacia el centro)},\qquad a_t = \frac{dv}{dt}")
            + """<p><b>Movimiento relativo:</b> $\\vec v_{A} = \\vec v_{B} + \\vec v_{A/B}$. Dos cuerpos que se mueven en sentidos opuestos sobre guías paralelas se separan horizontalmente a $U+V$.</p>
<p><b>Vínculos.</b> Cuando el enunciado da una cuerda, una barra apoyada o un ángulo que cambia, el método es siempre el mismo: (1) escribe la relación geométrica entre las variables (largo de cuerda constante, $\\tan\\theta = h/x$, Pitágoras), (2) deriva respecto del tiempo, (3) reemplaza los valores del instante. Ejemplo: si $\\tan\\theta = h/D$ con $h$ fijo, $\\dot\\theta = -\\dfrac{h\\,\\dot D}{D^2 + h^2}$.</p>
<p>En poleas: si un extremo de la cuerda está fijo al suelo y la cuerda pasa por una polea unida a un bloque, ese bloque se mueve a la mitad de la velocidad del extremo que se tira. Cuenta cuántos tramos de cuerda cambian de largo.</p>""",
            "hb": "Dynamics, Particle Kinematics (p. 114), Relative Motion (p. 115) y Plane Circular Motion (p. 116).",
        },
        {
            "title": "Leyes de Newton y roce",
            "body": eq("Segunda ley", r"\sum \vec F = m\vec a", "Una ecuación por eje y por cuerpo. Elige ejes en la dirección de la aceleración (por ejemplo, a lo largo del plano inclinado).")
            + """<p><b>Receta:</b> (1) diagrama de cuerpo libre de cada cuerpo, (2) segunda ley en cada eje, (3) ecuaciones de vínculo (misma aceleración si la cuerda es inextensible), (4) resolver.</p>
<p><b>Roce.</b> Cinético: $f_k = \\mu_k N$, opuesto al movimiento relativo entre las superficies. Estático: $f_s \\le \\mu_s N$; su valor es el que haga falta para que no haya deslizamiento, no necesariamente $\\mu_s N$. Si un bloque está en reposo en un plano inclinado, el roce vale $mg\\sin\\theta$.</p>
<p><b>Bloques apilados.</b> El roce entre ellos actúa sobre los dos con igual magnitud y sentidos opuestos (tercera ley). Para saber si deslizan, supón que se mueven juntos, calcula el roce necesario y compáralo con $\\mu_s N$.</p>
<p><b>Plano inclinado sin roce:</b> $a = g\\sin\\theta$. <b>Dos bloques por una polea en planos de ángulos θ y φ:</b> el sistema acelera hacia el lado de $m$ si $mg\\sin\\phi &gt; Mg\\sin\\theta$.</p>
<p><b>Ascensor:</b> la normal sobre una persona es $N = m(g + a)$ si acelera hacia arriba y $m(g - a)$ si acelera hacia abajo.</p>""",
            "hb": "Dynamics, Particle Kinetics (p. 119) y Friction (p. 122).",
        },
        {
            "title": "Trabajo y energía",
            "body": eq("Teorema trabajo-energía", r"W_{\text{todas las fuerzas}} = \Delta K = \tfrac12 m v_f^2 - \tfrac12 m v_i^2",
                       "Si te dan un gráfico de K contra t, el trabajo total entre dos instantes es la diferencia de K, sin importar lo que pase entremedio.")
            + eq("Energía mecánica con fuerzas no conservativas", r"K_i + U_i + W_{\text{nc}} = K_f + U_f,\qquad U_g = mgh,\qquad U_e = \tfrac12 k\,\delta^2",
                 "$\\delta$ es la deformación del resorte respecto de su largo natural, no su largo. El trabajo del roce cinético es $W = -f_k\\,d$ con $d$ la distancia recorrida.")
            + eq("Potencia", r"P = \frac{dW}{dt} = \vec F\cdot\vec v")
            + """<p><b>Normal en una curva.</b> En el punto más bajo de un tramo circular cóncavo: $N = mg + mv^2/R$ (mayor que el peso). En la cima de un tramo convexo: $N = mg - mv^2/R$ (menor que el peso; se pierde contacto si $v^2 &gt; gR$). En un tramo horizontal recto: $N = mg$.</p>
<p><b>Péndulo:</b> la tensión en un ángulo θ con la vertical es $T = mg\\cos\\theta + mv^2/L$.</p>""",
            "hb": "Dynamics, Principle of Work and Energy, Kinetic and Potential Energy, Power and Efficiency (p. 119 y 120).",
        },
        {
            "title": "Impulso, momentum y choques",
            "body": eq("Impulso y momentum", r"\vec J = \int \vec F\,dt = \Delta \vec p,\qquad \vec p = m\vec v",
                       "El impulso es el área bajo el gráfico de fuerza contra tiempo.")
            + """<p>Si la fuerza externa neta es cero (o despreciable durante un choque breve), el momentum total se conserva: $\\sum m_i \\vec v_i$ antes = después.</p>"""
            + eq("Coeficiente de restitución", r"e = \frac{v_{2f} - v_{1f}}{v_{1i} - v_{2i}}",
                 "$e = 1$ choque elástico (se conserva K), $e = 0$ plástico (quedan juntos, se pierde la máxima energía posible).")
            + eq("Centro de masa", r"\vec r_{cm} = \frac{\sum m_i \vec r_i}{\sum m_i},\qquad \sum \vec F_{\text{ext}} = M\vec a_{cm}",
                 "El centro de masa se mueve como una partícula con toda la masa y todas las fuerzas externas. Sirve para placas o sistemas con varias fuerzas.")
            + """<p><b>Momentum angular</b> de una partícula respecto de O: $\\vec L = \\vec r \\times m\\vec v$; se conserva si el torque externo respecto de O es nulo (por ejemplo, una fuerza central).</p>""",
            "hb": "Dynamics, Impulse and Momentum, Impact (p. 121).",
        },
        {
            "title": "Cuerpo rígido en el plano",
            "body": eq("Rotación respecto de un eje fijo o del centro de masa", r"\sum \tau = I\alpha,\qquad v = \omega r,\qquad a_t = \alpha r,\qquad a_n = \omega^2 r")
            + eq("Energía cinética de un cuerpo rígido", r"K = \tfrac12 M v_{cm}^2 + \tfrac12 I_{cm}\omega^2 = \tfrac12 I_O\,\omega^2 \ \text{(si rota en torno a O fijo)}")
            + """<p><b>Rodadura sin deslizar:</b> $v_{cm} = \\omega R$. Bajando una altura $h$ desde el reposo: $v = \\sqrt{\\dfrac{2gh}{1 + I_{cm}/(MR^2)}}$. Gana la carrera el de menor $I_{cm}/(MR^2)$: esfera maciza (2/5), luego disco (1/2), luego aro (1).</p>
<p><b>Barra articulada en un extremo</b>, soltada desde la horizontal: $\\alpha = \\dfrac{mg\\,L/2}{mL^2/3} = \\dfrac{3g}{2L}$. Al pasar por la vertical, $\\omega = \\sqrt{3g/L}$.</p>
<p><b>Reacción en un pivote.</b> Aplica $\\sum \\vec F = M\\vec a_{cm}$ al cuerpo. A lo largo de la barra, el centro de masa tiene aceleración centrípeta $\\omega^2 L/2$ hacia el pivote: la reacción en esa dirección es la que suma con la componente del peso para dar $M\\omega^2 L/2$.</p>""",
            "hb": "Dynamics, Plane Motion of a Rigid Body (p. 122), Mass Moment of Inertia y Parallel-Axis Theorem (p. 123 y 124), Kinetic Energy (p. 125).",
        },
        {
            "title": "Dimensiones y unidades",
            "body": """<p>Toda ecuación física tiene las mismas dimensiones a ambos lados. Úsalo para descartar alternativas en 30 segundos o para identificar una magnitud.</p>
<ul><li>Fuerza: N = kg·m/s², dimensiones $MLT^{-2}$.</li>
<li>Energía y trabajo: J = N·m = kg·m²/s², $ML^2T^{-2}$ (el torque tiene las mismas dimensiones).</li>
<li>Potencia: W = J/s, $ML^2T^{-3}$.</li>
<li>Momentum e impulso: kg·m/s = N·s, $MLT^{-1}$.</li></ul>
<p>El área bajo una curva $y(x)$ tiene dimensiones $[y][x]$, y la pendiente $[y]/[x]$. Si el área bajo potencia contra $X$ da $ML^3T^{-5}$, entonces $[X] = ML^3T^{-5}/(ML^2T^{-3}) = LT^{-2}$: es una aceleración.</p>""",
            "hb": "Units and Conversion Factors (p. 1 y 2).",
        },
    ],
    "ejemplos": [
        {
            "title": "Bote tirado desde un muelle", "diff": 2,
            "stmt": "Un bote es arrastrado hacia un muelle con una cuerda que pasa por una argolla 4,0 m sobre el nivel del bote. Desde el muelle se recoge la cuerda a 1,0 m/s. ¿Con qué rapidez se acerca el bote cuando está a 3,0 m (en horizontal) del muelle?",
            "opts": ["0,60 m/s", "1,0 m/s", "1,25 m/s", "1,67 m/s"],
            "predict": "La cuerda va inclinada, así que el bote tiene que moverse más rápido que la cuerda que se recoge.",
            "hint": "Relaciona el largo de la cuerda L con la distancia horizontal x y deriva.",
            "steps": [("Paso 1 · Geometría", "$L^2 = x^2 + 4^2$. Con $x = 3$: $L = 5$ m.", "La cuerda, la altura y la distancia forman un triángulo rectángulo."),
                      ("Paso 2 · Derivar", "$2L\\dot L = 2x\\dot x \\Rightarrow \\dot x = (L/x)\\dot L$.", "La altura es constante."),
                      ("Paso 3 · Reemplazar", "$|\\dot x| = (5/3)(1{,}0) = 1{,}67$ m/s.", "Solo interesa la magnitud.")],
            "ans": "d", "final": "1,67 m/s.",
            "wrong": "a) usa x/L en vez de L/x. b) supone que el bote va a la velocidad de la cuerda. c) usa L/4 (la altura en vez de x).",
        },
        {
            "title": "Lanzamiento horizontal", "diff": 1,
            "stmt": "Desde una azotea de 20 m de altura se lanza una pelota horizontalmente a 10 m/s. Con g = 10 m/s² y sin roce del aire, ¿a qué distancia horizontal del edificio cae?",
            "opts": ["10 m", "20 m", "28,3 m", "40 m"],
            "predict": "El tiempo de vuelo depende solo de la altura.",
            "hint": "Separa el movimiento en horizontal (velocidad constante) y vertical (caída libre).",
            "steps": [("Paso 1 · Tiempo de caída", "$20 = \\tfrac12 (10) t^2 \\Rightarrow t = 2$ s.", "La velocidad inicial vertical es cero."),
                      ("Paso 2 · Alcance", "$x = 10 \\times 2 = 20$ m.", "En horizontal no hay aceleración.")],
            "ans": "b", "final": "20 m.",
            "wrong": "a) usa t = 1 s. c) es la distancia en línea recta desde el punto de lanzamiento. d) usa $t = 4$ s (confunde $2h/g$ con $t$).",
        },
        {
            "title": "Bloque en la mesa y bloque colgando", "diff": 2,
            "stmt": "Un bloque de 3,0 kg sobre una mesa horizontal está unido por una cuerda, que pasa por una polea ideal en el borde, a un bloque de 2,0 kg que cuelga. El coeficiente de roce cinético entre la mesa y el bloque es 0,20. Con g = 10 m/s², ¿cuál es la aceleración del sistema?",
            "opts": ["4,0 m/s²", "2,8 m/s²", "1,6 m/s²", "6,7 m/s²"],
            "predict": "Sin roce sería 20/5 = 4 m/s². Con roce tiene que ser menos.",
            "hint": "Trata los dos bloques como un sistema que se mueve junto.",
            "steps": [("Paso 1 · Fuerzas en la dirección del movimiento", "A favor: peso del bloque colgante, 20 N. En contra: roce, $0{,}20 \\times 30 = 6$ N.", "La tensión es interna al sistema y se cancela."),
                      ("Paso 2 · Segunda ley", "$a = (20 - 6)/(3 + 2) = 2{,}8$ m/s².", "La masa total es la que se acelera.")],
            "ans": "b", "final": "2,8 m/s².",
            "wrong": "a) olvida el roce. c) usa el roce con el peso total (0,2·50 = 10 N) o se equivoca en la masa. d) divide solo por la masa de 3 kg.",
        },
        {
            "title": "Auto en la cima de una loma", "diff": 2,
            "stmt": "Un auto pasa por la cima de una loma que tiene forma de arco de circunferencia de radio 40 m. Con g = 10 m/s², ¿cuál es la máxima rapidez con la que puede pasar sin perder contacto con el camino?",
            "opts": ["14 m/s", "20 m/s", "28 m/s", "40 m/s"],
            "predict": "Mientras más rápido va, menor es la normal en la cima.",
            "hint": "Escribe la segunda ley en la dirección radial y pon N = 0.",
            "steps": [("Paso 1 · Segunda ley radial", "$mg - N = mv^2/R$.", "La aceleración centrípeta apunta hacia abajo, al centro del arco."),
                      ("Paso 2 · Límite", "$N = 0 \\Rightarrow v = \\sqrt{gR} = \\sqrt{400} = 20$ m/s.", "Perder contacto es que la normal llegue a cero.")],
            "ans": "b", "final": "20 m/s.",
            "wrong": "a) usa $\\sqrt{gR/2}$. c) usa $\\sqrt{2gR}$. d) iguala v a R.",
        },
        {
            "title": "Resorte y roce", "diff": 2,
            "stmt": "Un bloque de 2,0 kg comprime 10 cm un resorte de constante 800 N/m sobre una superficie horizontal. Se suelta desde el reposo; el bloque se separa del resorte y sigue deslizando. El coeficiente de roce cinético es 0,20 y g = 10 m/s². ¿Qué distancia total recorre desde que se suelta hasta detenerse?",
            "opts": ["0,10 m", "0,50 m", "1,0 m", "2,0 m"],
            "predict": "Toda la energía del resorte termina gastada por el roce.",
            "hint": "Balance de energía entre el inicio y el final, con el trabajo del roce.",
            "steps": [("Paso 1 · Energía inicial", "$U_e = \\tfrac12 (800)(0{,}10)^2 = 4{,}0$ J.", "Deformación de 0,10 m."),
                      ("Paso 2 · Roce", "$f_k = 0{,}20 \\times 2{,}0 \\times 10 = 4{,}0$ N.", "La normal es el peso."),
                      ("Paso 3 · Balance", "$4{,}0 - 4{,}0\\,d = 0 \\Rightarrow d = 1{,}0$ m.", "K inicial y final son cero; el roce actúa en todo el recorrido, también mientras el resorte empuja.")],
            "ans": "c", "final": "1,0 m.",
            "wrong": "a) es solo la compresión. b) usa un roce del doble (8 N) o la mitad de la energía. d) olvida el ½ de la energía elástica.",
        },
        {
            "title": "Choque plástico", "diff": 2,
            "stmt": "Un carro de 2,0 kg a 6,0 m/s choca con otro de 4,0 kg en reposo y quedan unidos. ¿Qué fracción de la energía cinética inicial se pierde en el choque?",
            "opts": ["0", "1/3", "1/2", "2/3"],
            "predict": "En un choque plástico siempre se pierde energía, así que descarta 0.",
            "hint": "Primero momentum para la velocidad final; después compara energías.",
            "steps": [("Paso 1 · Momentum", "$2(6) = 6\\,v_f \\Rightarrow v_f = 2{,}0$ m/s.", "No hay fuerza externa horizontal durante el choque."),
                      ("Paso 2 · Energías", "$K_i = \\tfrac12(2)(36) = 36$ J, $K_f = \\tfrac12(6)(4) = 12$ J.", "Energía cinética antes y después."),
                      ("Paso 3 · Fracción", "$(36 - 12)/36 = 2/3$.", "Se pierden 24 J de 36 J.")],
            "ans": "d", "final": "Se pierde 2/3 de la energía cinética.",
            "wrong": "a) supone choque elástico. b) es la fracción que se conserva. c) no corresponde a ningún cálculo correcto.",
        },
        {
            "title": "Barra que se suelta desde la horizontal", "diff": 3,
            "stmt": "Una barra homogénea de masa m y largo L está articulada sin roce en un extremo y se suelta desde el reposo en posición horizontal. ¿Cuál es su aceleración angular en el instante en que se suelta?",
            "opts": ["$g/(2L)$", "$g/L$", "$3g/(2L)$", "$3g/L$"],
            "predict": "Si fuera una masa puntual en el extremo sería g/L. La barra tiene la masa más cerca del eje.",
            "hint": "Torque del peso respecto del pivote e inercia respecto del extremo.",
            "steps": [("Paso 1 · Torque", "$\\tau = mg\\,L/2$.", "El peso actúa en el centro de la barra, a L/2 del pivote."),
                      ("Paso 2 · Inercia", "$I_O = mL^2/3$.", "Barra respecto de un extremo."),
                      ("Paso 3 · Segunda ley de rotación", "$\\alpha = \\tau/I_O = \\dfrac{mgL/2}{mL^2/3} = \\dfrac{3g}{2L}$.", "$\\sum\\tau = I\\alpha$ respecto del eje fijo.")],
            "ans": "c", "final": "$\\alpha = 3g/(2L)$.",
            "wrong": "a) usa $I = mL^2$, como si toda la masa estuviera en el extremo, con el torque correcto. b) trata la barra como una masa puntual en el extremo (brazo L e inercia $mL^2$). d) olvida que el peso actúa a L/2.",
        },
        {
            "title": "Disco que rueda por una rampa", "diff": 3,
            "stmt": "Un disco macizo parte del reposo y rueda sin deslizar por una rampa, bajando una altura de 1,2 m. Con g = 9,8 m/s², ¿cuál es la rapidez de su centro al llegar abajo?",
            "opts": ["2,80 m/s", "3,43 m/s", "3,96 m/s", "4,85 m/s"],
            "predict": "Parte de la energía se va en hacer girar el disco, así que la rapidez queda bajo la de un bloque sin roce, $\\sqrt{2gh} = 4{,}85$ m/s.",
            "hint": "Conservación de energía con K de traslación y de rotación, y $v = \\omega R$.",
            "steps": [("Paso 1 · Balance", "$Mgh = \\tfrac12 Mv^2 + \\tfrac12\\left(\\tfrac12 MR^2\\right)(v/R)^2 = \\tfrac34 Mv^2$.", "Rodar sin deslizar no disipa energía."),
                      ("Paso 2 · Despejar", "$v = \\sqrt{4gh/3} = \\sqrt{4(9{,}8)(1{,}2)/3} = 3{,}96$ m/s.", "")],
            "ans": "c", "final": "3,96 m/s.",
            "wrong": "d) ignora la rotación. b) es $\\sqrt{gh}$, que correspondería a un aro. a) usa $\\sqrt{2gh/3}$.",
        },
    ],
    "trampas": [
        ("Aceleración cero en el punto más alto", "En un lanzamiento vertical la velocidad es cero arriba, pero la aceleración sigue siendo g hacia abajo. Las alternativas que dicen que la aceleración es nula o cambia de magnitud son falsas."),
        ("Usar μN para el roce estático", "Si el cuerpo no desliza, el roce estático vale lo que haga falta para el equilibrio (por ejemplo mg sen θ en un plano). μs N es solo el máximo posible."),
        ("Confundir largo con deformación del resorte", "La energía elástica usa la deformación respecto del largo natural. Si el resorte mide 50 cm en un instante y su largo natural es 40 cm, la deformación es 10 cm."),
        ("Olvidar la energía de rotación", "Un cuerpo que rueda reparte su energía entre traslación y rotación. La alternativa $\\sqrt{2gh}$ es la trampa típica."),
        ("Signo del roce entre bloques apilados", "El roce actúa en sentidos opuestos sobre cada bloque. Para la aceleración relativa, resta las aceleraciones de cada bloque con su signo."),
        ("Momento de inercia respecto del eje equivocado", "$mL^2/12$ es por el centro y $mL^2/3$ por el extremo. Si el cuerpo gira en torno a un pivote, usa la inercia respecto de ese pivote o aplica Steiner."),
    ],
    "practica": [
        {"q": "Se lanza una piedra verticalmente hacia arriba a 20 m/s. Con g = 10 m/s², ¿qué altura máxima alcanza?",
         "opts": ["10 m", "20 m", "40 m", "2 m"], "ans": "b",
         "fb": ["Usa $v_0^2/(4g)$ o la mitad del valor correcto.", "Correcta: $h = v_0^2/(2g) = 400/20 = 20$ m.", "Olvida el 2 del denominador.", "Calcula el tiempo de subida (2 s) y lo trata como altura."]},
        {"q": "Una pelota lanzada hacia arriba llega a su punto más alto. En ese instante, su aceleración:",
         "opts": ["Es cero.", "Vale g y apunta hacia arriba.", "Vale g y apunta hacia abajo.", "Es mayor que g porque la pelota cambia de sentido."], "ans": "c",
         "fb": ["Lo que es cero es la velocidad.", "La gravedad siempre apunta hacia abajo.", "Correcta: sin roce del aire, la única fuerza es el peso.", "La aceleración es constante durante todo el vuelo."]},
        {"q": "Un bloque desliza sin roce por un plano inclinado 30°. Con g = 9,8 m/s², ¿cuál es su aceleración?",
         "opts": ["9,8 m/s²", "8,5 m/s²", "4,9 m/s²", "0"], "ans": "c",
         "fb": ["Sería una caída libre.", "Usa cos 30° en vez de sen 30°.", "Correcta: $a = g\\sin 30° = 4{,}9$ m/s².", "Sin roce el bloque no puede quedar en reposo."]},
        {"q": "Un bloque de 5,0 kg está en reposo sobre un plano inclinado 30°. El coeficiente de roce estático es 0,80 y g = 10 m/s². ¿Cuánto vale la fuerza de roce?",
         "opts": ["25 N", "35 N", "40 N", "43 N"], "ans": "a",
         "fb": ["Correcta: en reposo, el roce equilibra la componente del peso a lo largo del plano: $mg\\sin 30° = 25$ N.", "Es el máximo posible, $\\mu_s mg\\cos 30°$; no hace falta tanto.", "Usa $\\mu_s mg$ sin el coseno.", "Es la normal, $mg\\cos 30°$."]},
        {"q": "Una persona de 60 kg está de pie en un ascensor que acelera hacia arriba a 2,0 m/s². Con g = 10 m/s², ¿cuánto marca una balanza bajo sus pies (en newton)?",
         "opts": ["480 N", "600 N", "720 N", "120 N"], "ans": "c",
         "fb": ["Sería si acelerara hacia abajo.", "Es el peso; sin aceleración.", "Correcta: $N - mg = ma \\Rightarrow N = 60(12) = 720$ N.", "Es solo $ma$."]},
        {"q": "La energía cinética de un cuerpo pasa de 50 J a 200 J entre t = 1 s y t = 5 s, después de subir y bajar varias veces. ¿Cuánto trabajo hicieron todas las fuerzas en ese intervalo?",
         "opts": ["150 J", "250 J", "−150 J", "No se puede saber sin el gráfico completo."], "ans": "a",
         "fb": ["Correcta: el trabajo total es ΔK = 200 − 50 = 150 J, sin importar lo que pasó entremedio.", "Suma las energías.", "Signo invertido: la energía aumentó.", "El teorema trabajo-energía solo necesita los extremos."]},
        {"q": "Un motor sube una carga de 100 kg con velocidad constante de 2,0 m/s. Con g = 10 m/s², ¿qué potencia entrega?",
         "opts": ["200 W", "1000 W", "2000 W", "4000 W"], "ans": "c",
         "fb": ["Olvida g.", "Olvida la velocidad.", "Correcta: con velocidad constante la fuerza iguala el peso, $P = Fv = 1000 \\times 2 = 2000$ W.", "Usa $v^2$."]},
        {"q": "Una pelota de 0,20 kg en reposo recibe un golpe cuya fuerza sube linealmente de 0 a 400 N y vuelve a 0 en un total de 0,050 s (gráfico triangular). ¿Con qué rapidez sale?",
         "opts": ["25 m/s", "50 m/s", "100 m/s", "10 m/s"], "ans": "b",
         "fb": ["Divide el área por 2 dos veces.", "Correcta: $J = \\tfrac12(0{,}050)(400) = 10$ N·s, $v = J/m = 50$ m/s.", "Usa el rectángulo en vez del triángulo.", "Es el impulso, no la velocidad."]},
        {"q": "Una esfera maciza, un disco macizo y un aro, de igual masa y radio, ruedan sin deslizar desde el reposo por la misma rampa. ¿En qué orden llegan abajo?",
         "opts": ["Los tres al mismo tiempo.", "Aro, disco, esfera.", "Esfera, disco, aro.", "Disco, esfera, aro."], "ans": "c",
         "fb": ["Llegarían juntos solo si deslizaran sin roce.", "Es el orden inverso.", "Correcta: gana el de menor $I/(MR^2)$: 2/5, 1/2 y 1.", "La esfera tiene menor inercia relativa que el disco."]},
        {"q": "¿Cuál de estas combinaciones tiene dimensiones de potencia?",
         "opts": ["Fuerza por velocidad", "Fuerza por tiempo", "Masa por velocidad al cuadrado", "Momentum dividido por tiempo"], "ans": "a",
         "fb": ["Correcta: $F v$ da $MLT^{-2}\\cdot LT^{-1} = ML^2T^{-3}$, como J/s.", "Es impulso.", "Tiene dimensiones de energía.", "Tiene dimensiones de fuerza."]},
    ],
    "formulas": [
        ("Cinemática", [
            ("$v^2 = v_0^2 + 2a\\Delta x$", "aceleración constante", "a constante"),
            ("$x = x_0 + v_0t + \\tfrac12at^2$", "posición", "a constante"),
            ("$a_n = v^2/R$", "aceleración centrípeta", "trayectoria circular"),
            ("$\\vec v_A = \\vec v_B + \\vec v_{A/B}$", "movimiento relativo", "ejes que se trasladan"),
        ]),
        ("Fuerzas", [
            ("$\\sum\\vec F = m\\vec a$", "segunda ley", "masa constante"),
            ("$f_k = \\mu_k N$", "roce cinético", "hay deslizamiento"),
            ("$f_s \\le \\mu_s N$", "roce estático", "no hay deslizamiento"),
            ("$N = mg \\pm mv^2/R$", "normal en curva", "+ en un valle, − en una cima"),
        ]),
        ("Energía y momentum", [
            ("$W = \\Delta K$", "trabajo de todas las fuerzas", "siempre"),
            ("$U_e = \\tfrac12k\\delta^2$", "energía elástica", "δ desde el largo natural"),
            ("$P = Fv$", "potencia", "F paralela a v"),
            ("$J = \\int F\\,dt = \\Delta p$", "impulso", "área bajo F(t)"),
            ("$e = (v_{2f}-v_{1f})/(v_{1i}-v_{2i})$", "restitución", "choque en línea"),
        ]),
        ("Cuerpo rígido", [
            ("$\\sum\\tau = I\\alpha$", "segunda ley de rotación", "eje fijo o centro de masa"),
            ("$I = I_{cm} + md^2$", "Steiner", "ejes paralelos"),
            ("$K = \\tfrac12Mv_{cm}^2 + \\tfrac12I_{cm}\\omega^2$", "energía de un rígido", "movimiento plano"),
            ("$v_{cm} = \\omega R$", "rodadura sin deslizar", "contacto sin deslizar"),
        ]),
    ],
}
