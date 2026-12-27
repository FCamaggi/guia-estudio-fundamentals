"""Unidad U11 · Ética (M3). Fuente del fragmento unidades/u11-etica.html.

Contenido con palabras propias. El Código de Ética del Colegio de Ingenieros de Chile se resume, no se cita.
"""

UNIT = {
    "id": "u11",
    "num": "ETI",
    "title": "Ética",
    "file": "u11-etica.html",
    "module": 3,
    "weight": "8 preguntas de 32 en el módulo 3 (solo hasta 2027) · unos 29 minutos",
    "registro_ej": ["Guía 2'2026 P53", "Ética de la virtud", "Concepto: marqué que la virtud se enseña como una materia", "Las virtudes del carácter se adquieren con la práctica, no con clases"],
    "formulas_head": ["Corriente o norma", "Idea central", "Cómo reconocerla en la pregunta"],
    "mapa": {
        "key": "Ética trae 8 preguntas y no tiene cuentas. Hay dos tipos: preguntas de teoría (qué tareas tiene la ética, cómo es la ética de Aristóteles, qué diría Kant, Rawls o Jonas) y casos de un ingeniero que debe decidir algo (aprobar un diseño legal pero riesgoso, ocultar un error, aceptar un encargo imposible). En los casos casi siempre gana la alternativa que pone primero la seguridad y el bienestar de las personas, dice la verdad y no se esconde detrás de que algo es legal o de que otro es responsable.",
        "goals": [
            "Distinguir moral y ética, y nombrar las tareas de la ética.",
            "Reconocer las ideas de la ética de la virtud, la ética kantiana, el utilitarismo y la justicia de Rawls.",
            "Explicar la responsabilidad social de la empresa, la ética de la tecnología de Hans Jonas y la sustentabilidad.",
            "Aplicar el Código de Ética del Colegio de Ingenieros de Chile a casos de seguridad, conflicto de interés, confidencialidad y competencia profesional.",
        ],
        "exam": [
            "Fundamentos (FIL188 unidad 1): moral y ética, tareas de la ética, relativismo.",
            "Teorías (unidad 2): características de la ética de la virtud aristotélica; Kant, utilitarismo y Rawls.",
            "Ética profesional (unidad 3): un caso con un principio en juego (seguridad, transparencia, autonomía, justicia).",
            "Código de ética (unidad 4): qué debe hacer el ingeniero según el código en una relación con clientes, colegas o la comunidad.",
            "Para practicar con preguntas oficiales: Guía 1'2027 P52 a P55 y Guía 2'2026 P52 a P55 (en tu repo privado, junto al texto completo del código).",
        ],
        "extra": '<div class="why"><b>Cómo leer una pregunta de ética:</b> subraya la palabra que pide (CORRECTA, INCORRECTA, PRIORITARIA, MÁS DIRECTAMENTE). Después descarta las alternativas extremas ("por definición", "solo porque lo dice la ley", "delegar la responsabilidad"). Casi siempre quedan dos, y la buena es la que protege a terceros con información veraz.</div>',
    },
    "teoria": [
        {
            "title": "Moral, ética y relativismo",
            "body": r"""<ul><li><b>Moral:</b> el conjunto de normas, valores y costumbres con que una persona o una sociedad vive y juzga lo que está bien o mal. Es la moral vivida, de primer orden.</li>
<li><b>Ética o filosofía moral:</b> la reflexión sobre la moral. No inventa ni descubre normas para imponerlas: las examina con razones.</li></ul>
<p><b>Tareas de la ética</b> (en la versión del curso, siguiendo a Adela Cortina):</p>
<ol><li><b>Aclarar</b> qué es lo moral y en qué se distingue de lo legal, lo religioso o la costumbre.</li>
<li><b>Fundamentar:</b> dar razones de por qué hay normas morales y por qué unas son mejores que otras.</li>
<li><b>Aplicar</b> esos principios a ámbitos concretos (ética de la ingeniería, bioética, ética empresarial).</li></ol>
<p>"Descubrir" normas no es una tarea de la ética: lo moral ya está en la vida de las personas.</p>
<ul><li><b>Relativismo:</b> la idea de que lo bueno depende solo de cada cultura o de cada persona. Su problema: si fuera cierto, no se podría criticar con razones ninguna práctica (ni la esclavitud) ni hablar de progreso moral.</li>
<li><b>Pluralismo:</b> distinto del relativismo. Acepta que hay muchas ideas de vida buena (<b>ética de máximos</b>, que invita), pero exige a todos unos mínimos de justicia comunes (<b>ética de mínimos</b>, que obliga).</li></ul>
<div class="why"><b>Ley y ética:</b> la ley es un piso, no el techo. Que un proyecto cumpla la norma no lo vuelve éticamente correcto si se sabe que dañará a otros.</div>""",
            "hb": "Ethics and Professional Practice (p. 4) trae las reglas del NCEES de Estados Unidos. Coinciden en lo central (seguridad pública primero, competencia, veracidad, conflicto de interés), pero el examen UC pregunta por el código del Colegio de Ingenieros de Chile, que no está en el Handbook.",
        },
        {
            "title": "Ética de la virtud (Aristóteles)",
            "body": r"""<ul><li><b>Teleológica:</b> toda acción busca un fin (telos), y el fin último, que se busca por sí mismo, es la <b>eudaimonía</b>: la felicidad entendida como vida lograda, no como placer. Por eso no es hedonista.</li>
<li>Es una <b>ética de máximos</b>: propone un ideal de vida buena, no solo deberes mínimos.</li>
<li><b>Virtud:</b> una disposición estable a actuar bien, que elige el <b>término medio</b> entre dos vicios según lo que indica la razón. Ejemplo: la valentía está entre la cobardía y la temeridad; la generosidad, entre la tacañería y el derroche.</li>
<li>Las virtudes del carácter (éticas) <b>se adquieren con el hábito</b>: uno se vuelve justo haciendo actos justos. No se aprenden como una materia. Las virtudes intelectuales sí se enseñan.</li>
<li><b>Prudencia (phronesis):</b> la virtud de saber qué conviene hacer en cada caso concreto. Guía a todas las demás, y en el curso se presenta como la virtud más perfecta.</li>
<li>Virtud es actuar de acuerdo con la razón.</li></ul>
<div class="why"><b>Palabras que la delatan:</b> fin, felicidad, eudaimonía, hábito, carácter, término medio, prudencia. Si una alternativa dice que es una ética del deber, de mínimos o hedonista, está mal.</div>""",
        },
        {
            "title": "Kant, el utilitarismo y Rawls",
            "body": r"""<p><b>Kant (ética del deber, deontológica):</b> una acción es moral si se hace <b>por deber</b>, con buena voluntad, sin importar sus consecuencias. El deber se expresa en el <b>imperativo categórico</b>, que manda sin condiciones (a diferencia del hipotético: "si quieres X, haz Y"). Dos formulaciones dichas en simple:</p>
<ul><li><b>Universalidad:</b> actúa solo según reglas que podrías querer que todos siguieran. Prometer en falso no pasa la prueba: si todos lo hicieran, nadie creería en las promesas.</li>
<li><b>Humanidad como fin:</b> trata a las personas, incluido tú, siempre como fines y nunca solo como medios.</li></ul>
<p>De ahí sale la <b>dignidad</b>: las cosas tienen precio y se pueden cambiar por otras; las personas tienen dignidad y no se intercambian. Es la base de los <b>derechos humanos</b> y de la <b>autonomía</b> (cada persona decide por sí misma con información verdadera).</p>
<p><b>Utilitarismo (Bentham, Mill), consecuencialista:</b> lo correcto es lo que produce la <b>mayor felicidad para el mayor número</b>. Se juzga por los resultados sumados. Crítica clásica: puede justificar sacrificar a una minoría si el total mejora.</p>
<p><b>Rawls (justicia como equidad):</b> imagina elegir las reglas de la sociedad en una <b>posición original</b>, detrás de un <b>velo de ignorancia</b> (sin saber si serás rico o pobre, sano o enfermo). Así se elegirían dos principios:</p>
<ol><li>Iguales libertades básicas para todos (tiene prioridad).</li>
<li>Las desigualdades solo se aceptan si hay igualdad de oportunidades y si benefician a los <b>menos aventajados</b> (principio de diferencia).</li></ol>
<p>Rawls critica al utilitarismo porque, al sumar el bienestar, no toma en serio que cada persona es distinta y tiene derechos que no se pueden sacrificar por el total.</p>""",
        },
        {
            "title": "Empresa, tecnología y sustentabilidad",
            "body": r"""<ul><li><b>Responsabilidad social de la empresa:</b> la empresa responde no solo a sus dueños sino a todos los <b>grupos de interés</b> que afecta (trabajadores, clientes, comunidad, proveedores, medioambiente). Va más allá de cumplir la ley y de ganar dinero, aunque no lo excluye.</li>
<li><b>Hans Jonas (El principio de responsabilidad):</b> la técnica moderna tiene efectos que llegan muy lejos en el espacio y en el tiempo, y a veces son irreversibles. Las éticas tradicionales pensaban en el prójimo cercano; hace falta una ética de la responsabilidad hacia las <b>generaciones futuras</b> y la naturaleza. Su imperativo, dicho en simple: actúa de manera que los efectos de tu acción no pongan en peligro la continuidad de una vida humana auténtica en la Tierra. Propone una <b>heurística del temor</b>: ante la incertidumbre sobre un daño grave, dar más peso al pronóstico malo que al bueno (idea cercana al principio de precaución).</li>
<li><b>Desarrollo sustentable</b> (Informe Brundtland, 1987): satisfacer las necesidades del presente sin comprometer la capacidad de las generaciones futuras de satisfacer las suyas. Tiene tres dimensiones: económica, social y ambiental.</li></ul>
<div class="why"><b>Principios en casos de ética profesional:</b> transparencia y veracidad (no engañar al público ni maquillar datos), autonomía (que las personas decidan con información confiable), justicia (repartir cargas y beneficios), no dañar y responsabilidad por las consecuencias. La pregunta suele pedir el principio "más directamente en riesgo": elige el que se viola en el hecho mismo, no una consecuencia lejana.</div>""",
        },
        {
            "title": "Código de Ética del Colegio de Ingenieros de Chile",
            "body": r"""<p>Es obligatorio para los ingenieros colegiados y no se puede alegar desconocerlo. Está ordenado por relaciones. Resumen con palabras propias de lo que más se pregunta:</p>
<div class="formulas"><table><thead><tr><th>Relación</th><th>Lo que pide el código</th></tr></thead><tbody>
<tr><td>Normas básicas</td><td>Mantener independencia de criterio aunque haya presiones; advertir a clientes y empleadores qué puede pasar si ignoran sus recomendaciones; no recibir beneficios fuera de contrato; no aprovechar el cargo.</td></tr>
<tr><td>Ejercicio profesional</td><td>Trabajar solo en lo que se domina y rechazar lo que no se puede hacer bien; considerar primero el impacto social y ambiental; informes objetivos y veraces, declarando cualquier interés personal; avisar los riesgos para la seguridad y la salud; responder por lo que se firma; no coludirse en licitaciones; no aceptar remuneración ligada a resultados si compromete el juicio profesional; no falsear antecedentes ni prestar el nombre.</td></tr>
<tr><td>Colegas</td><td>Firmar trabajos ajenos solo si están bajo su dependencia o después de revisarlos; avisar al colega antes de revisar su trabajo; no dañar su reputación; reconocer la autoría; rechazar encargos de un superior que contradigan el código; denunciar las faltas de otros ingenieros.</td></tr>
<tr><td>Mandantes (clientes y empleadores)</td><td>Informarles a tiempo del alcance del trabajo y de sus consecuencias para la seguridad y el medioambiente; lealtad y confidencialidad; evitar el conflicto de interés o declararlo a tiempo; dar el mejor servicio mientras no vaya contra la buena práctica profesional, los deberes del ingeniero o el interés de la comunidad; el secreto profesional permite negarse a informar, salvo ante un tribunal competente.</td></tr>
<tr><td>Comunidad</td><td>De su trabajo dependen la vida y la seguridad de las personas; mejorar la seguridad, salud y bienestar, con desarrollo sustentable.</td></tr>
<tr><td>Colegio</td><td>Denunciar a quien ejerza sin estar habilitado; respetar los estatutos y las resoluciones del Colegio.</td></tr>
</tbody></table></div>
<div class="why"><b>Regla para los casos:</b> el interés del cliente manda solo hasta donde no choca con la seguridad de las personas, la verdad o la comunidad. Si un encargo no se puede hacer bien con las condiciones impuestas, el código pide no aceptarlo, en vez de aceptarlo y bajar la calidad en silencio. Revisar las preguntas "INCORRECTO afirmar": la confidencialidad protege al cliente, así que informar a la comunidad sobre materias confidenciales es lo que el código no pide.</div>""",
        },
    ],
    "ejemplos": [
        {
            "title": "Moral y ética", "diff": 1,
            "stmt": "¿Cuál afirmación distingue CORRECTAMENTE moral y ética?",
            "opts": ["La moral son las normas con que se vive; la ética es la reflexión filosófica que las examina y fundamenta.",
                     "La moral es individual y la ética es la ley del Estado.",
                     "Son sinónimos: ambas describen las costumbres de una cultura.",
                     "La ética es un conjunto de normas que se descubre, y la moral las aplica."],
            "predict": "Una es de primer orden (se vive) y la otra de segundo orden (se piensa).",
            "hint": "Filosofía moral = ética.",
            "steps": [("Paso 1 · Moral", "Normas, valores y costumbres vividos.", ""),
                      ("Paso 2 · Ética", "Reflexión racional sobre esa moral: aclara, fundamenta y aplica.", "")],
            "ans": "a", "final": "Moral vivida y ética como reflexión.",
            "wrong": "b) la ética no es la ley; la ley es otro orden normativo. c) en filosofía se distinguen. d) descubrir no es tarea de la ética.",
        },
        {
            "title": "Relativismo", "diff": 2,
            "stmt": "Si el relativismo cultural fuera verdadero, ¿qué consecuencia tendría?",
            "opts": ["No se podría criticar con razones una práctica de otra cultura ni hablar de progreso moral.",
                     "Todas las culturas compartirían los mismos valores.",
                     "Habría una única ética válida para todos, la de la mayoría.",
                     "Las normas morales serían iguales a las leyes de cada país."],
            "predict": "Si lo bueno depende solo de cada cultura, no hay un criterio común para comparar.",
            "hint": "Piensa en una práctica que hoy condenamos y que antes era aceptada.",
            "steps": [("Paso 1 · Definición", "Bueno = lo que cada cultura aprueba.", ""),
                      ("Paso 2 · Consecuencia", "Sin criterio común, ninguna crítica externa tendría razones, y abolir la esclavitud no sería mejorar, solo cambiar.", "")],
            "ans": "a", "final": "No habría crítica ni progreso moral.",
            "wrong": "b) el relativismo parte de que los valores son distintos. c) eso es lo opuesto: una ética única. d) confunde moral con ley.",
        },
        {
            "title": "La virtud como término medio", "diff": 1,
            "stmt": "Según Aristóteles, la valentía es:",
            "opts": ["El término medio entre la cobardía y la temeridad, que se adquiere con el hábito.",
                     "La ausencia total de miedo, que se tiene de nacimiento.",
                     "Un deber que se cumple por respeto a la ley moral, sin importar el fin.",
                     "Lo que produce más placer en el momento de actuar."],
            "predict": "Busca las palabras de Aristóteles: término medio y hábito.",
            "hint": "Una virtud está entre un exceso y un defecto.",
            "steps": [("Paso 1 · Vicios", "Defecto de valor: cobardía. Exceso: temeridad.", ""),
                      ("Paso 2 · Cómo se adquiere", "Practicando actos valientes hasta que se vuelven carácter.", "")],
            "ans": "a", "final": "Término medio, por hábito.",
            "wrong": "b) no tener miedo es temeridad, y las virtudes no son innatas. c) describe la ética kantiana. d) la eudaimonía no es placer.",
        },
        {
            "title": "La prueba de Kant", "diff": 2,
            "stmt": "Para cerrar un contrato, una ingeniera promete a un cliente un plazo que sabe que no podrá cumplir. Desde la ética de Kant, esa acción es:",
            "opts": ["Incorrecta, porque la regla de prometer en falso no se puede universalizar y usa al cliente solo como medio.",
                     "Correcta si el proyecto termina bien y el cliente queda satisfecho.",
                     "Correcta, porque no hay ninguna ley que lo prohíba.",
                     "Indiferente, porque las promesas comerciales no tienen valor moral."],
            "predict": "Para Kant las consecuencias no deciden.",
            "hint": "¿Qué pasaría si todos prometieran en falso?",
            "steps": [("Paso 1 · Universalidad", "Si todos lo hicieran, las promesas dejarían de creerse: la regla se destruye sola.", ""),
                      ("Paso 2 · Humanidad", "El cliente decide con información falsa: se lo trata solo como medio para cerrar el contrato.", "")],
            "ans": "a", "final": "Incorrecta para Kant.",
            "wrong": "b) es razonamiento consecuencialista. c) confunde ética con ley. d) para Kant toda acción hecha con voluntad tiene valor moral.",
        },
        {
            "title": "Rawls frente al utilitarismo", "diff": 2,
            "stmt": "Un plan de obras públicas aumenta el bienestar total de una región, pero empeora la situación de la comuna más pobre. ¿Cuál afirmación es CORRECTA?",
            "opts": ["Un utilitarista tendería a aprobarlo; Rawls lo rechazaría, porque la desigualdad no beneficia a los menos aventajados.",
                     "Ambos lo aprobarían, porque el bienestar total sube.",
                     "Ambos lo rechazarían, porque toda desigualdad es injusta.",
                     "Rawls lo aprobaría si la mayoría vota a favor."],
            "predict": "Uno suma el bienestar; el otro mira al peor situado.",
            "hint": "Principio de diferencia.",
            "steps": [("Paso 1 · Utilitarismo", "Mayor felicidad total: aprueba.", ""),
                      ("Paso 2 · Rawls", "Una desigualdad solo se justifica si mejora a los menos aventajados; aquí los empeora.", "")],
            "ans": "a", "final": "Utilitarista sí, Rawls no.",
            "wrong": "b) Rawls no acepta sacrificar al peor situado. c) Rawls sí acepta desigualdades que benefician a los menos aventajados. d) la regla de mayoría no es el criterio de Rawls.",
        },
        {
            "title": "Hans Jonas y la tecnología", "diff": 2,
            "stmt": "Una empresa quiere liberar al ambiente un organismo modificado genéticamente. Los efectos a largo plazo son inciertos, pero podrían ser graves e irreversibles. ¿Qué recomendaría Hans Jonas?",
            "opts": ["Dar más peso al pronóstico de daño grave y actuar con precaución, por responsabilidad con las generaciones futuras.",
                     "Liberarlo, porque mientras no se pruebe el daño no hay responsabilidad.",
                     "Decidir por votación entre los accionistas.",
                     "Liberarlo si los beneficios esperados hoy superan los costos esperados hoy."],
            "predict": "Jonas escribe justamente para tecnologías con efectos lejanos e irreversibles.",
            "hint": "Heurística del temor.",
            "steps": [("Paso 1 · Alcance", "Efectos en el tiempo y quizás irreversibles: hay responsabilidad hacia quienes aún no existen.", ""),
                      ("Paso 2 · Incertidumbre", "Ante un daño grave posible, prima el pronóstico malo.", "")],
            "ans": "a", "final": "Precaución y responsabilidad hacia el futuro.",
            "wrong": "b) es lo opuesto de la heurística del temor. c) los afectados futuros no votan. d) un cálculo solo de hoy ignora a las generaciones futuras.",
        },
        {
            "title": "Seguridad frente a plazos", "diff": 2,
            "stmt": "Durante una obra, un ingeniero detecta que un muro de contención tiene un error de diseño que podría causar un derrumbe. Su jefe le pide no informar para no atrasar la entrega. Según el código de ética, ¿qué debe hacer?",
            "opts": ["Informar el riesgo a quien corresponda y rechazar la instrucción, porque contradice el código.",
                     "Obedecer, porque la responsabilidad es del jefe.",
                     "Esperar a que termine la obra y avisar después.",
                     "Corregir el error en secreto sin avisar a nadie para no generar conflicto."],
            "predict": "El código pone la seguridad de las personas por sobre los plazos y la jerarquía.",
            "hint": "Busca el deber de informar riesgos y el de rechazar encargos contrarios al código.",
            "steps": [("Paso 1 · Deber de informar", "Debe avisar los riesgos para la seguridad que salen de las obras en que participa.", ""),
                      ("Paso 2 · Jerarquía", "Debe rechazar los encargos de un superior que estén en conflicto con el código.", "")],
            "ans": "a", "final": "Informar y rechazar la instrucción.",
            "wrong": "b) el código no acepta las presiones como justificación. c) el riesgo es actual. d) corregir está bien, pero ocultarlo falta a la veracidad y al deber de informar a mandantes.",
        },
        {
            "title": "Conflicto de interés", "diff": 1,
            "stmt": "Una ingeniera integra la comisión que evalúa las ofertas de una licitación y descubre que una de las empresas postulantes es de su hermano. Según el código, lo correcto es:",
            "opts": ["Declarar el conflicto de interés a tiempo y abstenerse de evaluar esa oferta.",
                     "Evaluar igual, porque confía en su objetividad.",
                     "Favorecer a otra empresa para que nadie sospeche.",
                     "Renunciar a la profesión."],
            "predict": "El código pide evitar el conflicto o darlo a conocer oportunamente.",
            "hint": "Transparencia en las adquisiciones.",
            "steps": [("Paso 1 · Identificar", "Su juicio puede verse afectado por un interés personal: hay conflicto.", ""),
                      ("Paso 2 · Actuar", "Declararlo y no participar en esa decisión.", "")],
            "ans": "a", "final": "Declarar y abstenerse.",
            "wrong": "b) el conflicto existe aunque crea ser objetiva. c) también rompe la imparcialidad. d) es desproporcionado; basta declarar y abstenerse.",
        },
    ],
    "trampas": [
        ("La ley como respuesta", "\"Cumple con la ley, así que está bien\" casi nunca es la alternativa correcta. La ley es un mínimo; si hay riesgo conocido para las personas, el deber ético va más allá."),
        ("Delegar la responsabilidad", "Las alternativas que trasladan la decisión a la autoridad, al jefe o al cliente suelen ser incorrectas: el código pide responder por lo que se firma y mantener la independencia de criterio."),
        ("Mezclar corrientes", "Consecuencias y bienestar total = utilitarismo. Deber, universalidad y dignidad = Kant. Fin, hábito y término medio = Aristóteles. Velo de ignorancia y menos aventajados = Rawls. Generaciones futuras y temor = Jonas."),
        ("Aristóteles hedonista o de mínimos", "La eudaimonía no es placer, y la ética de la virtud es de máximos y teleológica."),
        ("Bajar la calidad para cumplir", "Si no se puede mantener la seguridad con los plazos y costos impuestos, el código pide no aceptar el encargo, no sacrificar la seguridad ni la eficiencia en silencio."),
        ("Confidencialidad absoluta", "El secreto profesional cede ante un tribunal de justicia competente, y no permite ocultar riesgos para la seguridad de las personas."),
    ],
    "practica": [
        {"q": "¿Qué hace la ética aplicada?",
         "opts": ["Lleva los principios éticos a ámbitos concretos, como la ingeniería o la medicina.", "Describe las costumbres de cada país sin juzgarlas.", "Redacta las leyes que regulan las profesiones.", "Descubre normas nuevas para que la sociedad las adopte."], "ans": "a",
         "fb": ["Correcta: es la tercera tarea de la ética.", "Eso es sociología o antropología descriptiva.", "Eso es tarea del legislador.", "La ética no descubre normas."]},
        {"q": "La ética de Aristóteles se llama teleológica porque:",
         "opts": ["Juzga las acciones por su orientación al fin último, la felicidad.", "Se basa en mandatos de Dios.", "Mide el placer que produce cada acción.", "Obliga a cumplir el deber sin importar el fin."], "ans": "a",
         "fb": ["Correcta: telos significa fin.", "Es una ética racional, no teológica.", "No es hedonista.", "Eso es deontología, Kant."]},
        {"q": "Para Aristóteles, la eudaimonía es:",
         "opts": ["Una vida lograda, vivida de acuerdo con la virtud.", "El placer más intenso posible.", "La riqueza y el reconocimiento.", "El cumplimiento de las leyes de la ciudad."], "ans": "a",
         "fb": ["Correcta: felicidad como plenitud, no como sensación.", "La identifica con placer: hedonismo.", "Son medios, no el fin último.", "Las leyes ayudan, pero no son la felicidad."]},
        {"q": "Para Kant, decir que las personas tienen dignidad y no precio significa que:",
         "opts": ["No se pueden intercambiar por otra cosa ni usar solo como medio.", "Su valor depende de lo que aportan a la sociedad.", "Merecen un sueldo justo.", "Solo las personas que cumplen su deber tienen valor."], "ans": "a",
         "fb": ["Correcta: humanidad como fin en sí misma.", "Eso sería un valor de cambio, un precio.", "Es una consecuencia posible, no el significado.", "Para Kant la dignidad es de toda persona."]},
        {"q": "¿Cuál es el criterio del utilitarismo para decidir si una acción es correcta?",
         "opts": ["Que produzca la mayor felicidad para el mayor número.", "Que se haga por deber.", "Que forme buenos hábitos.", "Que la apruebe la mayoría en una votación."], "ans": "a",
         "fb": ["Correcta: consecuencias sobre el bienestar total.", "Kant.", "Aristóteles.", "Votar no es medir bienestar."]},
        {"q": "El velo de ignorancia de Rawls sirve para:",
         "opts": ["Elegir principios de justicia sin saber qué lugar ocuparás en la sociedad.", "Ocultar a los ciudadanos la información del gobierno.", "Calcular el bienestar total de la sociedad.", "Ignorar las consecuencias de una acción."], "ans": "a",
         "fb": ["Correcta: así nadie elige reglas a su favor.", "No tiene relación con el secreto de Estado.", "Ese es el cálculo utilitarista.", "No se trata de ignorar consecuencias."]},
        {"q": "¿Qué describe mejor la responsabilidad social de la empresa?",
         "opts": ["Considerar los efectos de la empresa en todos sus grupos de interés, más allá de cumplir la ley.", "Maximizar la ganancia de los accionistas y nada más.", "Hacer donaciones una vez al año.", "Cumplir estrictamente la ley laboral."], "ans": "a",
         "fb": ["Correcta: trabajadores, comunidad, medioambiente, clientes.", "Es la posición contraria.", "Una donación aislada no es una política de responsabilidad.", "Cumplir la ley es el mínimo."]},
        {"q": "Según el Informe Brundtland, el desarrollo sustentable es:",
         "opts": ["Satisfacer las necesidades actuales sin comprometer las de las generaciones futuras.", "Crecer económicamente lo más rápido posible.", "Proteger el medioambiente aunque se detenga toda actividad económica.", "Usar solo energías renovables."], "ans": "a",
         "fb": ["Correcta: es la definición clásica.", "Ignora lo social y lo ambiental.", "Ignora lo económico y lo social.", "Es una medida, no la definición."]},
        {"q": "Según el código de ética, ¿cuándo puede un ingeniero firmar un trabajo hecho por otro ingeniero?",
         "opts": ["Cuando el otro está bajo su dependencia o después de haberlo revisado y verificado.", "Siempre que el otro le dé permiso.", "Cuando el cliente lo pide.", "Nunca."], "ans": "a",
         "fb": ["Correcta: quien firma responde por el trabajo.", "El permiso no reemplaza la revisión.", "El pedido del cliente no cambia la responsabilidad.", "Sí puede, con esas condiciones."]},
        {"q": "Un tribunal de justicia competente le pide a un ingeniero información confidencial de su cliente. Según el código:",
         "opts": ["Debe entregarla, porque el secreto profesional no se opone a un tribunal competente.", "Debe negarse, porque la confidencialidad es absoluta.", "Debe pedir permiso al Colegio de Ingenieros.", "Puede publicarla también en la prensa."], "ans": "a",
         "fb": ["Correcta: es la excepción que el código reconoce.", "La confidencialidad tiene esa excepción.", "El código no exige ese trámite.", "La prensa no es un tribunal."]},
    ],
    "formulas": [
        ("Fundamentos", [
            ("Moral / ética", "Normas vividas / reflexión que las aclara, fundamenta y aplica", "Pregunta por tareas o definiciones"),
            ("Mínimos / máximos", "Justicia exigible a todos / ideales de felicidad que se proponen", "Pluralismo, ética de la virtud"),
            ("Relativismo", "Lo bueno depende solo de cada cultura", "Impide criticar y hablar de progreso moral"),
        ]),
        ("Teorías", [
            ("Aristóteles", "Teleológica: fin último eudaimonía; virtud como término medio por hábito; prudencia", "Fin, felicidad, carácter, hábito"),
            ("Kant", "Deontológica: deber, universalidad, persona como fin, dignidad, autonomía", "Deber, ley moral, nunca solo como medio"),
            ("Utilitarismo", "Consecuencialista: mayor felicidad para el mayor número", "Bienestar total, resultados"),
            ("Rawls", "Velo de ignorancia; libertades iguales; desigualdad solo si beneficia a los menos aventajados", "Justicia, menos aventajados"),
            ("Jonas", "Responsabilidad hacia generaciones futuras; heurística del temor", "Tecnología, efectos irreversibles"),
        ]),
        ("Código del Colegio de Ingenieros", [
            ("Seguridad primero", "Informar riesgos; la seguridad y el bienestar público limitan el interés del cliente", "Caso con riesgo para terceros"),
            ("Competencia", "Trabajar solo en lo que se domina; no aceptar lo que no se puede hacer bien", "Encargo fuera de la especialidad o imposible"),
            ("Veracidad y conflicto de interés", "Informes objetivos; declarar intereses personales", "Ocultar datos, parientes, licitaciones"),
            ("Confidencialidad", "Lealtad con el mandante; secreto profesional salvo ante tribunal", "Preguntas \"INCORRECTO afirmar\""),
            ("Colegas", "Firmar solo lo revisado o propio; reconocer autoría; denunciar faltas", "Firmas, plagio, críticas"),
        ]),
    ],
}
