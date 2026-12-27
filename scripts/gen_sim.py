#!/usr/bin/env python3
"""Render a mock exam fragment (unidades/sNN-slug.html) from its data file (unidades/src/sNN.py).

The data file defines a dict SIM with: id, num, title, file, module (1, 2 or 3), intro (HTML) and
ramos: a list of dicts {name, unit, questions}. Each question is a dict with
q (statement, HTML), opts (4 options), ans ("a" to "d"), sol (worked solution, HTML) and optionally
sec (id of the unit section to review, for example "u06-t2"). Text fields use MathJax with $...$.
Contract: SPEC-PEDAGOGICO.md, section 3. Runtime: js/11-examen.js (answers, grading) and
js/06-simulacro.js (timer).

    python3 scripts/gen_sim.py unidades/src/s03.py
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
LETTERS = "abcd"
# Real exam (CLAUDE.md): questions, minutes and the reference target per module (PLAN.md).
MODULES = {
    1: {"name": "M1 Matemáticas", "n": 30, "minutes": 150, "meta": 18, "when": "jueves 25 de febrero, 09:10"},
    2: {"name": "M2 Ciencias", "n": 48, "minutes": 210, "meta": 24, "when": "viernes 26 de febrero, 09:10"},
    3: {"name": "M3 Ingeniería", "n": 32, "minutes": 115, "meta": 26, "when": "jueves 25 de febrero, 12:10"},
}


def load(path: Path) -> dict:
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.SIM


def hm(minutes: int) -> str:
    h, m = divmod(minutes, 60)
    return f"{h} h {m} min" if m else f"{h} h"


def question(sid: str, n: int, ramo: str, unit: str, q: dict) -> str:
    btns = "".join(f'<button type="button" data-o="{LETTERS[j]}">{o}</button>' for j, o in enumerate(q["opts"]))
    sec = q.get("sec", unit + "-mapa")
    return f"""    <div class="q exq" id="{sid}-q{n}" data-correct="{q['ans']}" data-ramo="{ramo}" data-sec="{sec}">
      <p class="qt">{n}. {q['q']}</p>
      <div class="opts">{btns}</div>
      <div class="ex-sol"><p class="ex-ans">Respuesta: <b>{q['ans']})</b></p>{q['sol']}<p class="ex-rev">Repasar: <a href="#{sec}">{unit.upper()}, sección de la guía</a></p></div>
    </div>"""


def render(s: dict) -> str:
    sid, mod = s["id"], MODULES[s["module"]]
    total = sum(len(r["questions"]) for r in s["ramos"])
    assert total == mod["n"], f"{sid}: {total} preguntas, el módulo tiene {mod['n']}"
    for r in s["ramos"]:
        assert len(r["questions"]) == r["count"], f"{sid} {r['name']}: {len(r['questions'])} de {r['count']}"
        for q in r["questions"]:
            assert len(q["opts"]) == 4 and q["ans"] in LETTERS, q["q"][:50]
            assert len(set(q["opts"])) == 4, "alternativas repetidas: " + q["q"][:50]
    keys = [q["ans"] for r in s["ramos"] for q in r["questions"]]
    dist = ", ".join(f"{k}) {keys.count(k)}" for k in LETTERS)
    rows = "".join(f"<tr><td>{r['name']}</td><td>{r['count']}</td><td>{r['temas']}</td></tr>" for r in s["ramos"])
    head = (f'<!-- Generado por scripts/gen_sim.py desde unidades/src/{sid}.py. Editar el .py, no este archivo. -->\n'
            f'<section class="unit" id="{sid}" data-num="{s["num"]}" data-title="{s["title"]}">\n'
            f'  <header class="unit-head"><span class="unit-num">{s["num"]}</span><h1>{s["title"]}</h1>'
            f'<span class="unit-weight">{mod["n"]} preguntas · {hm(mod["minutes"])}</span></header>')
    instr = f"""
  <section class="sec" id="{sid}-instr" data-title="Instrucciones">
  <h2>Instrucciones</h2>
  <div class="key"><b>Cómo rendirlo.</b> {mod['n']} preguntas en {hm(mod['minutes'])}, igual que el {mod['name']} real ({mod['when']}). Ten a mano solo la Casio fx-82MS, el FE Handbook 10.1, lápiz y hojas en blanco. Pulsa Iniciar, responde en orden y no abras nada más. Las incorrectas no descuentan, así que no dejes ninguna en blanco: antes de que se acabe el tiempo, marca algo en todas.</div>
  {s['intro']}
  <div class="formulas"><table><thead><tr><th>Ramo</th><th>Preguntas</th><th>Temas</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p>Al terminar, pulsa <b>Corregir</b> al final de la página. Verás tu puntaje, el desglose por ramo, la solución de cada pregunta con el enlace a la sección de la guía que conviene repasar y tu total estimado de los tres módulos contra los 66 de 110 que se necesitan para aprobar. Las preguntas son propias, escritas con el mismo formato y temario que las guías oficiales.</p>
  </section>"""
    parts = [head, f'  <div class="simulacro" id="{sid}-crono" data-minutes="{mod["minutes"]}" data-total="{mod["n"]}">',
             '    <div class="sim-bar"><div><span class="eb-lbl">Tiempo</span> <span class="sim-time"></span></div>'
             '<div class="eb-btns"><button type="button" class="sim-start primary">Iniciar</button><button type="button" class="sim-reset">Reiniciar</button></div>'
             '<div class="eb-score"><span class="ex-count"></span></div></div>',
             f'  <div class="examen" id="{sid}-ex" data-sim="{sid}" data-module="{s["module"]}" data-n="{mod["n"]}" data-meta="{mod["meta"]}">',
             instr]
    n = 0
    for i, r in enumerate(s["ramos"], 1):
        qs = []
        for q in r["questions"]:
            n += 1
            qs.append(question(sid, n, r["name"], r["unit"], q))
        first = n - len(r["questions"]) + 1
        parts.append(f"""
  <section class="sec" id="{sid}-r{i}" data-title="{r['name']} ({first} a {n})">
  <h2>{r['name']} · preguntas {first} a {n}</h2>
{chr(10).join(qs)}
  </section>""")
    parts.append(f"""
  <section class="sec" id="{sid}-correccion" data-title="Corrección">
  <h2>Corrección</h2>
  <p>Corrige cuando se acabe el tiempo o cuando termines. Después de corregir ya no puedes cambiar respuestas; con <b>Borrar respuestas</b> lo puedes volver a rendir, pero el resultado guardado es el de la primera corrección.</p>
  <div class="ex-bar"><button type="button" class="ex-grade primary">Corregir</button><button type="button" class="ex-clear">Borrar respuestas</button></div>
  <div class="ex-result" aria-live="polite"></div>
  <details class="ex-key"><summary>Pauta rápida (solo letras)</summary><p class="ex-keys">{' · '.join(f'{k+1} {a}' for k, a in enumerate(keys))}</p><p class="muted">Distribución de respuestas: {dist}.</p></details>
  </section>""")
    parts += ["  </div>", "  </div>", "</section>\n"]
    return "\n".join(parts)


def main() -> int:
    src = Path(sys.argv[1]).resolve()
    s = load(src)
    out = BASE / "unidades" / s["file"]
    out.write_text(render(s), encoding="utf-8")
    print(out.relative_to(BASE), sum(len(r["questions"]) for r in s["ramos"]), "preguntas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
