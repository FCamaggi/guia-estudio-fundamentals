# Guía de estudio · Examen de Competencias Fundamentales (ET1), Ingeniería UC

Guía interactiva para preparar el Fundamentals (rendición 2027-1: 25 y 26 de febrero de 2027). Misma base técnica que la guía del examen de FIS1533: una unidad por ramo con teoría corta, tarjeta de fórmulas, banco de preguntas de alternativas con solución y quiz, más simulacros cronometrados por módulo.

**Material (guías, pruebas y apuntes):** repositorio `material-fundamentals`.

- `unidades/manifest.json`: orden de unidades (R01, U1 a U11 por ramo, S1 a S6 simulacros por módulo, D01 diagnóstico, E01 registro de errores, E02 ensayo del sábado, A01 prompts para estudiar con Gemini u OpenRouter).
- `PLAN.md`: plan semana a semana hasta el examen.
- `SPEC-PEDAGOGICO.md`: qué debe tener cada unidad y cómo se verifica.

## Construir

```sh
python3 scripts/build_figures.py        # figuras SVG desde figuras/src/
python3 scripts/build.py                # index.html y dist/guia-examen.html
```

Estado (27 dic 2026): el mapa del examen (R01) y las 11 unidades están listos: M1 (Cálculo I, II y III, Ecuaciones Diferenciales, Álgebra Lineal, Probabilidades y Estadística), M2 (Química, Dinámica, Termodinámica, Electricidad y Magnetismo) y M3 (Economía, Computación, Ética). Los 6 simulacros también: S1 y S2 de M1 (30 preguntas, 2 h 30 min), S3 y S4 de M2 (48, 3 h 30 min) y S5 y S6 de M3 (32, 1 h 55 min), con reloj, corrección al final, solución de cada pregunta y total estimado de los tres módulos contra 66 de 110.

## Avance y sincronización

- `js/14-plan.js`: los 35 bloques del plan que muestra "Hoy toca" en la portada. Si cambia el calendario, se edita ahí.
- `js/13-errores.js`: registro de errores; cada pregunta fallada se guarda por su id.
- `js/15-ensayo.js`: arma el ensayo del sábado con los errores por repasar y la práctica de los ramos ya estudiados.
- `js/16-sync.js`: copia el avance a la tabla `fundamentals_progress` de Supabase cuando hay sesión. Sin sesión, todo queda en el navegador. En el código solo va la clave pública del proyecto; la privacidad depende de las reglas RLS de la tabla. Se prueba con `node scripts/sync_check.cjs`.

El diagnóstico se edita en `unidades/src/d01.py` y se genera con `python3 scripts/gen_diag.py unidades/src/d01.py`.

## Escribir o editar una unidad

Cada unidad se escribe como datos en `unidades/src/uNN.py` (teoría, preguntas resueltas, trampas, práctica y fórmulas) y se genera con:

```sh
python3 scripts/gen_unit.py unidades/src/u05.py   # escribe unidades/u05-quimica.html
# "module": 1, 2 o 3 en el .py fija el ritmo de la práctica (5, 4,3 o 3,6 min por pregunta)
# "formulas_head" (opcional) cambia los títulos de la tarjeta de fórmulas, como en Ética
python3 scripts/build.py
```

## Escribir o editar un simulacro

Cada simulacro es `unidades/src/sNN.py` (ramos con sus preguntas: enunciado, 4 alternativas, letra correcta, solución y sección de la unidad para repasar) y se genera con:

```sh
python3 scripts/gen_sim.py unidades/src/s03.py   # escribe unidades/s03-simulacro-m2-1.html
python3 scripts/build.py
```

`gen_sim.py` revisa que el total y el reparto por ramo sean los del módulo real. `js/11-examen.js` corrige: marcar una alternativa no muestra nada hasta pulsar Corregir, y la primera corrección de cada simulacro queda guardada en el navegador para el total de los tres módulos.

Las preguntas son propias, con el formato y nivel del examen. Las preguntas oficiales para practicar se citan por guía y número (por ejemplo, Guía 1'2027 P28) y están en el repositorio privado.
