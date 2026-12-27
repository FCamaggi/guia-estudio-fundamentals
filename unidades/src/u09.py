"""Unidad U9 · Economía (M3). Fuente del fragmento unidades/u09-economia.html."""
from gen_unit import eq

UNIT = {
    "id": "u09",
    "num": "ECO",
    "title": "Economía",
    "file": "u09-economia.html",
    "module": 3,
    "weight": "12 preguntas de 32 en el módulo 3 · unos 43 minutos",
    "registro_ej": ["Guía 2'2026 P40", "Costo de oportunidad", "Concepto: sumé los moldes ya pagados", "Lo ya pagado que no cambia con la decisión es costo hundido y no entra"],
    "mapa": {
        "key": "Economía trae 12 preguntas y casi todas son de leer bien un caso: qué costo es relevante, hacia dónde se mueve un equilibrio, si la demanda es más o menos elástica, cuánto produce un monopolio o qué proyecto conviene. Hay pocas cuentas y son cortas (derivar una vez, descontar dos o tres flujos). Las alternativas incorrectas suelen sonar razonables pero contradicen un principio básico: el costo hundido no cuenta, las personas responden a incentivos, con libre entrada el beneficio económico desaparece, entre proyectos excluyentes manda el VAN.",
        "goals": [
            "Separar costo de oportunidad, costo hundido y costo marginal en un caso y decidir con lo que cambia.",
            "Predecir qué pasa con precio y cantidad cuando se mueven la oferta, la demanda o ambas.",
            "Explicar de qué depende la elasticidad y qué pasa con el ingreso total cuando cambia el precio.",
            "Calcular excedentes y la pérdida social de un monopolio o de una intervención.",
            "Encontrar la cantidad y el precio de un monopolio con IMg = CMg.",
            "Calcular VAN, perpetuidades y TIR simples, y elegir entre proyectos.",
        ],
        "exam": [
            "Principios (unidad 1 del ramo): costo de oportunidad y hundido en una decisión de producir, incentivos ante un subsidio o un impuesto.",
            "Mercados (unidad 2): precios como señales, competencia perfecta con libre entrada, desplazamientos de oferta y demanda, elasticidad según el horizonte.",
            "Excedentes y monopolio (unidad 3): producción y precio del monopolista, pérdida social irrecuperable.",
            "Evaluación de proyectos (unidad 6): VAN con dos o tres flujos, perpetuidad, qué entra en el flujo, VAN frente a TIR.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P40 a P45 y Guía 2'2026 P40 a P45 (en tu repo privado).",
        ],
    },
    "teoria": [
        {
            "title": "Costo de oportunidad, costo hundido y decisiones en el margen",
            "body": r"""<p>Una decisión se toma comparando solo lo que <b>cambia</b> entre las alternativas.</p>
<ul><li><b>Costo de oportunidad:</b> el valor de la mejor alternativa a la que renuncias. Incluye cosas que no son salida de caja: el arriendo que dejas de cobrar, el terreno propio que podrías vender, el sueldo que no ganas mientras estudias.</li>
<li><b>Costo hundido:</b> lo ya pagado que no se recupera elijas lo que elijas (moldes comprados, un estudio de mercado hecho). No entra en la decisión.</li>
<li><b>Costo evitable:</b> el que solo pagas si haces la acción (horas extra, materiales). Sí entra.</li>
<li><b>Pensar en el margen:</b> conviene una unidad más si su beneficio marginal supera su costo marginal.</li>
<li><b>Incentivos:</b> las personas responden a los precios. Si algo se abarata, se consume más, aunque una campaña diga lo contrario. Fijar un precio bajo el costo marginal (un subsidio) produce sobreconsumo y es un trade-off entre equidad y eficiencia.</li></ul>"""
            + eq("Beneficio económico de una decisión", r"\text{Beneficio} = \text{ingresos que cambian} - \text{costos evitables} - \text{costo de oportunidad}",
                 "El beneficio contable no resta el costo de oportunidad; el económico sí.")
            + r"""<div class="why"><b>Método para casos:</b> haz una lista con cada número del enunciado y marca con una H los hundidos. Suma el resto con su signo. Las alternativas que mencionan un costo ya pagado como relevante se descartan de inmediato.</div>""",
        },
        {
            "title": "Oferta, demanda y equilibrio",
            "body": r"""<p>El equilibrio está donde la cantidad demandada iguala la ofrecida. Los <b>precios son señales</b>: transmiten información sobre la escasez de un bien y así coordinan qué se produce y qué se consume.</p>
<ul><li><b>Desplaza la demanda:</b> ingreso (en un bien normal, más ingreso sube la demanda), precio de sustitutos (sube el del sustituto, sube la demanda) y complementos (sube el del complemento, baja la demanda), gustos, número de compradores, expectativas.</li>
<li><b>Desplaza la oferta:</b> costo de los insumos, tecnología (una mejora la aumenta), número de productores, precio de bienes alternativos en producción, clima.</li>
<li>Un cambio en el <b>propio precio</b> no desplaza la curva: es un movimiento a lo largo de ella.</li></ul>"""
            + r"""<div class="formulas"><table><thead><tr><th>Cambio</th><th>Precio</th><th>Cantidad</th></tr></thead><tbody>
<tr><td>Sube la demanda</td><td>sube</td><td>sube</td></tr>
<tr><td>Baja la demanda</td><td>baja</td><td>baja</td></tr>
<tr><td>Sube la oferta</td><td>baja</td><td>sube</td></tr>
<tr><td>Baja la oferta</td><td>sube</td><td>baja</td></tr>
<tr><td>Suben ambas</td><td>no se sabe</td><td>sube</td></tr>
<tr><td>Baja la demanda y sube la oferta</td><td>baja</td><td>no se sabe</td></tr>
</tbody></table></div>"""
            + r"""<p><b>Competencia perfecta:</b> producto homogéneo, información completa, muchos compradores y vendedores, libre entrada y salida. Cada firma toma el precio. Una mejora de costos que otros pueden copiar da beneficio solo en el corto plazo; con entrada e imitación, en el largo plazo el beneficio económico es cero y $P$ = mínimo del costo medio. La publicidad sin cambiar el producto no permite cobrar más, porque los compradores cambian de proveedor sin costo.</p>
<p><b>Controles de precio:</b> un precio máximo bajo el equilibrio produce escasez (exceso de demanda); un precio mínimo sobre el equilibrio produce excedente (exceso de oferta).</p>
<div class="why"><b>Doble desplazamiento:</b> mueve cada curva por separado y anota la flecha de P y de Q. La variable con flechas opuestas queda indeterminada. Si las dos quedan con flechas opuestas, la respuesta es que no se puede afirmar la dirección.</div>""",
        },
        {
            "title": "Elasticidad",
            "body": eq("Elasticidad precio de la demanda", r"\varepsilon = \frac{\%\Delta Q}{\%\Delta P}",
                       "Se informa en valor absoluto. Si $|\\varepsilon| &gt; 1$ es elástica; si $|\\varepsilon| &lt; 1$, inelástica.")
            + r"""<p><b>Más elástica cuando:</b> hay más sustitutos, el bien pesa más en el presupuesto, el bien es de lujo y no de primera necesidad, y el <b>horizonte es más largo</b> (con años, la gente se cambia de casa, compra una bicicleta, cambia de hábitos; en meses casi no puede).</p>"""
            + eq("Ingreso total y elasticidad", r"IT = P\cdot Q",
                 "Demanda inelástica: si sube el precio, sube el ingreso total. Elástica: si sube el precio, baja el ingreso total. Elasticidad unitaria: el ingreso total no cambia.")
            + r"""<div class="why"><b>Atajo:</b> en una demanda lineal la elasticidad cambia a lo largo de la recta: es elástica en la parte alta (precios altos) e inelástica en la baja.</div>""",
        },
        {
            "title": "Excedentes y pérdida social",
            "body": r"""<ul><li><b>Excedente del consumidor (EC):</b> lo que los compradores estaban dispuestos a pagar menos lo que pagan. Es el área bajo la demanda y sobre el precio.</li>
<li><b>Excedente del productor (EP):</b> lo que reciben menos su costo marginal. Área sobre la oferta y bajo el precio.</li>
<li><b>Pérdida social irrecuperable (PSI):</b> el excedente total que se pierde porque se transa una cantidad distinta de la eficiente (por un impuesto, un monopolio, un precio máximo o un subsidio). Con curvas lineales es un triángulo.</li></ul>"""
            + eq("Áreas de triángulo", r"EC = \tfrac12\,(P_{\max} - P)\,Q,\qquad PSI = \tfrac12\,(P_m - CMg)\,(Q_c - Q_m)",
                 "$P_{\\max}$ es el corte de la demanda con el eje de precios. Con CMg constante, la base del triángulo de la PSI va de $Q_m$ a $Q_c$ y la altura es la diferencia entre el precio y el CMg en $Q_m$.")
            + r"""<p>Un canon o un impuesto fijo que cobra el Estado a un monopolio traspasa excedente, pero <b>no</b> elimina la PSI: la cantidad sigue siendo la del monopolio.</p>""",
        },
        {
            "title": "Monopolio",
            "body": r"""<p>El monopolista elige la cantidad donde su <b>ingreso marginal</b> iguala su costo marginal y cobra el precio que la demanda permite para esa cantidad.</p>"""
            + eq("Regla del monopolio con demanda lineal", r"P = a - bQ\ \Rightarrow\ IMg = a - 2bQ,\qquad IMg = CMg,\qquad P_m = a - bQ_m",
                 "El IMg tiene el mismo intercepto y el doble de pendiente que la demanda. Si te dan el costo total C(Q), el CMg es su derivada.")
            + r"""<ul><li>Comparado con competencia ($P = CMg$), el monopolio produce menos y cobra más, y genera PSI.</li>
<li>Con CMg constante $c$ y demanda $P = a - bQ$: competencia da $Q_c = (a - c)/b$ y el monopolio $Q_m = (a - c)/(2b)$, la mitad.</li></ul>
<div class="why"><b>Control rápido:</b> el precio del monopolio siempre está sobre el CMg de esa cantidad. Las alternativas que leen el precio en la curva de costo marginal están mal.</div>""",
        },
        {
            "title": "Evaluación de proyectos: VAN, TIR y perpetuidades",
            "body": eq("Valor actual neto", r"VAN = -I_0 + \sum_{t=1}^{n}\frac{F_t}{(1 + r)^t}",
                       "Se acepta si VAN &gt; 0. La tasa $r$ es el costo de oportunidad del capital.")
            + eq("Perpetuidad y anualidad", r"VP = \frac{C}{r},\qquad VP = C\,\frac{1 - (1 + r)^{-n}}{r}",
                 "Perpetuidad: el primer flujo llega al final del año 1. La segunda es una anualidad de n pagos iguales.")
            + r"""<ul><li><b>TIR:</b> la tasa que hace VAN = 0. Con un solo flujo, $TIR = F_1/I_0 - 1$. Se acepta si TIR &gt; r.</li>
<li><b>Proyectos mutuamente excluyentes:</b> se elige el de <b>mayor VAN</b>, aunque tenga menor TIR. La TIR no mide escala: ganar 30 % sobre 100 crea menos valor que ganar 20 % sobre 500.</li>
<li><b>Qué entra en el flujo:</b> ingresos y costos incrementales, costos de oportunidad (terreno propio, arriendo perdido), capital de trabajo (sale al inicio y se recupera al final), impuestos. No entran los costos hundidos ni los gastos históricos que no cambian.</li>
<li><b>Nominal y real:</b> flujos nominales (con inflación) se descuentan con tasa nominal; flujos reales, con tasa real. Nunca mezclar.</li></ul>"""
            + eq("Tasa con inflación", r"d = i + f + i\cdot f",
                 "i es la tasa real, f la inflación y d la tasa nominal que usa el Handbook.")
            + r"""<div class="why"><b>Con la Casio:</b> calcula $1{,}1^{-1}$, $1{,}1^{-2}$, etc. una vez y multiplica cada flujo. Con dos o tres flujos tarda menos de un minuto.</div>""",
            "hb": "Engineering Economics (p. 230, factores P/F, P/A; p. 231, Inflation, Capitalized Costs = A/i y Rate-of-Return). Las tablas de factores empiezan en la p. 232.",
        },
    ],
    "ejemplos": [
        {
            "title": "Costo de oportunidad en una decisión de producir", "diff": 2,
            "stmt": "Un taller recibe un pedido extra de 300 piezas a 50 pesos cada una. El costo variable es 35 pesos por pieza y producir exige 2.000 pesos de horas extra. Si no produce, puede arrendar la máquina esa semana por 1.500 pesos. El año pasado pagó 10.000 pesos por esa máquina. ¿Qué conviene?",
            "opts": ["Aceptar: el beneficio económico es 1.000 pesos.", "Rechazar: hay que recuperar primero los 10.000 pesos de la máquina.", "Aceptar: el beneficio es 4.500 pesos, porque el arriendo no es un pago.", "Es indiferente, porque las horas extra y el arriendo se compensan."],
            "predict": "Los 10.000 pesos ya se pagaron y no cambian con la decisión.",
            "hint": "Margen de contribución, menos costo evitable, menos lo que dejas de ganar.",
            "steps": [("Paso 1 · Margen", "$300 \\cdot (50 - 35) = 4.500$.", ""),
                      ("Paso 2 · Restar lo que cambia", "$4.500 - 2.000 - 1.500 = 1.000$.", "Horas extra: costo evitable. Arriendo perdido: costo de oportunidad."),
                      ("Paso 3 · Descartar lo hundido", "La máquina no entra.", "")],
            "ans": "a", "final": "Aceptar, beneficio económico de 1.000 pesos.",
            "wrong": "b) trata un costo hundido como relevante. c) olvida las horas extra y el costo de oportunidad. d) los dos costos no se compensan, ambos se restan.",
        },
        {
            "title": "Dos desplazamientos a la vez", "diff": 2,
            "stmt": "En el mercado de bicicletas sube el ingreso de las familias (bicicleta es un bien normal) y al mismo tiempo baja el precio del acero con que se fabrican. ¿Qué se puede afirmar del nuevo equilibrio?",
            "opts": ["La cantidad sube y el efecto sobre el precio es indeterminado.", "Precio y cantidad suben.", "El precio baja y la cantidad sube.", "El precio sube y la cantidad es indeterminada."],
            "predict": "Una noticia mueve la demanda y la otra la oferta.",
            "hint": "Anota las flechas de P y Q para cada curva por separado.",
            "steps": [("Paso 1 · Demanda", "Más ingreso en un bien normal: la demanda sube. P sube, Q sube.", ""),
                      ("Paso 2 · Oferta", "Insumo más barato: la oferta sube. P baja, Q sube.", ""),
                      ("Paso 3 · Combinar", "Q sube en ambos casos; P tiene flechas opuestas.", "Depende de cuál desplazamiento es mayor.")],
            "ans": "a", "final": "La cantidad sube; el precio puede subir o bajar.",
            "wrong": "b) y c) suponen que un desplazamiento domina, cosa que el enunciado no dice. d) invierte cuál variable es la indeterminada.",
        },
        {
            "title": "Elasticidad e ingreso total", "diff": 1,
            "stmt": "Un cine sube la entrada de 100 a 110 pesos y la venta baja de 200 a 170 entradas por función. ¿Cuál afirmación es correcta?",
            "opts": ["La demanda es elástica y el ingreso total baja.", "La demanda es inelástica y el ingreso total sube.", "La demanda es elástica y el ingreso total sube.", "La elasticidad es 0,67 y el ingreso total no cambia."],
            "predict": "La cantidad cayó 15 % y el precio subió 10 %.",
            "hint": "$|\\varepsilon| = 15/10$.",
            "steps": [("Paso 1 · Elasticidad", "$|\\varepsilon| = 15\\,\\%/10\\,\\% = 1{,}5 &gt; 1$: elástica.", ""),
                      ("Paso 2 · Ingreso", "Antes $100\\cdot 200 = 20.000$; después $110 \\cdot 170 = 18.700$.", "Coincide con la regla: elástica y sube el precio, baja el ingreso.")],
            "ans": "a", "final": "Elástica, el ingreso total baja.",
            "wrong": "b) inelástica sería si la cantidad cayera menos de 10 %. c) contradice la regla y la cuenta. d) invierte el cociente (10/15).",
        },
        {
            "title": "Excedente del consumidor", "diff": 1,
            "stmt": "La demanda de un bien es $P = 80 - 2Q$ y el precio de mercado es 20. ¿Cuánto vale el excedente del consumidor?",
            "opts": ["900", "1.800", "600", "450"],
            "predict": "Es un triángulo con altura 80 − 20.",
            "hint": "Primero la cantidad: $20 = 80 - 2Q$.",
            "steps": [("Paso 1 · Cantidad", "$Q = 30$.", ""),
                      ("Paso 2 · Área", "$EC = \\tfrac12 \\cdot 30 \\cdot (80 - 20) = 900$.", "")],
            "ans": "a", "final": "900.",
            "wrong": "b) olvida el ½. c) usa el precio 20 como altura ($30 \\cdot 20$). d) usa la mitad de la altura dos veces.",
        },
        {
            "title": "Producción y precio del monopolio", "diff": 2,
            "stmt": "Un monopolista enfrenta la demanda $P = 120 - Q$ y tiene costo total $C(Q) = 200 + 20Q + Q^2$. Si maximiza su beneficio, ¿cuánto produce y a qué precio vende?",
            "opts": ["Q = 25 y P = 95", "Q = 33,3 y P = 86,7", "Q = 60 y P = 60", "Q = 25 y P = 70"],
            "predict": "El monopolio produce donde IMg = CMg y lee el precio en la demanda.",
            "hint": "$IMg = 120 - 2Q$ y $CMg = 20 + 2Q$.",
            "steps": [("Paso 1 · Igualar", "$120 - 2Q = 20 + 2Q \\Rightarrow Q = 25$.", "El costo fijo 200 no cambia la cantidad."),
                      ("Paso 2 · Precio", "$P = 120 - 25 = 95$.", "En la demanda, no en el costo.")],
            "ans": "a", "final": "Q = 25 y P = 95.",
            "wrong": "b) iguala precio a CMg: es la solución de competencia. c) iguala IMg a cero: maximiza ingreso, no beneficio. d) lee el precio en el CMg ($20 + 2\\cdot 25$).",
        },
        {
            "title": "Pérdida social del monopolio", "diff": 2,
            "stmt": "La demanda es $P = 100 - 2Q$ y el costo marginal es constante e igual a 20. ¿Cuál es la pérdida social irrecuperable si el mercado es un monopolio en vez de competencia perfecta?",
            "opts": ["400", "800", "1.600", "0, porque el monopolio solo traspasa excedente."],
            "predict": "El monopolio produce la mitad que la competencia cuando el CMg es constante.",
            "hint": "Competencia: $P = CMg$. Monopolio: $100 - 4Q = 20$.",
            "steps": [("Paso 1 · Competencia", "$100 - 2Q = 20 \\Rightarrow Q_c = 40$.", ""),
                      ("Paso 2 · Monopolio", "$Q_m = 20$, $P_m = 60$.", ""),
                      ("Paso 3 · Triángulo", "$PSI = \\tfrac12 (60 - 20)(40 - 20) = 400$.", "")],
            "ans": "a", "final": "400.",
            "wrong": "b) olvida el ½. c) usa toda la cantidad de competencia como base y olvida el ½. d) el traspaso de excedente existe, pero además se pierde el triángulo.",
        },
        {
            "title": "VAN con tres flujos", "diff": 2,
            "stmt": "Un proyecto invierte 1.000 hoy y entrega 500, 400 y 300 al final de los años 1, 2 y 3. Con una tasa de 10 % anual, ¿cuál es el VAN y qué se decide?",
            "opts": ["VAN ≈ 10,5; se acepta.", "VAN = 200; se acepta.", "VAN ≈ −10,5; se rechaza.", "VAN ≈ 90,9; se acepta."],
            "predict": "Sin descontar sobran 200; descontando queda mucho menos.",
            "hint": "Factores: 0,9091; 0,8264; 0,7513.",
            "steps": [("Paso 1 · Descontar", "$500(0{,}9091) + 400(0{,}8264) + 300(0{,}7513) = 454{,}5 + 330{,}6 + 225{,}4 = 1.010{,}5$.", ""),
                      ("Paso 2 · Restar inversión", "$VAN = 1.010{,}5 - 1.000 = 10{,}5 &gt; 0$.", "")],
            "ans": "a", "final": "VAN ≈ 10,5, se acepta.",
            "wrong": "b) no descuenta. c) cambia el signo. d) descuenta todos los flujos un solo año ($1.200/1{,}1 - 1.000$).",
        },
        {
            "title": "VAN frente a TIR en proyectos excluyentes", "diff": 2,
            "stmt": "Con tasa de 10 %, el proyecto X invierte 100 y recibe 130 en un año (TIR 30 %); el Y invierte 500 y recibe 600 en un año (TIR 20 %). Solo se puede hacer uno. ¿Cuál conviene?",
            "opts": ["Y, porque su VAN (45,5) es mayor que el de X (18,2).", "X, porque su TIR es mayor.", "Cualquiera, porque ambas TIR superan 10 %.", "Ninguno, porque X invierte muy poco."],
            "predict": "La TIR no considera la escala.",
            "hint": "Calcula los dos VAN.",
            "steps": [("Paso 1 · VAN de X", "$130/1{,}1 - 100 = 18{,}2$.", ""),
                      ("Paso 2 · VAN de Y", "$600/1{,}1 - 500 = 45{,}5$.", ""),
                      ("Paso 3 · Criterio", "En excluyentes manda el VAN.", "Crea más valor en pesos.")],
            "ans": "a", "final": "Y.",
            "wrong": "b) la TIR más alta no implica más valor. c) que ambos sean aceptables no los hace iguales. d) la escala no es motivo para rechazar un VAN positivo.",
        },
    ],
    "trampas": [
        ("Contar el costo hundido", "Moldes, estudios o maquinaria ya pagados aparecen en el enunciado para tentar. Si no cambian con la decisión, no entran, aunque sean montos grandes."),
        ("Olvidar el costo de oportunidad", "El terreno propio, el arriendo que se deja de cobrar o el sueldo que no se gana sí son costos, aunque no haya salida de caja."),
        ("Precio del monopolio en la curva de costo", "Con IMg = CMg sacas la cantidad; el precio sale de la demanda. La alternativa con el precio leído en el CMg siempre está."),
        ("Elegir por TIR entre excluyentes", "Con proyectos mutuamente excluyentes manda el VAN. La TIR solo dice si un proyecto, solo, es aceptable."),
        ("Doble desplazamiento con respuesta segura", "Cuando la oferta y la demanda se mueven a la vez, una de las dos variables queda indeterminada. Si el enunciado no da magnitudes, desconfía de la alternativa que afirma las dos."),
        ("Elasticidad fija para bienes necesarios", "Ningún bien tiene elasticidad independiente del tiempo. En el largo plazo la demanda siempre es más elástica, también la del transporte o la luz."),
    ],
    "practica": [
        {"q": "Una empresa pagó 20 millones de pesos por un estudio de mercado para un proyecto nuevo. Al evaluar hoy si hacer el proyecto, ¿cómo se trata ese monto?",
         "opts": ["No se incluye: es un costo hundido.", "Se resta en el año 0 del VAN.", "Se reparte en partes iguales en los años del proyecto.", "Se incluye solo si el VAN sin él es positivo."], "ans": "a",
         "fb": ["Correcta: ya se pagó y no cambia con la decisión.", "Restarlo castiga al proyecto por un gasto que ya ocurrió.", "Repartirlo no cambia que sea hundido.", "Un costo hundido no entra en ningún caso."]},
        {"q": "Para estudiar un año a tiempo completo, pagas 8 millones de arancel y dejas un trabajo de 12 millones al año. Comerías lo mismo (3 millones) estudies o no. ¿Cuál es el costo económico de estudiar ese año?",
         "opts": ["20 millones", "23 millones", "8 millones", "12 millones"], "ans": "a",
         "fb": ["Correcta: arancel más sueldo al que renuncias.", "La comida se paga igual en ambas alternativas.", "Falta el costo de oportunidad del sueldo.", "Falta el arancel."]},
        {"q": "Sube fuertemente el precio del té. ¿Qué pasa en el mercado del café, si son sustitutos?",
         "opts": ["Suben el precio y la cantidad de café.", "Baja el precio y sube la cantidad de café.", "Baja la demanda de café.", "Nada, porque cambió el precio de otro bien."], "ans": "a",
         "fb": ["Correcta: la demanda de café se desplaza a la derecha.", "Eso pasa cuando sube la oferta.", "Sería así si fueran complementos.", "El precio de un sustituto desplaza la demanda."]},
        {"q": "El gobierno fija para el arriendo un precio máximo inferior al de equilibrio. ¿Qué se espera?",
         "opts": ["Escasez: la cantidad demandada supera la ofrecida.", "Exceso de oferta de departamentos.", "No hay efecto, porque el precio máximo está bajo el equilibrio.", "Sube la cantidad transada."], "ans": "a",
         "fb": ["Correcta: a ese precio más gente quiere arrendar y menos dueños ofrecen.", "Eso pasa con un precio mínimo sobre el equilibrio.", "Un precio máximo no tiene efecto si está sobre el equilibrio; aquí está bajo.", "Se transa la cantidad ofrecida, que es menor."]},
        {"q": "La demanda por un medicamento sin sustitutos es inelástica. Si la farmacia sube el precio 10 %, el ingreso total:",
         "opts": ["Sube.", "Baja.", "No cambia.", "Baja a la mitad."], "ans": "a",
         "fb": ["Correcta: la cantidad cae menos de 10 %.", "Eso pasa con demanda elástica.", "Eso es elasticidad unitaria.", "No hay base para ese número."]},
        {"q": "En un mercado de competencia perfecta con libre entrada, en el largo plazo:",
         "opts": ["El beneficio económico de cada firma es cero.", "Las firmas más antiguas mantienen beneficios por su marca.", "El precio queda sobre el costo medio mínimo.", "Solo sobrevive una firma."], "ans": "a",
         "fb": ["Correcta: la entrada empuja el precio al mínimo del costo medio.", "Con producto homogéneo la marca no permite sobreprecio.", "La entrada elimina esa diferencia.", "Eso describe un monopolio natural."]},
        {"q": "Un monopolio enfrenta $P = 60 - Q$ y tiene costo marginal constante igual a 10. ¿Qué precio cobra?",
         "opts": ["35", "25", "10", "50"], "ans": "a",
         "fb": ["Correcta: $60 - 2Q = 10$ da $Q = 25$ y $P = 60 - 25$.", "Es la cantidad, no el precio.", "Es el precio de competencia.", "Es la cantidad de competencia, no un precio."]},
        {"q": "Un local entrega un arriendo neto de 30.000 pesos al año para siempre, desde el final del año 1. Con tasa de 6 % anual, ¿cuánto vale hoy?",
         "opts": ["500.000", "1.800.000", "530.000", "180.000"], "ans": "a",
         "fb": ["Correcta: $30.000/0{,}06$.", "Multiplica en vez de dividir.", "Suma un flujo extra hoy, pero el primero llega en un año.", "Multiplica 30.000 por 6."]},
        {"q": "Un proyecto invierte 1.000 hoy y entrega 1.150 en un año. Si el costo de capital es 12 %, ¿cuál es la TIR y se acepta?",
         "opts": ["15 %; se acepta.", "15 %; se rechaza.", "12 %; es indiferente.", "26,8 %; se acepta."], "ans": "a",
         "fb": ["Correcta: $1.150/1.000 - 1$, y 15 % &gt; 12 %.", "Con TIR mayor que la tasa se acepta.", "12 % es la tasa de descuento, no la TIR.", "26,8 es el VAN a 12 %, no una tasa."]},
        {"q": "La tasa real es 5 % anual y la inflación esperada es 3 % anual. ¿Qué tasa nominal se usa para descontar flujos nominales?",
         "opts": ["8,15 %", "8 %", "2 %", "15 %"], "ans": "a",
         "fb": ["Correcta: $0{,}05 + 0{,}03 + 0{,}05 \\cdot 0{,}03$.", "Es la aproximación; falta el término cruzado.", "Resta en vez de componer.", "Multiplica las tasas."]},
    ],
    "formulas": [
        ("Decisiones y mercado", [
            ("$\\text{Beneficio} = \\Delta\\text{ingresos} - \\text{costos evitables} - \\text{costo de oportunidad}$", "Beneficio económico de una decisión", "Sin costos hundidos"),
            ("$\\varepsilon = \\%\\Delta Q / \\%\\Delta P$", "Elasticidad precio; $|\\varepsilon| &gt; 1$ elástica", "Cambio en el propio precio"),
            ("$IT = P\\cdot Q$", "Inelástica: sube P, sube IT. Elástica: sube P, baja IT", "Siempre"),
        ]),
        ("Excedentes y monopolio", [
            ("$EC = \\tfrac12 (P_{\\max} - P) Q$", "Excedente del consumidor con demanda lineal", "Demanda lineal"),
            ("$IMg = a - 2bQ$", "Ingreso marginal de $P = a - bQ$", "Demanda lineal"),
            ("$IMg = CMg$; $P_m$ en la demanda", "Cantidad y precio del monopolio", "Precio único"),
            ("$PSI = \\tfrac12 (P_m - CMg)(Q_c - Q_m)$", "Pérdida social del monopolio", "CMg constante"),
        ]),
        ("Evaluación de proyectos", [
            ("$VAN = -I_0 + \\sum F_t/(1 + r)^t$", "Valor actual neto; se acepta si es positivo", "Flujos al final de cada año"),
            ("$VP = C/r$", "Perpetuidad (Handbook: Capitalized Costs)", "Primer flujo en el año 1"),
            ("$VP = C\\,[1 - (1 + r)^{-n}]/r$", "Anualidad de n pagos (factor P/A)", "Pagos iguales"),
            ("$TIR = F_1/I_0 - 1$", "TIR con un solo flujo", "Un flujo en el año 1"),
            ("$d = i + f + i f$", "Tasa nominal desde real e inflación", "Flujos nominales"),
        ]),
    ],
}
