# Guía de estudio · Examen de Competencias Fundamentales (ET1), Ingeniería UC

Guía interactiva para preparar el Fundamentals (rendición 2027-1: 25 y 26 de febrero de 2027). Misma base técnica que la guía del examen de FIS1533: una unidad por ramo con teoría corta, tarjeta de fórmulas, banco de preguntas de alternativas con solución y quiz, más simulacros cronometrados por módulo.

**Material (guías, pruebas y apuntes):** repositorio `material-fundamentals`.

- `unidades/manifest.json`: orden de unidades (R01, U1 a U11 por ramo, S1 a S6 simulacros por módulo).
- `PLAN.md`: plan semana a semana hasta el examen.
- `SPEC-PEDAGOGICO.md`: qué debe tener cada unidad y cómo se verifica.

## Construir

```sh
python3 scripts/build_figures.py        # figuras SVG desde figuras/src/
python3 scripts/build.py                # index.html y dist/guia-examen.html
```

Estado (27 dic 2026): las 11 unidades están listas: M1 (Cálculo I, II y III, Ecuaciones Diferenciales, Álgebra Lineal, Probabilidades y Estadística), M2 (Química, Dinámica, Termodinámica, Electricidad y Magnetismo) y M3 (Economía, Computación, Ética). Faltan los simulacros.

## Escribir o editar una unidad

Cada unidad se escribe como datos en `unidades/src/uNN.py` (teoría, preguntas resueltas, trampas, práctica y fórmulas) y se genera con:

```sh
python3 scripts/gen_unit.py unidades/src/u05.py   # escribe unidades/u05-quimica.html
# "module": 1, 2 o 3 en el .py fija el ritmo de la práctica (5, 4,3 o 3,6 min por pregunta)
# "formulas_head" (opcional) cambia los títulos de la tarjeta de fórmulas, como en Ética
python3 scripts/build.py
```

Las preguntas son propias, con el formato y nivel del examen. Las preguntas oficiales para practicar se citan por guía y número (por ejemplo, Guía 1'2027 P28) y están en el repositorio privado.
