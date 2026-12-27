#!/usr/bin/env python3
"""Render the week-1 diagnostic (unidades/d01-diagnostico.html) from unidades/src/d01.py.

One page with three independent parts (M1, M2, M3), each with its own timer and grading, so it can
be taken over several study blocks. Question markup comes from gen_sim.py; js/11-examen.js grades it.

    python3 scripts/gen_diag.py unidades/src/d01.py
"""
from __future__ import annotations

import sys
from pathlib import Path

from gen_sim import BASE, LETTERS, MODULES, hm, load, question


def render_part(p: dict) -> str:
    pid, mod = p["id"], MODULES[p["module"]]
    total = sum(len(r["questions"]) for r in p["ramos"])
    blocks, n = [], 0
    for r in p["ramos"]:
        assert len(r["questions"]) == 5, r["name"]
        blocks.append(f'  <h3>{r["name"]}</h3>')
        for q in r["questions"]:
            assert len(set(q["opts"])) == 4 and q["ans"] in LETTERS, q["q"][:50]
            n += 1
            blocks.append(question(pid, n, r["name"], r["unit"], q))
    body = "\n".join(blocks)
    return f"""
<section class="sec" id="{pid}" data-title="Parte {mod['name']}">
  <h2>Parte {mod['name']}</h2>
  <p>{total} preguntas en {hm(p['minutes'])}.</p>
  <div class="simulacro" id="{pid}-crono" data-minutes="{p['minutes']}" data-total="{total}">
    <div class="sim-bar"><div><span class="eb-lbl">Tiempo</span> <span class="sim-time"></span></div><div class="eb-btns"><button type="button" class="sim-start primary">Iniciar</button><button type="button" class="sim-reset">Reiniciar</button></div><div class="eb-score"><span class="ex-count"></span></div></div>
  <div class="examen" id="{pid}-ex" data-kind="diagnostico" data-sim="{pid}" data-module="{p['module']}" data-n="{total}">
{body}
  <div class="ex-bar"><button type="button" class="ex-grade primary">Corregir</button><button type="button" class="ex-clear">Borrar respuestas</button></div>
  <div class="ex-result" aria-live="polite"></div>
  </div>
  </div>
</section>"""


def render(s: dict) -> str:
    sid = s["id"]
    total = sum(len(r["questions"]) for p in s["parts"] for r in p["ramos"])
    head = (f'<!-- Generado por scripts/gen_diag.py desde unidades/src/{sid}.py. Editar el .py, no este archivo. -->\n'
            f'<section class="unit" id="{sid}" data-num="{s["num"]}" data-title="{s["title"]}">\n'
            f'  <header class="unit-head"><span class="unit-num">{s["num"]}</span><h1>{s["title"]}</h1>'
            f'<span class="unit-weight">{total} preguntas · 5 por ramo · 3 partes</span></header>')
    intro = f"""
<section class="sec" id="{sid}-instr" data-title="Cómo rendirlo">
  <h2>Cómo rendirlo</h2>
  <div class="key"><b>Para qué sirve.</b> Mide con qué llegas a cada ramo antes de estudiar, para decidir dónde poner más tiempo en las semanas 2 a 6. No es una nota: equivocarse aquí es información.</div>
  <ul>
    <li>Son tres partes independientes. Rinde una por bloque, sin repasar antes, solo con la Casio y el FE Handbook.</li>
    <li>Si no sabes una, déjala en blanco. En el examen real conviene marcar algo siempre; aquí acertar por azar esconde lo que falta.</li>
    <li>Pulsa <b>Corregir</b> al final de cada parte. Lo que falles queda anotado en tu <a href="#e01">registro de errores</a>.</li>
  </ul>
</section>"""
    result = f"""
<section class="sec" id="{sid}-resultado" data-title="Resultado y orden sugerido">
  <h2>Resultado y orden sugerido</h2>
  <div class="diag-result" aria-live="polite"></div>
</section>
</section>
"""
    return "\n".join([head, intro, *[render_part(p) for p in s["parts"]], result])


def main() -> int:
    s = load(Path(sys.argv[1]).resolve())
    out = BASE / "unidades" / s["file"]
    out.write_text(render(s), encoding="utf-8")
    print(out.relative_to(BASE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
