"""Unidad U8 · Electricidad y Magnetismo (M2). Fuente del fragmento unidades/u08-electromagnetismo.html."""
from gen_unit import eq

UNIT = {
    "id": "u08",
    "num": "EYM",
    "title": "Electricidad y Magnetismo",
    "file": "u08-electromagnetismo.html",
    "weight": "12 preguntas de 48 en el módulo 2 · unos 52 minutos",
    "registro_ej": ["Guía 1'2027 P27", "Inducción", "Concepto: puse voltaje mientras la espira estaba entera dentro del campo", "Solo hay fem mientras el flujo cambia: al entrar y al salir, con signos opuestos"],
    "mapa": {
        "key": "Electricidad y Magnetismo en el Fundamentals premia entender el comportamiento más que calcular: conductores en equilibrio, líneas de campo, Gauss sin integrales, cómo cambia un capacitor o una resistencia al cambiar sus dimensiones, y la ley de Lenz. Ya aprobaste FIS1533, así que esta unidad es un repaso orientado a alternativas.",
        "goals": [
            "Leer líneas de campo y aplicar Coulomb y Gauss en situaciones simétricas sin integrar.",
            "Usar que un conductor en equilibrio tiene campo nulo adentro, es equipotencial y lleva su carga en la superficie.",
            "Calcular capacitancias, energía almacenada y el efecto de un dieléctrico.",
            "Resolver circuitos DC con resistencias, potencia, fem con resistencia interna y Kirchhoff.",
            "Analizar circuitos RC y RL en el tiempo y su estado final.",
            "Aplicar Faraday y Lenz a espiras que se mueven o campos que cambian.",
        ],
        "exam": [
            "Campo eléctrico y Gauss: líneas de campo de varias cargas, densidad de carga en un conductor, campo dentro de un cascarón conductor, flujo a través de una superficie.",
            "Potencial: perfiles de V(r) de distribuciones esféricas y conductores.",
            "Capacitores: cómo cambia C al cambiar dimensiones o permitividad, energía al final de la carga.",
            "Corriente y circuitos: unidades, conductividad de un alambre, qué ampolleta disipa más, resistencia equivalente.",
            "Inducción e inductancia: ley de Lenz, espira que cae a través de un campo, solenoide y espira en movimiento, inductancia que cambia en el tiempo.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P22 a P27, Guía 2'2026 P22 a P27 y Guía 2'2025 P22 a P27. Para más profundidad, tus guías de FIS1533 y el resuelto Fondedoc 2017 de EyM (repo privado).",
        ],
        "extra": '<details class="prereq"><summary>Constantes</summary><p>$k = 1/(4\\pi\\varepsilon_0) = 8{,}99\\cdot10^9$ N·m²/C², $\\varepsilon_0 = 8{,}85\\cdot10^{-12}$ F/m, $\\mu_0 = 4\\pi\\cdot10^{-7}$ T·m/A, $e = 1{,}60\\cdot10^{-19}$ C. Están en Electrical and Computer Engineering (p. 355) y en Units and Conversion Factors.</p></details>',
    },
    "teoria": [
        {
            "title": "Carga, campo eléctrico y Gauss",
            "body": eq("Coulomb y campo de una carga puntual", r"F = k\frac{|q_1q_2|}{r^2},\qquad E = k\frac{|q|}{r^2}",
                       "La fuerza es atractiva entre cargas de distinto signo. El campo apunta alejándose de una carga positiva.")
            + """<p><b>Líneas de campo.</b> Salen de las cargas positivas y entran en las negativas; el número de líneas es proporcional a la carga y su densidad a la magnitud del campo. Nunca se cruzan. Si de dos cargas salen líneas y no hay ninguna que las reciba, ambas son del mismo signo.</p>"""
            + eq("Ley de Gauss", r"\Phi_E = \oint \vec E\cdot d\vec A = \frac{Q_{\text{enc}}}{\varepsilon_0}",
                 "El flujo depende solo de la carga encerrada: no cambia con el tamaño ni la forma de la superficie, ni con la posición de la carga dentro de ella.")
            + """<ul><li>Esfera con carga total $Q$ (fuera de ella): $E = kQ/r^2$, como una carga puntual.</li>
<li>Plano infinito: $E = \\sigma/(2\\varepsilon_0)$, uniforme. Dos placas con $+\\sigma$ y $-\\sigma$: $E = \\sigma/\\varepsilon_0$ entre ellas y cero afuera.</li>
<li>Hilo infinito: $E = \\lambda/(2\\pi\\varepsilon_0 r)$.</li></ul>
<p><b>Conductor en equilibrio electrostático:</b> campo nulo en su interior; toda la carga neta está en la superficie; el campo justo afuera es perpendicular a la superficie y vale $\\sigma/\\varepsilon_0$. Si hay una carga $q$ en una cavidad, en la superficie interior se induce $-q$ y en la exterior $+q$ (más la carga propia del conductor). Una carga positiva frente a una lámina conductora atrae carga negativa, que se concentra en la zona más cercana a la carga.</p>""",
            "hb": "Electrical and Computer Engineering, Electrostatics (p. 355).",
        },
        {
            "title": "Potencial eléctrico",
            "body": eq("Potencial y trabajo", r"V = k\frac{q}{r},\qquad \Delta U = q\,\Delta V,\qquad E_r = -\frac{dV}{dr}",
                       "El potencial es escalar: se suman con signo. El trabajo del agente externo para llevar una carga de A a B a velocidad constante es $q(V_B - V_A)$.")
            + """<ul><li>Un conductor es <b>equipotencial</b>: dentro de él V es constante (no cero) y igual al de su superficie. En un gráfico de V(r), el tramo plano corresponde al interior de un conductor o a una región sin campo.</li>
<li>Donde V(r) tiene pendiente, hay campo; donde la pendiente es mayor, el campo es más intenso.</li>
<li>Una carga positiva libre se mueve hacia menor potencial; una negativa, hacia mayor potencial.</li></ul>""",
            "hb": "Electrical and Computer Engineering, Voltage (p. 356).",
        },
        {
            "title": "Capacitores y dieléctricos",
            "body": eq("Capacitancia y energía", r"C = \frac{Q}{V},\qquad C_{\text{placas}} = \frac{\varepsilon A}{d} = \frac{\kappa\varepsilon_0 A}{d},\qquad U = \tfrac12 CV^2 = \frac{Q^2}{2C}")
            + eq("Combinaciones", r"C_{\text{paralelo}} = C_1 + C_2,\qquad \frac{1}{C_{\text{serie}}} = \frac{1}{C_1} + \frac{1}{C_2}",
                 "Al revés que las resistencias.")
            + """<p><b>Escalamiento:</b> C crece con el área y la permitividad y disminuye con la separación. Duplicar el diámetro de unas placas circulares cuadruplica el área; si además la permitividad se reduce a la mitad, C se duplica.</p>
<p><b>Dieléctrico:</b> multiplica C por $\\kappa$. Si el capacitor sigue conectado a la batería, V queda fijo y Q y U se multiplican por $\\kappa$. Si está aislado, Q queda fija, y V y U se dividen por $\\kappa$.</p>
<p>Al cargar un capacitor con una batería a través de una resistencia, la energía final almacenada es $\\tfrac12 CV^2$, sin importar el valor de R (R solo cambia el tiempo de carga).</p>""",
            "hb": "Electrical and Computer Engineering, Capacitors and Inductors (p. 358 y 359).",
        },
        {
            "title": "Corriente, resistencia y circuitos DC",
            "body": eq("Corriente y resistencia", r"I = \frac{dq}{dt},\qquad V = IR,\qquad R = \frac{\rho L}{A} = \frac{L}{\sigma A},\qquad P = VI = I^2R = \frac{V^2}{R}",
                       "La corriente se mide en ampere (A = C/s). $\\rho$ es la resistividad (Ω·m) y $\\sigma = 1/\\rho$ la conductividad (Ω⁻¹·m⁻¹).")
            + eq("Combinaciones", r"R_{\text{serie}} = R_1 + R_2,\qquad \frac{1}{R_{\text{paralelo}}} = \frac{1}{R_1} + \frac{1}{R_2}")
            + """<p><b>Kirchhoff:</b> la suma de corrientes que entran a un nodo es cero; la suma de voltajes en una malla cerrada es cero. Una batería real con fem $\\varepsilon$ y resistencia interna $r$ entrega $V_{\\text{bornes}} = \\varepsilon - Ir$.</p>
<p><b>Ampolletas:</b> el dato nominal ($P_n$ a $V_n$) fija la resistencia, $R = V_n^2/P_n$. En paralelo todas reciben el mismo voltaje y disipa más la de menor R ($P = V^2/R$). En serie todas llevan la misma corriente y disipa más la de mayor R ($P = I^2R$). Una ampolleta de 24 V conectada a 12 V disipa la cuarta parte de su potencia nominal.</p>
<p><b>Estirar un alambre</b> a volumen constante hasta $n$ veces su largo divide su área por $n$, así que R se multiplica por $n^2$.</p>""",
            "hb": "Electrical and Computer Engineering, Current y Resistivity (p. 356), Resistors in Series and Parallel y Power Absorbed (p. 357).",
        },
        {
            "title": "Circuitos RC, RL y LC",
            "body": eq("Carga de un capacitor y crecimiento de corriente en un inductor", r"v_C(t) = V_0\left(1 - e^{-t/RC}\right),\qquad i_L(t) = \frac{V_0}{R}\left(1 - e^{-tR/L}\right)",
                       "Constante de tiempo $\\tau = RC$ o $\\tau = L/R$. En una constante de tiempo se alcanza el 63 % del valor final; en 5τ, más del 99 %.")
            + eq("Inductor", r"v_L = L\frac{di}{dt},\qquad U_L = \tfrac12 L i^2,\qquad \omega_{LC} = \frac{1}{\sqrt{LC}}")
            + """<ul><li><b>Después de mucho tiempo en DC:</b> el capacitor se comporta como circuito abierto (no pasa corriente) y el inductor como un cable (voltaje cero).</li>
<li><b>Justo al conectar:</b> un capacitor descargado se comporta como un cable y un inductor sin corriente como circuito abierto.</li>
<li>Si la inductancia cambia en el tiempo con corriente constante, el voltaje es $v = \\dfrac{d(Li)}{dt} = I\\dfrac{dL}{dt}$: aparece voltaje aunque la corriente no cambie.</li>
<li>En un LC ideal la energía oscila entre el capacitor y el inductor; en un RLC se va disipando en R.</li></ul>""",
            "hb": "Electrical and Computer Engineering, Capacitors and Inductors (p. 358) y DC Circuits, transitorios RC y RL (p. 361).",
        },
        {
            "title": "Magnetismo e inducción",
            "body": eq("Fuerzas y campos magnéticos", r"\vec F = q\vec v\times\vec B,\qquad \vec F = I\vec L\times\vec B,\qquad B_{\text{hilo}} = \frac{\mu_0 I}{2\pi r},\qquad B_{\text{solenoide}} = \mu_0 n I",
                       "Regla de la mano derecha para el sentido. No existen monopolos magnéticos: las líneas de B son cerradas.")
            + eq("Faraday y Lenz", r"\varepsilon = -\frac{d\Phi_B}{dt},\qquad \Phi_B = \int \vec B\cdot d\vec A,\qquad \varepsilon_{\text{mov}} = B\ell v",
                 "El signo menos es la ley de Lenz: la corriente inducida genera un campo que se opone al cambio de flujo.")
            + """<p><b>Cómo aplicar Lenz en tres preguntas:</b> (1) ¿hacia dónde apunta B a través de la espira? (2) ¿el flujo aumenta o disminuye? (3) la corriente inducida crea un campo en contra del aumento o a favor de lo que se pierde.</p>
<p><b>Espira que atraviesa una región con campo:</b> hay fem solo mientras el flujo cambia, es decir, al entrar y al salir, y con signos opuestos en cada caso. Mientras está completamente dentro de un campo uniforme, el flujo es constante y la fem es cero. Si la espira cae acelerando, la fem al salir es mayor que al entrar porque va más rápido.</p>
<p>Una espira que se acerca a un imán o a un solenoide ve aumentar el flujo: la corriente inducida la hace comportarse como un imán que repele al que se acerca.</p>""",
            "hb": "Electrical and Computer Engineering, Magnetic Fields e Induced Voltage (p. 356).",
        },
    ],
    "ejemplos": [
        {
            "title": "Cómo cambia la fuerza de Coulomb", "diff": 1,
            "stmt": "Dos cargas puntuales se atraen con una fuerza F. Si una de las cargas se triplica y la distancia entre ellas se duplica, la nueva fuerza es:",
            "opts": ["$6F$", "$3F/2$", "$3F/4$", "$F/12$"],
            "predict": "Triplicar la carga multiplica por 3; duplicar la distancia divide por 4.",
            "hint": "F es proporcional a $q_1q_2/r^2$.",
            "steps": [("Paso 1 · Proporción", "$F'/F = 3/2^2 = 3/4$.", "Ley de Coulomb.")],
            "ans": "c", "final": "$3F/4$.",
            "wrong": "a) multiplica por la distancia. b) divide por 2 en vez de por 4. d) divide por 3 en vez de multiplicar.",
        },
        {
            "title": "Carga inducida en un cascarón conductor", "diff": 2,
            "stmt": "Una carga puntual $+q$ está en el centro de un cascarón esférico conductor que tiene carga neta cero. ¿Qué carga hay en las superficies interior y exterior del cascarón?",
            "opts": ["Interior 0 y exterior 0", "Interior $-q$ y exterior $+q$", "Interior $+q$ y exterior $-q$", "Interior $-q$ y exterior 0"],
            "predict": "Dentro del metal el campo tiene que ser cero.",
            "hint": "Usa una superficie de Gauss dentro del metal del cascarón.",
            "steps": [("Paso 1 · Gauss dentro del metal", "E = 0 ahí, así que la carga encerrada es cero: en la superficie interior hay $-q$.", "Conductor en equilibrio."),
                      ("Paso 2 · Carga neta", "El cascarón es neutro: $-q + Q_{ext} = 0 \\Rightarrow Q_{ext} = +q$.", "La carga se conserva.")],
            "ans": "b", "final": "Interior −q, exterior +q.",
            "wrong": "a) ignora la inducción. c) invierte los signos. d) no conserva la carga neta del cascarón.",
        },
        {
            "title": "Trabajo para acercar una carga", "diff": 2,
            "stmt": "Una carga fija de 4,0 nC está en el origen. ¿Cuánto trabajo debe hacer un agente externo para llevar lentamente una carga de 2,0 μC desde 2,0 m hasta 1,0 m del origen? Use $k = 9{,}0\\cdot10^9$ N·m²/C².",
            "opts": ["36 μJ", "18 μJ", "−36 μJ", "72 μJ"],
            "predict": "Acercar dos cargas del mismo signo requiere trabajo positivo.",
            "hint": "$W = q(V_f - V_i)$.",
            "steps": [("Paso 1 · Diferencia de potencial", "$\\Delta V = kQ(1/1 - 1/2) = 9\\cdot10^9 \\times 4\\cdot10^{-9} \\times 0{,}5 = 18$ V.", "Potencial de una carga puntual."),
                      ("Paso 2 · Trabajo", "$W = 2\\cdot10^{-6} \\times 18 = 3{,}6\\cdot10^{-5}$ J $= 36$ μJ.", "Trabajo del agente externo a velocidad constante.")],
            "ans": "a", "final": "36 μJ.",
            "wrong": "b) olvida multiplicar ΔV = 18 V por 2 μC (usa q = 1 μC). c) es el trabajo del campo, no del agente. d) duplica el resultado (usa ΔV = 36 V).",
        },
        {
            "title": "Dieléctrico en un capacitor aislado", "diff": 2,
            "stmt": "Un capacitor de placas paralelas se carga y luego se desconecta de la batería. Después se llena el espacio entre placas con un dieléctrico de constante κ = 3. Si la energía almacenada era U, ¿cuánto vale ahora?",
            "opts": ["$3U$", "$U$", "$U/3$", "$U/9$"],
            "predict": "Desconectado, la carga no puede cambiar.",
            "hint": "Usa $U = Q^2/(2C)$ con Q fija.",
            "steps": [("Paso 1 · Qué queda fijo", "Q constante y C pasa a 3C.", "El capacitor está aislado."),
                      ("Paso 2 · Energía", "$U' = Q^2/(2\\cdot3C) = U/3$.", "El dieléctrico es atraído hacia dentro: el campo hace trabajo y la energía baja.")],
            "ans": "c", "final": "$U/3$.",
            "wrong": "a) sería con la batería conectada (V fijo). b) ignora el dieléctrico. d) divide por κ dos veces.",
        },
        {
            "title": "Alambre estirado", "diff": 2,
            "stmt": "Un alambre de cobre de resistencia R se estira hasta el doble de su largo, sin cambiar su volumen ni su resistividad. ¿Cuál es su nueva resistencia?",
            "opts": ["$R/2$", "$R$", "$2R$", "$4R$"],
            "predict": "Más largo y más delgado: ambas cosas aumentan R.",
            "hint": "Si el volumen $AL$ no cambia y L se duplica, ¿qué pasa con A?",
            "steps": [("Paso 1 · Área", "$A' = A/2$.", "Volumen constante."),
                      ("Paso 2 · Resistencia", "$R' = \\rho(2L)/(A/2) = 4R$.", "$R = \\rho L/A$.")],
            "ans": "d", "final": "$4R$.",
            "wrong": "c) olvida que el área también disminuye. a) y b) no aplican la fórmula.",
        },
        {
            "title": "Corriente en una rama", "diff": 2,
            "stmt": "Una batería ideal de 12 V alimenta una resistencia de 4 Ω en serie con un paralelo de 6 Ω y 3 Ω. ¿Qué corriente pasa por la resistencia de 3 Ω?",
            "opts": ["0,67 A", "1,33 A", "2,0 A", "4,0 A"],
            "predict": "La corriente total se reparte; por la de 3 Ω pasa más que por la de 6 Ω.",
            "hint": "Resistencia equivalente, corriente total y luego voltaje del paralelo.",
            "steps": [("Paso 1 · Equivalente", "$6\\parallel3 = 2$ Ω; total $2 + 4 = 6$ Ω.", "Paralelo y serie."),
                      ("Paso 2 · Corriente total", "$I = 12/6 = 2{,}0$ A.", "Ley de Ohm."),
                      ("Paso 3 · Rama", "$V_{\\parallel} = 2 \\times 2 = 4$ V, $I_3 = 4/3 = 1{,}33$ A.", "Las ramas en paralelo tienen el mismo voltaje.")],
            "ans": "b", "final": "1,33 A.",
            "wrong": "a) es la corriente por la de 6 Ω. c) es la corriente total. d) aplica 12 V directo a la de 3 Ω.",
        },
        {
            "title": "Carga de un capacitor", "diff": 2,
            "stmt": "Un capacitor de 10 μF descargado se conecta en serie con una resistencia de 100 kΩ y una batería de 50 V. ¿Qué voltaje tiene el capacitor 2,0 s después de conectarlo?",
            "opts": ["6,8 V", "32 V", "43 V", "50 V"],
            "predict": "Primero calcula τ y mira cuántas constantes de tiempo son 2 s.",
            "hint": "$v_C = V_0(1 - e^{-t/RC})$.",
            "steps": [("Paso 1 · Constante de tiempo", "$\\tau = 10^5 \\times 10^{-5} = 1{,}0$ s.", "$\\tau = RC$."),
                      ("Paso 2 · Voltaje", "$50(1 - e^{-2}) = 50 \\times 0{,}865 = 43$ V.", "Han pasado 2τ.")],
            "ans": "c", "final": "43 V.",
            "wrong": "a) es $50e^{-2}$, lo que quedaría en una descarga; aquí el capacitor se está cargando. b) es el valor a 1τ. d) es el valor final, que requiere unas 5τ.",
        },
        {
            "title": "Corriente inducida por un campo que disminuye", "diff": 3,
            "stmt": "Una espira cuadrada de 0,20 m de lado y resistencia 2,0 Ω está en un campo magnético uniforme de 0,50 T perpendicular a su plano. El campo disminuye uniformemente hasta cero en 0,10 s. ¿Cuál es la corriente inducida y su sentido?",
            "opts": ["0,10 A, en el sentido que crea un campo igual al original dentro de la espira.", "0,10 A, en el sentido que crea un campo opuesto al original dentro de la espira.", "0,20 A, en el sentido que refuerza el campo original.", "0, porque el campo es uniforme."],
            "predict": "El flujo disminuye: la espira trata de mantenerlo.",
            "hint": "fem = ΔΦ/Δt, luego Ohm; el sentido sale de Lenz.",
            "steps": [("Paso 1 · Cambio de flujo", "$\\Delta\\Phi = 0{,}50 \\times 0{,}04 = 0{,}020$ Wb.", "Área $0{,}20^2 = 0{,}04$ m²."),
                      ("Paso 2 · Fem y corriente", "$\\varepsilon = 0{,}020/0{,}10 = 0{,}20$ V, $I = 0{,}20/2{,}0 = 0{,}10$ A.", "Faraday y Ohm."),
                      ("Paso 3 · Sentido", "La corriente refuerza el campo que se está perdiendo.", "Ley de Lenz.")],
            "ans": "a", "final": "0,10 A, reforzando el campo original.",
            "wrong": "b) se opone al campo en vez de al cambio. c) da la fem en volt como si fuera la corriente. d) el campo es uniforme pero cambia en el tiempo, así que el flujo cambia.",
        },
    ],
    "trampas": [
        ("Campo dentro de un conductor", "En equilibrio el campo dentro del metal es cero, aunque haya cargas cerca o dentro de una cavidad. Pero el potencial dentro no es cero: es constante."),
        ("Flujo que cambia con el tamaño de la superficie", "El flujo eléctrico solo depende de la carga encerrada. La alternativa 'baja porque las líneas están menos densas' es la trampa típica."),
        ("Capacitor conectado contra aislado", "Con batería, V fijo; aislado, Q fijo. Decide eso antes de calcular cómo cambian Q, V y U."),
        ("Ampolletas en serie", "En serie, la ampolleta de menor potencia nominal (mayor R) es la que brilla más. En paralelo es al revés."),
        ("Fem en una espira completamente dentro del campo", "Si la espira entera está dentro de un campo uniforme y constante, el flujo no cambia y no hay fem, aunque la espira se mueva."),
        ("Lenz al revés", "La corriente inducida se opone al cambio del flujo, no al campo. Si el flujo disminuye, la corriente refuerza el campo original."),
    ],
    "practica": [
        {"q": "¿Cuál de estas unidades equivale a 1 farad?",
         "opts": ["C/V", "V/C", "J/C", "C/s"], "ans": "a",
         "fb": ["Correcta: C = Q/V.", "Es la inversa.", "Es el volt.", "Es el ampere."]},
        {"q": "En un dibujo de líneas de campo, de la carga A salen 8 líneas y en la carga B terminan 4, y no hay más cargas. ¿Cuál es la relación entre las cargas?",
         "opts": ["$q_A = 2q_B$, ambas positivas", "$q_A = -2q_B$, con A positiva", "$q_A = -q_B/2$, con A negativa", "$q_A = q_B$"], "ans": "b",
         "fb": ["Las líneas que terminan en B indican que B es negativa.", "Correcta: el número de líneas es proporcional a la magnitud; salen de A (positiva) y entran en B (negativa).", "Las líneas salen de A, así que A es positiva.", "El número de líneas es distinto."]},
        {"q": "Dos placas planas muy grandes y paralelas tienen densidades $+\\sigma$ y $-\\sigma$. ¿Cuánto vale el campo afuera de las placas?",
         "opts": ["$\\sigma/\\varepsilon_0$", "$\\sigma/(2\\varepsilon_0)$", "0", "Disminuye como $1/r^2$"], "ans": "c",
         "fb": ["Es el campo entre las placas.", "Es el campo de una sola placa.", "Correcta: afuera los campos de ambas placas tienen igual magnitud y sentidos opuestos.", "Para planos infinitos el campo no decae con la distancia."]},
        {"q": "Una carga q está dentro de una caja cerrada. Si se mueve hacia una esquina sin salir de la caja, el flujo eléctrico total a través de la caja:",
         "opts": ["Aumenta.", "Disminuye.", "No cambia.", "Se hace cero."], "ans": "c",
         "fb": ["El flujo total no depende de dónde esté la carga dentro.", "Lo mismo: cambia la distribución del flujo entre las caras, no el total.", "Correcta: $\\Phi = q/\\varepsilon_0$ mientras q esté encerrada.", "Solo sería cero si la carga sale."]},
        {"q": "Dentro de una esfera conductora maciza cargada positivamente y en equilibrio:",
         "opts": ["E = 0 y V = 0.", "E = 0 y V es constante e igual al de la superficie.", "E es máximo en el centro.", "E disminuye como $1/r^2$ hacia el centro."], "ans": "b",
         "fb": ["El potencial no es cero; es el de la superficie.", "Correcta: conductor equipotencial con campo interior nulo.", "Dentro del conductor no hay campo.", "Eso pasa fuera de la esfera."]},
        {"q": "Dos capacitores de 2 μF y 3 μF se conectan en serie. ¿Cuál es la capacitancia equivalente?",
         "opts": ["5 μF", "1,2 μF", "6 μF", "0,83 μF"], "ans": "b",
         "fb": ["Es la regla de paralelo.", "Correcta: $1/(1/2 + 1/3) = 1{,}2$ μF.", "Multiplica las capacitancias.", "Es $1/C$, olvida invertir."]},
        {"q": "Una ampolleta de 60 W/120 V y otra de 100 W/120 V se conectan en serie a 120 V. ¿Cuál disipa más potencia?",
         "opts": ["La de 100 W", "La de 60 W", "Las dos igual", "Ninguna enciende"], "ans": "b",
         "fb": ["Eso pasa en paralelo.", "Correcta: en serie la corriente es la misma y la de 60 W tiene mayor resistencia (240 Ω contra 144 Ω), así que $I^2R$ es mayor.", "Tienen resistencias distintas.", "Encienden, aunque con menos de su potencia nominal."]},
        {"q": "Una batería de fem 9,0 V y resistencia interna 1,0 Ω alimenta una resistencia de 2,0 Ω. ¿Cuál es el voltaje entre los bornes de la batería?",
         "opts": ["9,0 V", "6,0 V", "3,0 V", "4,5 V"], "ans": "b",
         "fb": ["Sería sin resistencia interna.", "Correcta: I = 9/3 = 3 A y $V = 9 - 3(1) = 6$ V.", "Es la caída en la resistencia interna, no el voltaje en bornes.", "Divide la fem en partes iguales."]},
        {"q": "Una batería de 12 V se conecta en serie con una resistencia de 4 Ω y un inductor ideal. Después de mucho tiempo, ¿qué corriente circula?",
         "opts": ["0", "3 A", "Oscila sin detenerse", "Crece sin límite"], "ans": "b",
         "fb": ["Eso pasaría con un capacitor en serie.", "Correcta: en estado estacionario el inductor se comporta como un cable, I = 12/4 = 3 A.", "Sin capacitor no hay oscilación.", "La resistencia limita la corriente."]},
        {"q": "Una barra conductora de 0,50 m se mueve a 4,0 m/s perpendicular a un campo magnético de 0,20 T, sobre rieles que cierran un circuito. ¿Qué fem se induce?",
         "opts": ["0,40 V", "0,10 V", "1,6 V", "10 V"], "ans": "a",
         "fb": ["Correcta: $\\varepsilon = B\\ell v = 0{,}20 \\times 0{,}50 \\times 4{,}0 = 0{,}40$ V.", "Divide en vez de multiplicar la velocidad.", "Olvida el largo.", "Invierte B."]},
    ],
    "formulas": [
        ("Electrostática", [
            ("$F = kq_1q_2/r^2$", "Coulomb", "cargas puntuales"),
            ("$\\Phi_E = Q_{enc}/\\varepsilon_0$", "Gauss", "superficie cerrada"),
            ("$E = \\sigma/\\varepsilon_0$", "entre placas ±σ o junto a un conductor", "placas grandes"),
            ("$V = kq/r$", "potencial", "carga puntual, V(∞) = 0"),
            ("$W = q\\Delta V$", "trabajo del agente externo", "velocidad constante"),
        ]),
        ("Capacitores", [
            ("$C = \\kappa\\varepsilon_0A/d$", "placas paralelas", "d pequeña frente al tamaño"),
            ("$U = \\tfrac12CV^2 = Q^2/2C$", "energía almacenada", "siempre"),
            ("$C_p = \\sum C_i$, $1/C_s = \\sum 1/C_i$", "combinaciones", "siempre"),
        ]),
        ("Circuitos", [
            ("$R = \\rho L/A = L/(\\sigma A)$", "resistencia de un alambre", "sección uniforme"),
            ("$P = VI = I^2R = V^2/R$", "potencia", "elemento resistivo"),
            ("$V = \\varepsilon - Ir$", "batería real", "r interna"),
            ("$v_C = V_0(1 - e^{-t/RC})$", "carga RC", "C inicialmente descargado"),
            ("$\\tau = L/R$, $v_L = L\\,di/dt$", "circuito RL", "L constante"),
        ]),
        ("Magnetismo", [
            ("$\\vec F = q\\vec v\\times\\vec B$", "fuerza de Lorentz", "carga en movimiento"),
            ("$B = \\mu_0I/(2\\pi r)$", "hilo recto", "hilo largo"),
            ("$\\varepsilon = -d\\Phi_B/dt$", "Faraday y Lenz", "siempre"),
            ("$\\varepsilon = B\\ell v$", "fem de movimiento", "barra perpendicular a B y v"),
        ]),
    ],
}
