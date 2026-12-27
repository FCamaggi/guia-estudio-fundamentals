# Guía de estudio Fundamentals (ET1)

## Specs

- S1 (usuario, literal, 2026-12-14): "preparar estudio funamentals, algo similar a lo que hice con electro (buscar en github estudio examen)"
- S2 (usuario, literal, 2026-12-15): "Sí, créalos" (crear el repo de material y el de la guía, como los de electro)
- S4 (usuario, literal, 2026-12-15): "El estudio creo que lo voy a comenzar en enero, por ahora solo prepearaciones, como desarrollar la guia o rellenar con contenidos el github"
- S5 (usuario, literal, 2026-12-27): "Parte con M2"
- S6 (usuario, literal, 2026-12-27): "Sigue con M1"
- S7 (usuario, literal, 2026-12-27): "Sigue con M3"
- S8 (usuario, literal, 2026-12-27): "no estoy seguro de que este completa realmente, se habla de un diagnostico y no lo veo" y "ademas quiero agregar mas control de continuidad, quiero agregar que se guarde mi progreso"
- S9 (usuario, literal, 2026-12-27): "Sí, sincronizar" (celular y computador) y "Sí, apruebo todo" (orden: sincronización, diagnóstico, registro de errores, hoy toca, ensayo del sábado; tabla `fundamentals_progress` con RLS y clave pública en la guía)
- S3 (supuesto): 13 ramos agrupados en 11 unidades (Cálculo I, II y III juntos), más 6 simulacros (2 por módulo).

## Tareas

| ID | Tarea | Estado |
|---|---|---|
| T1 | Estructura base copiada de la guía FIS1533 | hecho |
| T2 | Confirmar temario e indicadores en SIDING | hecho (material-fundamentals/temario/indicadores.md) |
| T3 | Banco de preguntas por ramo desde las guías oficiales (repo privado `fundamentals-privado`) | en curso, 4 preguntas de muestra |
| T4 | Adaptar `scripts/check_unit.py` al nuevo contrato | pendiente |
| T5 | Unidades U1 a U11 (M2 antes del 27 dic, M1 y M3 antes del 3 ene) | hecho el 27 dic: M2 (U5 a U8), M1 (U1 a U4) y M3 (U9 a U11) |
| T6 | Simulacros S1 a S6 (antes del 3 ene) | hecho el 27 dic: 220 preguntas propias con solución (scripts/gen_sim.py, js/11-examen.js); simulacro oficial de 110 con las guías 1'2026 y 2'2025 en el repo privado |
| T7 | Página para estudiar con IA, portada R01 y claves de almacenamiento propias | hecho el 27 dic (5a42858, 639e77c, aa36520) |
| T8 | S8: diagnóstico, registro de errores, "Hoy toca" y ensayo del sábado | hecho y probado en navegador, sin commit |
| T9 | S9: sincronización con Supabase `centro-personal` | hecho, sin commit. Migración `fundamentals_progress` aplicada el 27 dic; RLS probado (dueño sí; anónimo, otro usuario y conector no). Revisión independiente: 11 defectos, corregidos y cubiertos por `scripts/sync_check.cjs`. Falta la prueba con la cuenta real |
