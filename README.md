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

Estado: estructura base copiada de la guía de FIS1533; todavía sin unidades escritas.
