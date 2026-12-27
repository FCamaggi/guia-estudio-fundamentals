"""Unidad U7 · Termodinámica (M2). Fuente del fragmento unidades/u07-termodinamica.html."""
from gen_unit import eq

UNIT = {
    "id": "u07",
    "num": "TER",
    "title": "Termodinámica",
    "file": "u07-termodinamica.html",
    "weight": "12 preguntas de 48 en el módulo 2 · unos 52 minutos",
    "registro_ej": ["Guía 2'2026 P38", "Máquinas térmicas y Carnot", "Cálculo: usé grados Celsius en la eficiencia de Carnot", "En Carnot y en entropía, siempre kelvin"],
    "mapa": {
        "key": "Termodinámica en el Fundamentals es más conceptual que numérica: escalas de temperatura, qué se conserva en cada proceso de un gas ideal, el signo del cambio de entropía y la eficiencia de Carnot. Los cálculos son de una línea si usas kelvin y la tabla de vapor del Handbook.",
        "goals": [
            "Convertir y comparar temperaturas entre °C, K, °F y °R.",
            "Resolver mezclas con calor sensible y latente, y decidir si todo el hielo se funde.",
            "Aplicar la primera ley a procesos isocóricos, isobáricos, isotérmicos y adiabáticos de un gas ideal.",
            "Calcular cambios de entropía de reservorios, cambios de fase y del universo, y decir si un proceso es posible.",
            "Calcular eficiencias y coeficientes de desempeño de Carnot y compararlos con máquinas reales.",
            "Determinar el estado del agua (líquido comprimido, mezcla, vapor saturado o sobrecalentado) con la tabla de vapor.",
        ],
        "exam": [
            "Temperatura (indicador 1): comparar cuerpos en escalas distintas o pasar el cero absoluto a otra escala. Pregunta casi segura.",
            "Calorimetría: temperatura final de una mezcla o cuánto hielo se funde.",
            "Primera ley con gas ideal (indicador 4): qué pasa con U o h en un proceso isotérmico, trabajo en procesos simples.",
            "Entropía (indicador 5): afirmaciones verdaderas o falsas, entropía del universo en un proceso irreversible, cambio de fase.",
            "Ciclos (indicador 6): eficiencia máxima de Carnot entre dos temperaturas, comparar con una máquina real, qué proceso da la máxima eficiencia en turbinas y compresores.",
            "Propiedades del agua (indicador 7): estado de una corriente dados T y P, T y v, o T y s, usando las tablas de vapor.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P34 a P39, Guía 2'2026 P34 a P39 y Guía 2'2025 P34 a P39.",
        ],
        "extra": '<details class="prereq"><summary>Datos del agua que conviene saber</summary><p>$c_{\\text{agua}} = 1$ cal/(g·°C) $= 4{,}18$ kJ/(kg·K), $L_{\\text{fusión}} = 80$ cal/g $= 334$ kJ/kg, $L_{\\text{vaporización}} \\approx 2257$ kJ/kg a 100 °C, 1 cal = 4,184 J. A 1 atm el agua satura a 100 °C; a 50 °C la presión de saturación es unos 12,3 kPa y a 200 °C unos 1,55 MPa (tabla de vapor del Handbook, p. 157).</p></details>',
    },
    "teoria": [
        {
            "title": "Temperatura y escalas",
            "body": eq("Conversiones", r"T[\mathrm{K}] = T[°\mathrm{C}] + 273{,}15,\qquad T[°\mathrm{F}] = 1{,}8\,T[°\mathrm{C}] + 32,\qquad T[°\mathrm{R}] = T[°\mathrm{F}] + 459{,}67",
                       "Kelvin y Rankine son escalas absolutas: empiezan en el cero absoluto. El cero absoluto es 0 K = −273,15 °C = −459,67 °F = 0 °R.")
            + """<p>Puntos útiles: el agua congela a 0 °C = 32 °F = 273,15 K y hierve (a 1 atm) a 100 °C = 212 °F. A −40 las escalas Celsius y Fahrenheit coinciden.</p>
<p><b>Para comparar temperaturas</b> en escalas distintas, pásalas todas a una sola (kelvin es lo más seguro). Una <b>diferencia</b> de 1 K es igual a una diferencia de 1 °C, y una diferencia de 1 °F es igual a 1 °R = 5/9 K.</p>
<p><b>Ley cero:</b> dos cuerpos en equilibrio térmico con un tercero están en equilibrio entre sí. El calor fluye espontáneamente del cuerpo de mayor temperatura al de menor; por eso para calentar algo a 350 °C se necesita una fuente a más de 350 °C.</p>""",
            "hb": "Units and Conversion Factors (p. 1 y 2) para las equivalencias de temperatura.",
        },
        {
            "title": "Calor, calorimetría y cambios de fase",
            "body": eq("Calor sensible y latente", r"Q = mc\,\Delta T,\qquad Q = mL",
                       "$c$ calor específico, $L$ calor latente. Durante un cambio de fase a presión constante la temperatura no cambia.")
            + eq("Mezcla aislada", r"\sum Q_i = 0 \quad\Rightarrow\quad T_f = \frac{\sum m_i c_i T_i}{\sum m_i c_i} \ \text{(si no hay cambio de fase)}")
            + """<p><b>Mezcla con hielo:</b> antes de plantear la ecuación, compara dos números: el calor que el agua tibia puede entregar al enfriarse hasta 0 °C, $m_{a}c\\,(T_a - 0)$, y el calor que necesita todo el hielo para fundirse, $m_h L_f$.</p>
<ul><li>Si el agua puede entregar menos que lo necesario: se funde solo una parte, $m = m_a c T_a / L_f$, y la mezcla queda a 0 °C.</li>
<li>Si puede entregar más: se funde todo y la temperatura final se calcula con el calor que sobra.</li></ul>
<p>El agua tiene un calor específico muy alto comparado con los metales (el cobre tiene 0,093 cal/(g·°C)), así que un metal caliente sube poco la temperatura de una masa similar de agua.</p>""",
            "hb": "Thermodynamics, Properties of Single-Component Systems (p. 143) y tablas de calores específicos (p. 162 a 167).",
        },
        {
            "title": "Primera ley y gas ideal",
            "body": eq("Primera ley para un sistema cerrado", r"\Delta U = Q - W",
                       "Convención del Handbook: $Q$ positivo si entra calor, $W$ positivo si el sistema hace trabajo (se expande).")
            + eq("Gas ideal", r"PV = nRT,\qquad \Delta U = n c_v \Delta T,\qquad \Delta H = n c_p \Delta T,\qquad c_p - c_v = R",
                 "U y H de un gas ideal dependen <b>solo de la temperatura</b>. Si T no cambia, U y H no cambian, aunque cambien P y V.")
            + """<div class="formulas"><table><thead><tr><th>Proceso</th><th>Trabajo W</th><th>Consecuencia</th></tr></thead>
<tbody class="fam"><tr class="fam-head"><th colspan="3" scope="colgroup">Procesos de un gas ideal</th></tr>
<tr><td>Isocórico (V cte)</td><td>$W = 0$</td><td>$Q = \\Delta U$</td></tr>
<tr><td>Isobárico (P cte)</td><td>$W = P\\Delta V$</td><td>$Q = \\Delta H = nc_p\\Delta T$</td></tr>
<tr><td>Isotérmico (T cte)</td><td>$W = nRT\\ln(V_2/V_1)$</td><td>$\\Delta U = \\Delta H = 0$, $Q = W$</td></tr>
<tr><td>Adiabático (Q = 0)</td><td>$W = -\\Delta U$</td><td>reversible: $PV^{k} = $ cte, $k = c_p/c_v$</td></tr></tbody></table></div>
<p>Una compresión adiabática calienta el gas (se le hace trabajo y no puede perder calor). Una expansión libre de gas ideal hacia el vacío no hace trabajo ni intercambia calor, así que T no cambia.</p>""",
            "hb": "Thermodynamics, Ideal Gas (p. 144) y First Law of Thermodynamics (p. 147).",
        },
        {
            "title": "Segunda ley y entropía",
            "body": eq("Entropía", r"\Delta S = \int \frac{\delta Q_{\text{rev}}}{T},\qquad \Delta S_{\text{universo}} = \Delta S_{\text{sistema}} + \Delta S_{\text{entorno}} \ge 0",
                       "El signo igual vale solo para procesos reversibles. Un proceso con $\\Delta S_{\\text{universo}} &lt; 0$ es imposible.")
            + """<ul><li>La entropía es <b>función de estado</b>: su cambio entre dos estados no depende del camino (lo que depende del camino son Q y W). Para calcularla en un proceso irreversible se usa cualquier camino reversible entre los mismos estados.</li>
<li><b>Reservorio</b> a temperatura $T$ que recibe un calor $Q$: $\\Delta S = Q/T$ (negativo si entrega calor).</li>
<li><b>Cambio de fase</b> a $T$ constante: $\\Delta S = mL/T$. Fundir o evaporar aumenta la entropía.</li>
<li><b>Sólido o líquido</b>: $\\Delta S = mc\\ln(T_2/T_1)$.</li>
<li><b>Gas ideal</b>: $\\Delta s = c_p\\ln(T_2/T_1) - R\\ln(P_2/P_1)$.</li>
<li>Un proceso <b>adiabático reversible es isentrópico</b> ($\\Delta S = 0$). Un adiabático irreversible aumenta la entropía.</li></ul>
<div class="why"><b>Atajo:</b> si el calor pasa de un cuerpo caliente a uno frío, el caliente pierde $Q/T_c$ y el frío gana $Q/T_f$ con $T_f &lt; T_c$, así que la entropía total siempre sube. La entropía puede disminuir en un sistema (por ejemplo, al enfriarlo) siempre que el entorno gane más.</div>""",
            "hb": "Thermodynamics, Entropy, Inequality of Clausius, Increase of Entropy Principle (p. 151).",
        },
        {
            "title": "Máquinas térmicas y ciclos",
            "body": eq("Eficiencia de una máquina térmica", r"\eta = \frac{W_{\text{neto}}}{Q_H} = 1 - \frac{Q_L}{Q_H},\qquad \eta_{\text{Carnot}} = 1 - \frac{T_L}{T_H}",
                       "Temperaturas en kelvin. Ninguna máquina que opere entre $T_H$ y $T_L$ puede superar la eficiencia de Carnot.")
            + eq("Refrigerador y bomba de calor", r"\mathrm{COP}_{R} = \frac{Q_L}{W},\qquad \mathrm{COP}_{R,\text{Carnot}} = \frac{T_L}{T_H - T_L},\qquad \mathrm{COP}_{BC} = \frac{Q_H}{W} = \mathrm{COP}_R + 1")
            + """<p><b>Cómo decidir si una máquina es posible:</b> calcula su eficiencia y compárala con la de Carnot. Si $\\eta &gt; \\eta_{\\text{Carnot}}$, es imposible; si es igual, sería reversible (ideal); si es menor, es real. Equivalente: calcula $\\Delta S_{\\text{universo}} = -Q_H/T_H + Q_L/T_L$ y revisa su signo.</p>
<p><b>Equipos reales.</b> En turbinas, compresores y bombas la máxima eficiencia se logra con un proceso <b>isentrópico</b> (adiabático reversible). La eficiencia isentrópica de una turbina es $\\eta_T = (h_1 - h_2)/(h_1 - h_{2s})$: trabajo real sobre trabajo ideal. Una válvula de estrangulamiento es isoentálpica.</p>""",
            "hb": "Thermodynamics, Basic Cycles (p. 149) y Second Law of Thermodynamics (p. 150).",
        },
        {
            "title": "Propiedades del agua y tablas de vapor",
            "body": """<p>El agua puede estar como <b>líquido comprimido</b> (también llamado subenfriado), <b>líquido saturado</b>, <b>mezcla líquido-vapor</b>, <b>vapor saturado</b> o <b>vapor sobrecalentado</b>. Para saber cuál, ubica la temperatura en la tabla de saturación (Handbook p. 157) y compara el dato que te dan:</p>
<div class="formulas"><table><thead><tr><th>Dato a la temperatura T</th><th>Estado</th><th>Ejemplo a 150 °C</th></tr></thead>
<tbody class="fam"><tr class="fam-head"><th colspan="3" scope="colgroup">Regla de decisión</th></tr>
<tr><td>$P &gt; P_{sat}(T)$, o $v &lt; v_f$, o $s &lt; s_f$</td><td>líquido comprimido</td><td>$P = 1$ MPa (mayor que 0,476 MPa)</td></tr>
<tr><td>$v_f &lt; v &lt; v_g$ o $s_f &lt; s &lt; s_g$</td><td>mezcla</td><td>$v = 0{,}20$ m³/kg</td></tr>
<tr><td>$v = v_g$ o $s = s_g$</td><td>vapor saturado</td><td>$s = 6{,}838$ kJ/(kg·K)</td></tr>
<tr><td>$P &lt; P_{sat}(T)$, o $v &gt; v_g$, o $s &gt; s_g$</td><td>vapor sobrecalentado</td><td>$P = 100$ kPa</td></tr></tbody></table></div>"""
            + eq("Calidad de una mezcla", r"x = \frac{v - v_f}{v_g - v_f},\qquad h = h_f + x\,h_{fg},\qquad s = s_f + x\,s_{fg}",
                 "$x$ es la fracción en masa de vapor: 0 líquido saturado, 1 vapor saturado.")
            + """<p>Si te dan densidad en vez de volumen específico, usa $v = 1/\\rho$. Un líquido comprimido se aproxima por el líquido saturado a la misma temperatura.</p>""",
            "hb": "Thermodynamics, Properties for Two-Phase Systems (p. 144) y Steam Tables (p. 157 y 158).",
        },
    ],
    "ejemplos": [
        {
            "title": "Comparar temperaturas en tres escalas", "diff": 1,
            "stmt": "Tres cuerpos están a $T_A = 40$ °C, $T_B = 300$ K y $T_C = 110$ °F. ¿Cuál relación es CORRECTA?",
            "opts": ["$T_B &lt; T_A &lt; T_C$", "$T_A &lt; T_B &lt; T_C$", "$T_C &lt; T_A &lt; T_B$", "$T_B &lt; T_C &lt; T_A$"],
            "predict": "300 K es cerca de 27 °C, más frío que 40 °C.",
            "hint": "Pasa todo a kelvin.",
            "steps": [("Paso 1 · A kelvin", "$T_A = 313{,}15$ K, $T_C = (110 - 32)/1{,}8 + 273{,}15 = 316{,}5$ K.", "Fórmulas de conversión."),
                      ("Paso 2 · Ordenar", "$300 &lt; 313{,}15 &lt; 316{,}5$.", "")],
            "ans": "a", "final": "$T_B &lt; T_A &lt; T_C$.",
            "wrong": "b) compara los números sin convertir. c) cree que 110 °F es frío. d) confunde 110 °F con unos 40 °C exactos y se equivoca al ordenar.",
        },
        {
            "title": "Cuánto hielo se funde", "diff": 2,
            "stmt": "Se mezclan 60 g de hielo a 0 °C con 200 g de agua a 20 °C en un recipiente aislado. Con $L_f = 80$ cal/g y $c_{\\text{agua}} = 1$ cal/(g·°C), ¿cuál afirmación es VERDADERA?",
            "opts": ["Se funde todo el hielo y la mezcla queda a unos 2 °C.", "Se funden 50 g de hielo y la mezcla queda a 0 °C.", "Se funden 40 g de hielo y la mezcla queda a 0 °C.", "No se funde nada porque el hielo ya está a 0 °C."],
            "predict": "Compara el calor disponible con el necesario antes de escribir ecuaciones.",
            "hint": "¿Cuánto calor entrega el agua al bajar a 0 °C? ¿Cuánto pide todo el hielo para fundirse?",
            "steps": [("Paso 1 · Calor disponible", "$200 \\times 1 \\times 20 = 4000$ cal.", "Es lo máximo que el agua puede entregar sin bajar de 0 °C."),
                      ("Paso 2 · Calor necesario", "$60 \\times 80 = 4800$ cal para fundir todo.", "Calor latente."),
                      ("Paso 3 · Comparar", "Alcanza para $4000/80 = 50$ g; la mezcla queda a 0 °C con 10 g de hielo.", "No hay calor suficiente para fundir todo.")],
            "ans": "b", "final": "Se funden 50 g y la mezcla queda a 0 °C.",
            "wrong": "a) supone que todo se funde sin comparar. c) usa mal los datos (por ejemplo, 3200 cal). d) el hielo a 0 °C sí se funde si recibe calor.",
        },
        {
            "title": "Expansión a presión constante", "diff": 1,
            "stmt": "Un gas se expande a presión constante de 200 kPa desde 0,010 m³ hasta 0,030 m³ mientras absorbe 10 kJ de calor. ¿Cuánto cambia su energía interna?",
            "opts": ["+14 kJ", "+10 kJ", "+6 kJ", "−6 kJ"],
            "predict": "El gas usa parte del calor para empujar el pistón.",
            "hint": "$\\Delta U = Q - W$ con $W = P\\Delta V$.",
            "steps": [("Paso 1 · Trabajo", "$W = 200 \\times (0{,}030 - 0{,}010) = 4$ kJ.", "kPa por m³ da kJ."),
                      ("Paso 2 · Primera ley", "$\\Delta U = 10 - 4 = 6$ kJ.", "El trabajo hecho por el gas se resta.")],
            "ans": "c", "final": "ΔU = +6 kJ.",
            "wrong": "a) suma el trabajo en vez de restarlo. b) olvida el trabajo. d) invierte el signo.",
        },
        {
            "title": "Expansión isotérmica de un gas ideal", "diff": 2,
            "stmt": "Un mol de gas ideal se expande isotérmica y reversiblemente a 300 K hasta duplicar su volumen. Con R = 8,314 J/(mol·K), ¿cuánto calor absorbe?",
            "opts": ["0 J", "1,73 kJ", "2,49 kJ", "3,46 kJ"],
            "predict": "A temperatura constante U no cambia, así que todo el trabajo hecho viene del calor.",
            "hint": "Calcula el trabajo isotérmico.",
            "steps": [("Paso 1 · ΔU", "$\\Delta U = 0$.", "U del gas ideal depende solo de T."),
                      ("Paso 2 · Trabajo", "$W = nRT\\ln 2 = 8{,}314 \\times 300 \\times 0{,}693 = 1729$ J.", "Proceso isotérmico reversible."),
                      ("Paso 3 · Calor", "$Q = W = 1{,}73$ kJ.", "Primera ley con ΔU = 0.")],
            "ans": "b", "final": "Q ≈ 1,73 kJ.",
            "wrong": "a) confunde isotérmico con adiabático. c) usa $nRT$ sin el logaritmo. d) usa $nRT\\ln 4$ o $2nRT\\ln2$.",
        },
        {
            "title": "Entropía al fundir hielo", "diff": 1,
            "stmt": "Se funde 1,0 kg de hielo a 0 °C y 1 atm. Con $L_f = 334$ kJ/kg, ¿cuál es el cambio de entropía del agua?",
            "opts": ["0, porque la temperatura no cambia", "+1,22 kJ/K", "−1,22 kJ/K", "+334 kJ/K"],
            "predict": "Pasar de sólido a líquido aumenta el desorden.",
            "hint": "Cambio de fase reversible a temperatura constante, en kelvin.",
            "steps": [("Paso 1 · Fórmula", "$\\Delta S = Q/T = mL_f/T$.", "La temperatura es constante durante la fusión."),
                      ("Paso 2 · Valor", "$334/273{,}15 = 1{,}22$ kJ/K.", "T en kelvin.")],
            "ans": "b", "final": "ΔS ≈ +1,22 kJ/K.",
            "wrong": "a) que T sea constante no significa que S lo sea. c) el agua recibe calor, su entropía sube. d) divide por 1 en vez de por T.",
        },
        {
            "title": "Entropía del universo al transferir calor", "diff": 2,
            "stmt": "Pasan 1000 J de calor directamente de un reservorio a 500 K a otro a 250 K. ¿Cuál es el cambio de entropía del universo?",
            "opts": ["0", "+2 J/K", "−2 J/K", "+6 J/K"],
            "predict": "Es un proceso espontáneo e irreversible.",
            "hint": "Suma los cambios de entropía de cada reservorio, con su signo.",
            "steps": [("Paso 1 · Reservorio caliente", "$\\Delta S_1 = -1000/500 = -2$ J/K.", "Entrega calor."),
                      ("Paso 2 · Reservorio frío", "$\\Delta S_2 = +1000/250 = +4$ J/K.", "Recibe calor."),
                      ("Paso 3 · Total", "$-2 + 4 = +2$ J/K.", "Mayor que cero, como exige la segunda ley.")],
            "ans": "b", "final": "+2 J/K.",
            "wrong": "a) sería un proceso reversible. c) invierte los signos. d) suma valores absolutos.",
        },
        {
            "title": "¿Es posible esta máquina?", "diff": 2,
            "stmt": "Un inventor dice que su máquina recibe 1000 J por ciclo de una fuente a 500 K, entrega calor a un ambiente a 300 K y produce 450 J de trabajo por ciclo. ¿Cuál afirmación es CORRECTA?",
            "opts": ["Es posible, porque su eficiencia (45 %) es menor que 100 %.", "Es imposible, porque supera la eficiencia de Carnot de 40 %.", "Es posible y además es reversible.", "No se puede saber sin conocer el fluido de trabajo."],
            "predict": "El límite no es 100 %, es el de Carnot.",
            "hint": "Compara su eficiencia con $1 - T_L/T_H$.",
            "steps": [("Paso 1 · Eficiencia declarada", "$450/1000 = 0{,}45$.", "Definición."),
                      ("Paso 2 · Carnot", "$1 - 300/500 = 0{,}40$.", "Máxima posible entre esas temperaturas."),
                      ("Paso 3 · Comparar", "$0{,}45 &gt; 0{,}40$: imposible.", "Equivale a una entropía del universo negativa: $-1000/500 + 550/300 = -0{,}17$ J/K.")],
            "ans": "b", "final": "Es imposible.",
            "wrong": "a) el límite real es Carnot, no 100 %. c) reversible sería exactamente 40 %. d) la eficiencia de Carnot no depende del fluido.",
        },
        {
            "title": "Estado del agua con la tabla de vapor", "diff": 3,
            "stmt": "Una corriente de agua está a 150 °C con un volumen específico de 0,20 m³/kg. Usando la tabla de saturación ($v_f = 0{,}001091$ y $v_g = 0{,}3928$ m³/kg a 150 °C), ¿en qué estado está?",
            "opts": ["Líquido comprimido", "Mezcla líquido-vapor con calidad cercana a 0,51", "Vapor saturado", "Vapor sobrecalentado"],
            "predict": "0,20 está entre $v_f$ y $v_g$.",
            "hint": "Compara v con $v_f$ y $v_g$; si cae entre ambos, calcula la calidad.",
            "steps": [("Paso 1 · Comparar", "$0{,}001091 &lt; 0{,}20 &lt; 0{,}3928$.", "Entre líquido saturado y vapor saturado hay mezcla."),
                      ("Paso 2 · Calidad", "$x = (0{,}20 - 0{,}001091)/(0{,}3928 - 0{,}001091) = 0{,}51$.", "Fracción en masa de vapor.")],
            "ans": "b", "final": "Mezcla con calidad de unos 0,51.",
            "wrong": "a) requeriría $v &lt; v_f$. c) requeriría $v = v_g$. d) requeriría $v &gt; v_g$.",
        },
    ],
    "trampas": [
        ("Usar grados Celsius en Carnot o en entropía", "$1 - 27/227 = 0{,}88$ es la trampa; con kelvin da $1 - 300/500 = 0{,}40$. Toda razón de temperaturas o división por T va en kelvin."),
        ("Creer que isotérmico significa sin calor", "En una expansión isotérmica el gas absorbe calor igual al trabajo que hace. Sin calor es adiabático."),
        ("Pensar que la entropía depende del camino", "Es función de estado. Lo que depende del camino son Q y W. Las alternativas que dicen 'la entropía depende del proceso' son falsas."),
        ("Comparar eficiencia con 100 % en vez de Carnot", "Una máquina con 60 % de eficiencia puede ser imposible si Carnot entre esas temperaturas da 50 %."),
        ("Asumir que todo el hielo se funde", "Compara siempre el calor disponible con $m_h L_f$ antes de calcular una temperatura final; si te da bajo 0 °C, el supuesto era falso."),
        ("Confundir líquido comprimido con sobrecalentado", "A una temperatura dada, presión mayor que la de saturación es líquido; menor es vapor. Si mantienes T y subes P, te alejas del vapor."),
    ],
    "practica": [
        {"q": "¿A cuántos kelvin equivalen 68 °F?",
         "opts": ["341 K", "293 K", "68 K", "20 K"], "ans": "b",
         "fb": ["Suma 273 a los grados Fahrenheit.", "Correcta: 68 °F = 20 °C = 293,15 K.", "No convierte.", "Es el valor en °C."]},
        {"q": "¿A qué temperatura coinciden las escalas Celsius y Fahrenheit?",
         "opts": ["0", "−40", "−273,15", "No coinciden nunca"], "ans": "b",
         "fb": ["0 °C son 32 °F.", "Correcta: $T = 1{,}8T + 32 \\Rightarrow T = -40$.", "Es el cero absoluto en °C, que son −459,67 °F.", "Dos rectas con pendientes distintas se cortan en un punto."]},
        {"q": "Se ponen 200 g de aluminio a 100 °C en 300 g de agua a 20 °C, en un recipiente aislado. Con $c_{Al} = 0{,}215$ y $c_{\\text{agua}} = 1$ cal/(g·°C), la temperatura final es aproximadamente:",
         "opts": ["30 °C", "52 °C", "60 °C", "20 °C"], "ans": "a",
         "fb": ["Correcta: $T_f = (300\\cdot20 + 43\\cdot100)/(300 + 43) = 30$ °C.", "Promedio ponderado solo por masas, sin calores específicos.", "Promedio simple de 20 y 100.", "El agua sí se calienta un poco."]},
        {"q": "Un gas en un recipiente rígido recibe 500 J de calor. ¿Cuánto cambia su energía interna?",
         "opts": ["0", "+500 J", "−500 J", "Depende de cuánto se expanda"], "ans": "b",
         "fb": ["Con volumen constante no hay trabajo, todo el calor queda en el gas.", "Correcta: W = 0, así que ΔU = Q = 500 J.", "El gas recibe calor, U sube.", "Un recipiente rígido no se expande."]},
        {"q": "Un gas se comprime adiabáticamente y sobre él se hacen 300 J de trabajo. ¿Qué pasa?",
         "opts": ["ΔU = 0 y la temperatura no cambia.", "ΔU = −300 J y el gas se enfría.", "ΔU = +300 J y el gas se calienta.", "El gas cede 300 J de calor."], "ans": "c",
         "fb": ["Eso sería isotérmico.", "Signo invertido.", "Correcta: Q = 0 y W = −300 J (hecho sobre el gas), así que ΔU = +300 J.", "Adiabático significa Q = 0."]},
        {"q": "En una compresión isotérmica de un gas ideal, ¿cuál de estas cantidades es cero?",
         "opts": ["El calor intercambiado", "El trabajo", "El cambio de energía interna", "El cambio de entropía del gas"], "ans": "c",
         "fb": ["El gas cede calor igual al trabajo recibido.", "Se le hace trabajo para comprimirlo.", "Correcta: U (y también H) del gas ideal depende solo de T.", "El gas cede calor a T constante: su entropía baja."]},
        {"q": "Un gas ideal pasa del estado 1 al estado 2 por un camino reversible y, en otra ocasión, por uno irreversible. El cambio de entropía del gas:",
         "opts": ["Es mayor en el camino irreversible.", "Es el mismo en ambos caminos.", "Es cero en el camino reversible.", "No se puede calcular en el camino irreversible."], "ans": "b",
         "fb": ["Lo que es mayor en el irreversible es la entropía del universo, no la del gas.", "Correcta: la entropía es función de estado.", "Reversible no implica ΔS = 0; eso es adiabático reversible.", "Se calcula con cualquier camino reversible entre los mismos estados."]},
        {"q": "¿Cuál es la eficiencia máxima de una máquina térmica que opera entre 227 °C y 27 °C?",
         "opts": ["88 %", "60 %", "40 %", "12 %"], "ans": "c",
         "fb": ["Usa grados Celsius: 1 − 27/227.", "Es el cociente 300/500, no la eficiencia.", "Correcta: 1 − 300/500 = 0,40.", "No corresponde a ningún cálculo con kelvin."]},
        {"q": "¿Cuál es el coeficiente de desempeño máximo de un refrigerador que mantiene un espacio a −3 °C en un ambiente a 27 °C?",
         "opts": ["0,10", "0,90", "9,0", "10"], "ans": "c",
         "fb": ["Es la eficiencia de Carnot de una máquina, no un COP.", "Usa grados Celsius: 27/30.", "Correcta: $T_L/(T_H - T_L) = 270/30 = 9$.", "Es el COP de una bomba de calor, $T_H/(T_H - T_L)$."]},
        {"q": "Agua a 120 °C y 100 kPa. Sabiendo que a 120 °C la presión de saturación es 198,5 kPa, ¿en qué estado está?",
         "opts": ["Líquido comprimido", "Mezcla líquido-vapor", "Vapor saturado", "Vapor sobrecalentado"], "ans": "d",
         "fb": ["Sería con presión mayor que 198,5 kPa.", "La mezcla solo existe a la presión de saturación.", "Requeriría estar justo en la curva de saturación con x = 1.", "Correcta: la presión es menor que la de saturación a esa temperatura."]},
    ],
    "formulas": [
        ("Temperatura y calor", [
            ("$T[\\mathrm{K}] = T[°\\mathrm{C}] + 273{,}15$", "escala absoluta", "siempre"),
            ("$T[°\\mathrm{F}] = 1{,}8T[°\\mathrm{C}] + 32$", "Fahrenheit", "siempre"),
            ("$Q = mc\\Delta T$", "calor sensible", "sin cambio de fase"),
            ("$Q = mL$", "calor latente", "cambio de fase a T cte"),
        ]),
        ("Primera ley", [
            ("$\\Delta U = Q - W$", "sistema cerrado", "W positivo si el sistema se expande"),
            ("$PV = nRT$", "gas ideal", "T en kelvin"),
            ("$W = P\\Delta V$", "trabajo isobárico", "P constante"),
            ("$W = nRT\\ln(V_2/V_1)$", "trabajo isotérmico", "gas ideal, reversible"),
            ("$\\Delta U = nc_v\\Delta T$", "energía interna", "gas ideal, cualquier proceso"),
        ]),
        ("Segunda ley", [
            ("$\\Delta S = Q/T$", "reservorio o cambio de fase", "T constante"),
            ("$\\Delta S = mc\\ln(T_2/T_1)$", "sólido o líquido", "c constante"),
            ("$\\Delta S_{univ} \\ge 0$", "principio de aumento de entropía", "= 0 solo si es reversible"),
            ("$\\eta_C = 1 - T_L/T_H$", "Carnot", "kelvin"),
            ("$\\mathrm{COP}_{R} = T_L/(T_H - T_L)$", "refrigerador de Carnot", "kelvin"),
        ]),
        ("Tablas de vapor", [
            ("$x = (v - v_f)/(v_g - v_f)$", "calidad", "mezcla"),
            ("$h = h_f + xh_{fg}$", "entalpía de mezcla", "mezcla"),
            ("$P &gt; P_{sat}(T)$", "líquido comprimido", "a la T dada"),
            ("$P &lt; P_{sat}(T)$", "vapor sobrecalentado", "a la T dada"),
        ]),
    ],
}
