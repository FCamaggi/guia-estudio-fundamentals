"""Unidad U5 · Química (M2). Fuente del fragmento unidades/u05-quimica.html."""
from gen_unit import eq

UNIT = {
    "id": "u05",
    "num": "QUI",
    "title": "Química",
    "file": "u05-quimica.html",
    "weight": "12 preguntas de 48 en el módulo 2 · unos 52 minutos",
    "registro_ej": ["Guía 1'2027 P32", "Ácidos, bases y pH", "Cálculo: usé la concentración inicial como pH", "Diluir 10 veces sube el pH en 1 si el ácido es fuerte"],
    "mapa": {
        "key": "Química en el Fundamentals son preguntas cortas: una conversión, leer un diagrama, decidir hacia dónde va un equilibrio, sacar un pH o un potencial. Casi nunca hay más de dos pasos de cálculo, así que lo que más puntos da es tener claras las definiciones y no caer en las alternativas trampa.",
        "goals": [
            "Convertir unidades de masa, volumen, presión y concentración sin perder potencias de 10.",
            "Leer un diagrama de fases o una curva de presión de vapor y decir en qué estado está una sustancia.",
            "Escribir Kc o Qc, compararlos y predecir hacia dónde se desplaza un equilibrio.",
            "Calcular el pH de un ácido o base fuerte, de un ácido débil y de un buffer.",
            "Identificar oxidación y reducción, balancear una semirreacción en medio ácido y calcular E°, ΔG° y K de una celda.",
        ],
        "exam": [
            "Conversión de unidades (indicador 1.2): densidad por volumen, atm a mmHg, mL a L. Una pregunta casi segura y de 1 minuto.",
            "Estados de la materia (3.2) y enlaces (3.3): diagrama de fases, presión de vapor contra temperatura, punto de ebullición en altura, tipos de sólido.",
            "Equilibrio (6.1 a 6.3): expresión de Kc, qué cambia K, comparar Qc con Kc.",
            "Ácidos y bases (7.1, 7.3, 7.4): electrolito fuerte o débil, qué sustancia sube o baja el pH, pH de ácido débil, dilución.",
            "Redox y celdas (9.1 a 9.4): balancear en medio ácido, ánodo y cátodo, potencial de celda, electrodo estándar de hidrógeno.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P28 a P33, Guía 2'2026 P28 a P33 y Guía 2'2025 P28 a P33 (en tu repo privado).",
        ],
        "extra": '<details class="prereq"><summary>Constantes que conviene saber de memoria</summary><p>$R = 0{,}08206$ L·atm/(mol·K) $= 8{,}314$ J/(mol·K), $F = 96\\,485$ C/mol, 1 atm $= 760$ mmHg $= 101{,}325$ kPa, $K_w = 1{,}0\\times10^{-14}$ a 25 °C, $T[\\mathrm{K}] = T[°\\mathrm{C}] + 273{,}15$. Están en el Handbook (Units and Conversion Factors, p. 1 a 3, y Chemistry, p. 85), pero buscarlas cuesta tiempo.</p></details>',
    },
    "teoria": [
        {
            "title": "Conversión de unidades",
            "body": """<p>La pregunta típica entrega un dato en una unidad y pide otra. El método que no falla es multiplicar por factores que valen 1, escribiendo las unidades para que se cancelen.</p>"""
            + eq("Densidad, moles y molaridad", r"\rho = \frac{m}{V},\qquad n = \frac{m}{M},\qquad C = \frac{n}{V_{\text{disolución}}\,[\mathrm{L}]}",
                 "$\\rho$ en g/mL o g/L (1 g/mL = 1000 g/L), $M$ masa molar en g/mol, $C$ en mol/L.")
            + eq("Dilución", r"C_1 V_1 = C_2 V_2", "Los moles de soluto no cambian al agregar solvente. Diluir 10 veces divide la concentración por 10.")
            + """<div class="why"><b>Atajo:</b> antes de calcular, decide si el resultado debe ser mayor o menor que el dato. 0,892 atm en mmHg tiene que ser un número cercano a 700, no a 1. Eso descarta dos alternativas sin calcular.</div>""",
            "hb": "Units and Conversion Factors (p. 1 a 3) para prefijos y equivalencias de presión.",
        },
        {
            "title": "Estados de la materia y enlaces",
            "body": """<p><b>Presión de vapor.</b> Un líquido hierve cuando su presión de vapor iguala a la presión externa. Por eso en altura (menor presión) el agua hierve bajo 100 °C y en una olla a presión hierve sobre 100 °C. El punto de ebullición <i>normal</i> es el de 1 atm.</p>
<p>Una sustancia con mayor presión de vapor a la misma temperatura es más volátil: tiene fuerzas intermoleculares más débiles y menor punto de ebullición normal.</p>
<p><b>Diagrama de fases.</b> Ejes presión contra temperatura. Las curvas separan sólido, líquido y gas; sobre una curva coexisten dos fases. El punto triple es donde coexisten tres fases (una sustancia puede tener más de uno si tiene varias fases sólidas, como el carbono con grafito y diamante). Sobre el punto crítico no se distingue líquido de gas. Para leerlo: ubica el punto (T, P) y mira en qué región cae; moverse horizontalmente es cambiar la temperatura a presión constante.</p>
<p><b>Tipos de sólido.</b></p>
<ul><li><b>Iónico</b> (NaCl): alto punto de fusión, no conduce sólido, sí fundido o disuelto.</li>
<li><b>Covalente reticular</b> (diamante, SiO₂): muy duro, punto de fusión muy alto, no conduce (el grafito es la excepción).</li>
<li><b>Metálico</b>: conduce en estado sólido, maleable.</li>
<li><b>Molecular</b> (hielo, CO₂ sólido): punto de fusión bajo, unido por fuerzas intermoleculares (dispersión, dipolo, puente de hidrógeno).</li></ul>
<p><b>Celdas cúbicas.</b> Átomos por celda y número de coordinación: cúbica simple 1 y 6, centrada en el cuerpo 2 y 8, centrada en las caras 4 y 12. Cada vértice aporta 1/8, cada cara 1/2 y el centro 1.</p>""",
            "hb": "Materials Science/Structure of Matter (p. 94 en adelante) tiene celdas cristalinas; los diagramas de fase de cada pregunta vienen en el enunciado.",
        },
        {
            "title": "Equilibrio químico: K y Q",
            "body": """<p>Para $aA + bB \\rightleftharpoons cC + dD$:</p>"""
            + eq("Constante de equilibrio y cociente de reacción", r"K_c = \frac{[C]^c[D]^d}{[A]^a[B]^b}\ \text{(en equilibrio)},\qquad Q_c = \text{la misma expresión con las concentraciones del instante}",
                 "Sólidos y líquidos puros no aparecen. Para gases, $K_p = K_c (RT)^{\\Delta n}$ con $\\Delta n$ = moles de gas de productos menos reactivos.")
            + """<ul><li>$Q_c &lt; K_c$: faltan productos, la reacción avanza hacia los productos.</li>
<li>$Q_c &gt; K_c$: sobran productos, avanza hacia los reactivos.</li>
<li>$Q_c = K_c$: está en equilibrio.</li></ul>
<p><b>Qué cambia K:</b> solo la temperatura. Cambiar concentraciones, presión o agregar catalizador desplaza el equilibrio (cambia Q) pero no el valor de K. Si la reacción es exotérmica, subir T baja K; si es endotérmica, subir T sube K.</p>
<p><b>Le Chatelier:</b> el sistema responde contra la perturbación. Agregar reactivo lo empuja hacia productos; aumentar la presión (reducir volumen) lo empuja hacia el lado con menos moles de gas.</p>""",
            "hb": "Chemistry and Biology, Equilibrium Constant of a Chemical Reaction (p. 85).",
        },
        {
            "title": "Ácidos, bases y pH",
            "body": """<p><b>Electrolitos.</b> Fuerte: se disocia completamente (HCl, HNO₃, H₂SO₄, NaOH, KOH, sales solubles como NaCl). Débil: se disocia parcialmente y queda en equilibrio (ácido acético, HCN, NH₃). No electrolito: no forma iones (azúcar, CH₄, etanol).</p>"""
            + eq("pH y agua", r"\mathrm{pH} = -\log[\mathrm{H^+}],\qquad \mathrm{pOH} = -\log[\mathrm{OH^-}],\qquad \mathrm{pH} + \mathrm{pOH} = 14 \ (25\ °\mathrm{C})")
            + """<ul><li><b>Ácido fuerte</b> $C$: $[\\mathrm{H^+}] = C$. Base fuerte: $[\\mathrm{OH^-}] = C$.</li>
<li><b>Ácido débil</b> $C$ con $K_a$: $[\\mathrm{H^+}] \\approx \\sqrt{K_a C}$, válido si $K_a$ es mucho menor que $C$ (el porcentaje disociado queda bajo 5 %).</li>
<li>A igual concentración, el ácido con <b>menor pH tiene mayor $K_a$</b> (es más fuerte).</li></ul>"""
            + eq("Buffer (Henderson-Hasselbalch)", r"\mathrm{pH} = \mathrm{p}K_a + \log\frac{[\text{base conjugada}]}{[\text{ácido}]}",
                 "Mezcla de un ácido débil con su sal (o base débil con su sal). Si las dos concentraciones son iguales, pH = pKa.")
            + """<p><b>Sales:</b> la sal de ácido fuerte y base fuerte es neutra (NaCl, KCl). La de base débil y ácido fuerte es ácida (NH₄Cl). La de ácido débil y base fuerte es básica (NaCN, CH₃COONa).</p>
<div class="why"><b>Atajo para "qué sube el pH":</b> sube el pH lo que es base o forma OH⁻ (NH₃, NaOH, sales de ácido débil). Lo baja lo que es ácido (HCl, CO₂). No lo cambian las sales neutras ni lo que no se ioniza.</div>""",
            "hb": "Chemistry and Biology, Acids, Bases, and pH (p. 86).",
        },
        {
            "title": "Redox y celdas electroquímicas",
            "body": """<p><b>Oxidación</b> es perder electrones (el número de oxidación sube); <b>reducción</b> es ganarlos (baja). La especie que se oxida es el agente reductor y la que se reduce es el agente oxidante.</p>
<p><b>Balancear en medio ácido</b>, para cada semirreacción: (1) balancea el átomo central, (2) balancea O con H₂O, (3) balancea H con H⁺, (4) balancea carga con e⁻. Ejemplo: $\\mathrm{NO_3^-} \\to \\mathrm{NO}$ necesita 2 H₂O a la derecha, 4 H⁺ a la izquierda y 3 e⁻ a la izquierda.</p>
<p><b>Celda galvánica.</b> En el ánodo ocurre la oxidación y en el cátodo la reducción. Los electrones van del ánodo al cátodo por el circuito externo. En la notación $\\mathrm{Zn|Zn^{2+}||Cu^{2+}|Cu}$ el ánodo va a la izquierda.</p>"""
            + eq("Potencial, energía libre y K", r"E^\circ_{\text{celda}} = E^\circ_{\text{cátodo}} - E^\circ_{\text{ánodo}},\qquad \Delta G^\circ = -nFE^\circ = -RT\ln K",
                 "Los $E^\\circ$ son potenciales de reducción tabulados. Una celda espontánea tiene $E^\\circ &gt; 0$, $\\Delta G^\\circ &lt; 0$ y $K &gt; 1$. $n$ son los electrones transferidos en la reacción balanceada.")
            + eq("Ecuación de Nernst", r"E = E^\circ - \frac{RT}{nF}\ln Q = E^\circ - \frac{0{,}0592}{n}\log Q \ (25\ °\mathrm{C})")
            + """<p><b>Electrodo estándar de hidrógeno (EEH):</b> platino sumergido en H⁺ 1 mol/L con H₂ burbujeando a 1 atm. Por definición su potencial es 0,00 V y es la referencia para todos los potenciales estándar.</p>
<div class="why"><b>Cuidado:</b> multiplicar una semirreacción por 2 para igualar electrones <b>no</b> multiplica su E°. El potencial no depende de la cantidad.</div>""",
            "hb": "Chemistry and Biology, Nernst Equation (p. 86) y tabla de potenciales estándar en Electrochemistry (p. 92).",
        },
    ],
    "ejemplos": [
        {
            "title": "Presión en kPa a mmHg", "diff": 1,
            "stmt": "Un manómetro marca una presión absoluta de 98,0 kPa. ¿Cuál es esa presión en mmHg?",
            "opts": ["735 mmHg", "98,0 mmHg", "7,35·10⁴ mmHg", "0,967 mmHg"],
            "predict": "98 kPa es un poco menos que 1 atm (101,3 kPa), así que el resultado debe ser algo menos que 760 mmHg.",
            "hint": "Pasa primero a atm y después a mmHg.",
            "steps": [("Paso 1 · A atm", "$98{,}0 / 101{,}325 = 0{,}967$ atm.", "1 atm = 101,325 kPa."),
                      ("Paso 2 · A mmHg", "$0{,}967 \\times 760 = 735$ mmHg.", "1 atm = 760 mmHg.")],
            "ans": "a", "final": "735 mmHg.",
            "wrong": "b) deja el número sin convertir. d) es el valor en atm con la unidad equivocada. c) multiplica por 760 sin dividir por 101,3.",
        },
        {
            "title": "Volatilidad y punto de ebullición", "diff": 1,
            "stmt": "A 25 °C el líquido X tiene una presión de vapor de 300 mmHg y el líquido Y de 50 mmHg. ¿Cuál afirmación es CORRECTA?",
            "opts": ["Y tiene menor punto de ebullición normal que X.", "X tiene fuerzas intermoleculares más débiles que Y.", "A 1 atm y 25 °C, X está en fase gaseosa.", "Ambos hierven a la misma temperatura porque están a la misma presión externa."],
            "predict": "Más presión de vapor significa que las moléculas escapan con más facilidad.",
            "hint": "Relaciona presión de vapor con fuerzas intermoleculares y con el punto de ebullición.",
            "steps": [("Paso 1 · Interpretar", "X es más volátil que Y.", "A la misma temperatura, X genera más vapor: sus moléculas se atraen menos."),
                      ("Paso 2 · Revisar cada alternativa", "X necesita menos calentamiento para llegar a 760 mmHg, así que hierve antes que Y.", "Un líquido hierve cuando su presión de vapor iguala la externa.")],
            "ans": "b", "final": "X tiene fuerzas intermoleculares más débiles.",
            "wrong": "a) es al revés: X hierve a menor temperatura. c) 300 mmHg es menor que 760 mmHg, así que X sigue líquido. d) cada líquido llega a 760 mmHg a una temperatura distinta.",
        },
        {
            "title": "Celda cúbica centrada en el cuerpo", "diff": 1,
            "stmt": "Un metal cristaliza en una red cúbica centrada en el cuerpo. ¿Cuántos átomos hay por celda unitaria y cuál es el número de coordinación?",
            "opts": ["1 átomo y coordinación 6", "2 átomos y coordinación 8", "4 átomos y coordinación 12", "9 átomos y coordinación 8"],
            "predict": "Los átomos de los vértices se comparten entre 8 celdas.",
            "hint": "Cuenta cuánto aporta cada posición a la celda.",
            "steps": [("Paso 1 · Contar", "8 vértices × 1/8 + 1 centro × 1 = 2 átomos.", "Cada vértice pertenece a 8 celdas vecinas."),
                      ("Paso 2 · Coordinación", "El átomo central toca a los 8 de los vértices.", "Número de coordinación = vecinos más cercanos.")],
            "ans": "b", "final": "2 átomos por celda, coordinación 8.",
            "wrong": "a) es la cúbica simple. c) es la centrada en las caras. d) cuenta los vértices como enteros.",
        },
        {
            "title": "Qc contra Kc", "diff": 2,
            "stmt": "Para $2\\mathrm{SO_2(g)} + \\mathrm{O_2(g)} \\rightleftharpoons 2\\mathrm{SO_3(g)}$, $K_c = 280$ a cierta temperatura. En un instante $[\\mathrm{SO_2}] = 0{,}10$ M, $[\\mathrm{O_2}] = 0{,}050$ M y $[\\mathrm{SO_3}] = 0{,}20$ M. ¿Cuál afirmación es CORRECTA?",
            "opts": ["$Q_c = 40$ y la reacción avanza hacia los reactivos.", "$Q_c = 80$ y la reacción avanza hacia los productos.", "$Q_c = 80$ y la reacción avanza hacia los reactivos.", "El sistema está en equilibrio."],
            "predict": "Los coeficientes estequiométricos son exponentes.",
            "hint": "Escribe Qc con los exponentes y compara con 280.",
            "steps": [("Paso 1 · Expresión", "$Q_c = \\dfrac{[\\mathrm{SO_3}]^2}{[\\mathrm{SO_2}]^2[\\mathrm{O_2}]}$.", "Productos sobre reactivos, cada uno elevado a su coeficiente."),
                      ("Paso 2 · Valor", "$Q_c = \\dfrac{0{,}04}{0{,}01 \\times 0{,}05} = 80$.", "Reemplazo directo."),
                      ("Paso 3 · Comparar", "$80 &lt; 280$: faltan productos.", "Si Q es menor que K, la reacción avanza hacia los productos.")],
            "ans": "b", "final": "Qc = 80 y avanza hacia los productos.",
            "wrong": "a) olvida los exponentes (0,20/(0,10·0,05) = 40) y además invierte el sentido. c) calcula bien Q pero invierte la regla. d) Q es distinto de K.",
        },
        {
            "title": "Qué cambia el valor de K", "diff": 1,
            "stmt": "La reacción $\\mathrm{N_2(g)} + 3\\mathrm{H_2(g)} \\rightleftharpoons 2\\mathrm{NH_3(g)}$ es exotérmica. ¿Cuál de estos cambios modifica el valor de $K_c$?",
            "opts": ["Agregar más N₂.", "Reducir el volumen del recipiente a la mitad.", "Agregar un catalizador.", "Aumentar la temperatura."],
            "predict": "Solo una variable aparece en la dependencia de K.",
            "hint": "K es una constante a temperatura fija.",
            "steps": [("Paso 1 · Regla", "Solo la temperatura cambia K.", "Concentraciones y presión cambian Q, no K; el catalizador solo acelera."),
                      ("Paso 2 · Sentido", "Como es exotérmica, al subir T el valor de K disminuye.", "El calor actúa como un producto: calentar empuja hacia los reactivos.")],
            "ans": "d", "final": "Aumentar la temperatura (K disminuye).",
            "wrong": "a) y b) desplazan el equilibrio hacia NH₃, pero K queda igual. c) el catalizador acelera la llegada al equilibrio sin cambiarlo.",
        },
        {
            "title": "pH de un ácido débil", "diff": 2,
            "stmt": "Calcule el pH de una disolución de ácido acético 0,10 mol/L. $K_a = 1{,}8\\cdot10^{-5}$.",
            "opts": ["1,00", "2,87", "4,74", "5,74"],
            "predict": "Es un ácido débil: el pH tiene que ser mayor que el de un ácido fuerte de la misma concentración (pH 1).",
            "hint": "Usa $[\\mathrm{H^+}] \\approx \\sqrt{K_a C}$ y verifica la aproximación.",
            "steps": [("Paso 1 · H⁺", "$[\\mathrm{H^+}] = \\sqrt{1{,}8\\cdot10^{-5} \\times 0{,}10} = 1{,}34\\cdot10^{-3}$ M.", "Del equilibrio $K_a = x^2/(C-x)$ con $x$ pequeño frente a $C$."),
                      ("Paso 2 · Verificar", "$1{,}34\\cdot10^{-3}/0{,}10 = 1{,}3\\,\\%$, menor que 5 %.", "La aproximación vale."),
                      ("Paso 3 · pH", "$-\\log(1{,}34\\cdot10^{-3}) = 2{,}87$.", "Definición de pH.")],
            "ans": "b", "final": "pH = 2,87.",
            "wrong": "a) trata el ácido como fuerte. c) es el pKa, que es el pH de un buffer con partes iguales. d) usa $\\sqrt{K_a}$ sin la concentración (o se equivoca de potencia).",
        },
        {
            "title": "pH de un buffer", "diff": 2,
            "stmt": "Un buffer contiene ácido acético 0,20 M y acetato de sodio 0,10 M. Si el pKa del ácido acético es 4,74, ¿cuál es el pH?",
            "opts": ["4,44", "4,74", "5,04", "2,72"],
            "predict": "Hay más ácido que base, así que el pH queda bajo el pKa.",
            "hint": "Henderson-Hasselbalch con base sobre ácido.",
            "steps": [("Paso 1 · Razón", "$[\\text{base}]/[\\text{ácido}] = 0{,}10/0{,}20 = 0{,}5$.", "El acetato es la base conjugada."),
                      ("Paso 2 · pH", "$4{,}74 + \\log 0{,}5 = 4{,}74 - 0{,}30 = 4{,}44$.", "$\\log 0{,}5 = -0{,}30$.")],
            "ans": "a", "final": "pH = 4,44.",
            "wrong": "c) invierte la razón (ácido sobre base). b) supone concentraciones iguales. d) ignora la sal y calcula el pH del ácido solo.",
        },
        {
            "title": "Energía libre de una celda", "diff": 3,
            "stmt": "Una celda galvánica usa las semirreacciones $\\mathrm{Ag^+ + e^- \\to Ag}$, $E^\\circ = 0{,}80$ V, y $\\mathrm{Cu^{2+} + 2e^- \\to Cu}$, $E^\\circ = 0{,}34$ V. ¿Cuál es el $\\Delta G^\\circ$ de la reacción espontánea, con F = 96 485 C/mol?",
            "opts": ["−88,8 kJ", "−44,4 kJ", "+88,8 kJ", "−220 kJ"],
            "predict": "Una reacción espontánea tiene ΔG° negativo: descarta la alternativa positiva.",
            "hint": "El cátodo es el de mayor E° de reducción. Iguala electrones para saber n.",
            "steps": [("Paso 1 · Cátodo y ánodo", "Se reduce Ag⁺ (0,80 V) y se oxida Cu (0,34 V).", "El mayor potencial de reducción gana."),
                      ("Paso 2 · E° y n", "$E^\\circ = 0{,}80 - 0{,}34 = 0{,}46$ V. Reacción: $\\mathrm{Cu + 2Ag^+ \\to Cu^{2+} + 2Ag}$, $n = 2$.", "Hay que multiplicar la de plata por 2, pero su E° no cambia."),
                      ("Paso 3 · ΔG°", "$\\Delta G^\\circ = -2 \\times 96\\,485 \\times 0{,}46 = -88\\,800$ J.", "$\\Delta G^\\circ = -nFE^\\circ$.")],
            "ans": "a", "final": "ΔG° ≈ −88,8 kJ.",
            "wrong": "b) usa n = 1. c) cambia el signo. d) suma los potenciales (0,80 + 0,34 = 1,14 V) en vez de restarlos.",
        },
    ],
    "trampas": [
        ("Olvidar los exponentes en Qc o Kc", "El coeficiente estequiométrico es exponente. En las alternativas casi siempre aparece el valor calculado sin exponentes. Escribe la expresión completa antes de reemplazar."),
        ("Incluir sólidos o líquidos puros en K", "Su concentración no cambia y no entra en la expresión. Para $\\mathrm{CaCO_3(s) \\rightleftharpoons CaO(s) + CO_2(g)}$, $K_c = [\\mathrm{CO_2}]$. Las alternativas trampa ponen el sólido en el denominador."),
        ("Creer que K cambia con la concentración", "K solo depende de la temperatura. Si una alternativa dice que K cambia al agregar reactivo o al comprimir, es falsa. Q sí cambia."),
        ("Tratar un ácido débil como fuerte", "Si te dan Ka, el ácido es débil y $[\\mathrm{H^+}] \\neq C$. El pH 'redondo' (por ejemplo 1,7 para 0,02 M) suele ser la alternativa trampa."),
        ("Multiplicar E° al igualar electrones", "Al multiplicar una semirreacción por 2, el potencial no se multiplica. Sí cambia n, que entra en ΔG° y en Nernst."),
        ("Confundir signo de E°celda", "E°celda = E°cátodo − E°ánodo, ambos como potenciales de reducción. Si una alternativa da un E° negativo para la pila que funciona, está invertida."),
    ],
    "practica": [
        {"q": "Un gas tiene una densidad de 1,25 g/L. ¿Qué masa hay en 2,50 L?",
         "opts": ["3,13 g", "2,00 g", "0,500 g", "3125 g"], "ans": "a",
         "fb": ["Correcta: m = ρV = 1,25 × 2,50 = 3,13 g.", "Divide V por ρ en vez de multiplicar.", "Divide ρ por V.", "Convierte L a mL sin cambiar la densidad a g/mL."]},
        {"q": "Se diluyen 50 mL de HNO₃ 2,0 mol/L hasta un volumen final de 400 mL. ¿Cuál es la concentración final?",
         "opts": ["16 mol/L", "0,25 mol/L", "0,50 mol/L", "1,0 mol/L"], "ans": "b",
         "fb": ["Al diluir la concentración baja, no sube.", "Correcta: C₂ = 2,0 × 50/400 = 0,25 mol/L.", "Usa 200 mL en vez de 400 mL.", "Divide por 2 sin usar los volúmenes."]},
        {"q": "¿Cuántos moles hay en 9,0 g de agua (M = 18 g/mol)?",
         "opts": ["162 mol", "2,0 mol", "0,50 mol", "0,050 mol"], "ans": "c",
         "fb": ["Multiplica masa por masa molar.", "Divide M por m.", "Correcta: n = 9,0/18 = 0,50 mol.", "Error de potencia de 10."]},
        {"q": "En una olla a presión, la presión sobre el agua llega a unas 2 atm. ¿Qué pasa con su temperatura de ebullición?",
         "opts": ["Es mayor que 100 °C.", "Es menor que 100 °C.", "Sigue siendo 100 °C.", "El agua ya no puede hervir."], "ans": "a",
         "fb": ["Correcta: el agua hierve cuando su presión de vapor iguala la externa; con 2 atm externas necesita más temperatura.", "Eso pasa en altura, con menor presión.", "100 °C es el punto de ebullición a 1 atm.", "Hierve, pero a mayor temperatura."]},
        {"q": "Un sólido no conduce la electricidad, pero fundido o disuelto en agua sí conduce, y tiene un punto de fusión alto. ¿Qué tipo de sólido es?",
         "opts": ["Metálico", "Molecular", "Iónico", "Covalente reticular"], "ans": "c",
         "fb": ["Un metal conduce también en estado sólido.", "Un sólido molecular tiene punto de fusión bajo y no forma iones.", "Correcta: los iones quedan fijos en el sólido y se mueven al fundir o disolver.", "No conduce ni sólido ni fundido (salvo el grafito)."]},
        {"q": "¿Cuál es la expresión de $K_c$ para $\\mathrm{CaCO_3(s) \\rightleftharpoons CaO(s) + CO_2(g)}$?",
         "opts": ["$K_c = [\\mathrm{CaO}][\\mathrm{CO_2}]/[\\mathrm{CaCO_3}]$", "$K_c = [\\mathrm{CO_2}]$", "$K_c = 1/[\\mathrm{CO_2}]$", "$K_c = [\\mathrm{CaO}]/[\\mathrm{CaCO_3}]$"], "ans": "b",
         "fb": ["Incluye los sólidos, que no entran en K.", "Correcta: solo el gas aparece en la expresión.", "Es la expresión de la reacción inversa.", "Deja solo los sólidos, justo lo contrario."]},
        {"q": "Para una reacción $K_c = 0{,}50$ y en un instante $Q_c = 2{,}0$. ¿Qué ocurre?",
         "opts": ["Está en equilibrio.", "Avanza hacia los productos.", "Avanza hacia los reactivos.", "K aumenta hasta 2,0."], "ans": "c",
         "fb": ["Q es distinto de K.", "Eso ocurre si Q es menor que K.", "Correcta: Q mayor que K significa exceso de productos, así que se consumen.", "K no cambia a temperatura constante."]},
        {"q": "¿Cuál es el pH de una disolución de NaOH 0,010 mol/L a 25 °C?",
         "opts": ["2,0", "10,0", "12,0", "14,0"], "ans": "c",
         "fb": ["Es el pOH, no el pH.", "Error de potencia: pOH no es 4.", "Correcta: pOH = 2, pH = 14 − 2 = 12.", "Sería con [OH⁻] = 1 M."]},
        {"q": "Se disuelve cloruro de amonio, NH₄Cl, en agua pura. ¿Cómo queda la disolución?",
         "opts": ["Ácida", "Neutra", "Básica", "No se puede saber sin Ka"], "ans": "a",
         "fb": ["Correcta: NH₄⁺ es el ácido conjugado de una base débil (NH₃) y cede H⁺ al agua.", "Sería neutra si viniera de ácido fuerte y base fuerte, como NaCl.", "Básicas son las sales de ácido débil y base fuerte, como NaCN.", "El carácter ácido se deduce del origen de la sal; Ka solo hace falta para el valor exacto."]},
        {"q": "¿Cuál es la semirreacción balanceada de la reducción de $\\mathrm{MnO_4^-}$ a $\\mathrm{Mn^{2+}}$ en medio ácido?",
         "opts": ["$\\mathrm{MnO_4^- + 8H^+ + 5e^- \\to Mn^{2+} + 4H_2O}$", "$\\mathrm{MnO_4^- + 4H^+ + 3e^- \\to Mn^{2+} + 2H_2O}$", "$\\mathrm{MnO_4^- + 8H^+ + 3e^- \\to Mn^{2+} + 4H_2O}$", "$\\mathrm{MnO_4^- + 8H^+ \\to Mn^{2+} + 4H_2O + 5e^-}$"], "ans": "a",
         "fb": ["Correcta: 4 O piden 4 H₂O, esos 8 H piden 8 H⁺, y la carga (+7 a la izquierda, +2 a la derecha) se iguala con 5 e⁻.", "No balancea los oxígenos.", "La carga no queda igual: +5 contra +2.", "Los electrones van a la izquierda en una reducción."]},
    ],
    "formulas": [
        ("Unidades y concentración", [
            ("$\\rho = m/V$", "densidad, g/mL o g/L", "siempre"),
            ("$n = m/M$", "moles; M en g/mol", "siempre"),
            ("$C = n/V$", "molaridad, mol/L de disolución", "V en litros"),
            ("$C_1V_1 = C_2V_2$", "dilución", "sin reacción química"),
            ("$PV = nRT$", "gas ideal, R = 0,08206 L·atm/(mol·K)", "T en kelvin"),
        ]),
        ("Equilibrio", [
            ("$K_c = \\prod[\\text{prod}]^{\\nu} / \\prod[\\text{reac}]^{\\nu}$", "constante de equilibrio", "sin sólidos ni líquidos puros"),
            ("$Q_c$ vs $K_c$", "Q menor que K: hacia productos; Q mayor: hacia reactivos", "misma temperatura"),
            ("$K_p = K_c(RT)^{\\Delta n}$", "Δn = moles gas productos − reactivos", "gases ideales"),
        ]),
        ("Ácidos y bases", [
            ("$\\mathrm{pH} = -\\log[\\mathrm{H^+}]$", "acidez", "disolución acuosa"),
            ("$\\mathrm{pH + pOH} = 14$", "producto iónico del agua", "25 °C"),
            ("$[\\mathrm{H^+}] \\approx \\sqrt{K_aC}$", "ácido débil", "disociación menor que 5 %"),
            ("$\\mathrm{pH = p}K_a + \\log([\\mathrm{A^-}]/[\\mathrm{HA}])$", "buffer", "ácido débil y su sal"),
        ]),
        ("Electroquímica", [
            ("$E^\\circ = E^\\circ_{cát} - E^\\circ_{án}$", "potencial de celda", "potenciales de reducción"),
            ("$\\Delta G^\\circ = -nFE^\\circ$", "energía libre, F = 96 485 C/mol", "n electrones de la reacción"),
            ("$\\Delta G^\\circ = -RT\\ln K$", "relación con K", "T en kelvin"),
            ("$E = E^\\circ - (0{,}0592/n)\\log Q$", "Nernst", "25 °C"),
        ]),
    ],
}
