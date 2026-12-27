# guia-estudio-fundamentals

Examen de Competencias Fundamentales (ET1), Ingeniería UC. Rendición 2027-1 presencial el 25 y 26 de febrero de 2027 (SIDING). 110 preguntas de alternativas en 3 módulos: M1 Matemáticas (30 preguntas, 2 h 30 min, jue 25 09:10), M3 Ingeniería (32, 1 h 55 min, jue 25 12:10), M2 Ciencias (48, 3 h 30 min, vie 26 09:10). Aprobación con 66 de 110, distinción con 83; las incorrectas no descuentan. En la sala se entregan una Casio fx-82MS o fx-82TL y el FE Supplied-reference Handbook 10.1, así que las soluciones se calculan con esa calculadora y citan la sección del Handbook cuando hay fórmula. Programación es en Python e incluye hojas de cálculo. Ética (8 preguntas) entra hasta 2027. Temario por indicador: material-fundamentals/temario/indicadores.md (fuente SIDING > Pregrado > Ciclo 1 > Examen Competencias Fundamentales C2013, revisado 15 dic 2026). El FE Handbook y el material oficial de SIDING no se copian a este repo (es público). Prioridad de estudio: M2 > M1 > M3 (M2 es el módulo que más se reprueba).

## Leer primero

1. `odd/tasks/guia-examen.md`: specs del usuario, tareas y log.
2. `SPEC-PEDAGOGICO.md`: contrato de cada unidad.
3. `PLAN.md`: plan de estudio semana a semana.
4. `mapa/banco-preguntas.md` y `mapa/mapa-fuentes.md`: qué pregunta el examen y de dónde sale cada tema.

## Base técnica

Copiada de `guia-estudio-examen-fis1533`: `js/00-guide.js` monta una unidad a la vez, `scripts/build.py` arma `index.html` y `dist/guia-examen.html`, `scripts/svg_primitives.py` genera figuras. `scripts/gen_unit.py` genera cada unidad desde `unidades/src/uNN.py` y `scripts/gen_sim.py` cada simulacro desde `unidades/src/sNN.py` (editar el .py, no el .html). `scripts/check_unit.py` todavía valida la estructura de la guía de FIS1533 y hay que adaptarlo a `SPEC-PEDAGOGICO.md`.

## Reglas

- El material fuente vive en `material-fundamentals` y es solo lectura.
- Contenido en español neutro; identificadores y código en inglés.
- Cada respuesta de una pregunta del banco se verifica de forma independiente antes de marcar la unidad.
- Commits solo con confirmación del usuario.
