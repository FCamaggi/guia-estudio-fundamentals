#!/usr/bin/env python3
"""Render a unit fragment (unidades/uNN-slug.html) from its data file (unidades/src/uNN.py).

The data file defines a dict UNIT with: id, num, title, weight, file, mapa, teoria, ejemplos,
trampas, practica, formulas, and optionally module (1, 2 or 3; default 2) and formulas_head
(three column titles for the formula card). Text fields are HTML (MathJax with $...$). Contract: SPEC-PEDAGOGICO.md.

    python3 scripts/gen_unit.py unidades/src/u05.py
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
LETTERS = "abcd"
DIFF = {1: "dificultad 1/3", 2: "dificultad 2/3", 3: "dificultad 3/3"}
# Minutes per question in each module (SPEC-PEDAGOGICO.md, section 2).
PACE = {1: 5, 2: 4.3, 3: 3.6}


def num_es(x: float) -> str:
    return f"{x:g}".replace(".", ",")


def load(path: Path) -> dict:
    spec = importlib.util.spec_from_file_location(path.stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.UNIT


def opts_list(opts: list[str]) -> str:
    items = "".join(f"<li><b>{LETTERS[i]})</b> {o}</li>" for i, o in enumerate(opts))
    return f'<ol class="alts">{items}</ol>'


def mapa(u: dict) -> str:
    m = u["mapa"]
    uid = u["id"]
    goals = "".join(f"<li>{g}</li>" for g in m["goals"])
    exam = "".join(f"<li>{e}</li>" for e in m["exam"])
    extra = m.get("extra", "")
    return f"""
<section class="sec" id="{uid}-mapa" data-block="mapa" data-title="Mapa de la unidad">
  <h2>Mapa de la unidad</h2>
  <div class="key"><b>Idea central.</b> {m['key']}</div>
  <div class="goals"><div class="goals-t">Al terminar deberías poder</div><ul>{goals}</ul></div>
  <div class="exam-map"><h3>Qué pregunta el examen</h3><ul>{exam}</ul></div>
  {extra}
</section>"""


def teoria(u: dict) -> str:
    out = []
    for i, t in enumerate(u["teoria"], 1):
        hb = f'<p class="hb"><b>FE Handbook 10.1:</b> {t["hb"]}</p>' if t.get("hb") else ""
        out.append(f"""
<section class="sec" id="{u['id']}-t{i}" data-block="teoria" data-title="{t['title']}">
  <h2>{t['title']}</h2>
  {t['body']}
  {hb}
</section>""")
    return "".join(out)


def eq(label: str, tex: str, note: str = "") -> str:
    """Helper for data files: a highlighted formula box."""
    n = f'<div class="note">{note}</div>' if note else ""
    return f'<div class="eq key"><div class="lbl">{label}</div>$${tex}$${n}</div>'


def ejemplos(u: dict) -> str:
    uid = u["id"]
    out = [f'\n<section class="sec" id="{uid}-ejemplos" data-block="ejemplos" data-title="Preguntas resueltas">\n  <h2>Preguntas resueltas</h2>',
           f'  <p>{u.get("ejemplos_intro", "Preguntas propias con el mismo formato y nivel que las del examen. Intenta cada una con cronómetro antes de abrir los pasos.")}</p>']
    for i, e in enumerate(u["ejemplos"], 1):
        steps = []
        for title, do, why in e["steps"]:
            why_p = f'<p><b>Por qué:</b> {why}</p>' if why else ""
            steps.append(f'<li><span class="rl">{title}</span><p class="do"><b>Qué hago:</b> {do}</p>{why_p}</li>')
        wrong = e.get("wrong", "")
        wrong_li = f'<li class="check"><b>Las otras alternativas:</b> {wrong}</li>' if wrong else ""
        src = f'<span class="src">{e["src"]}</span>' if e.get("src") else ""
        out.append(f"""
  <div class="prob" id="{uid}-e{i}" data-kind="ejemplo" data-diff="{e['diff']}">
    <div class="prob-head"><span class="tag">Pregunta {i}</span><span class="ptitle">{e['title']}</span><span class="diff">{DIFF[e['diff']]}</span>{src}</div>
    <p class="stmt">{e['stmt']}</p>
    {opts_list(e['opts'])}
    <div class="predict"><b>Antes de calcular:</b> {e['predict']}</div>
    <ol class="reveal">
      <li class="hint">{e['hint']}</li>
      {''.join(steps)}
      <li class="final">Respuesta: <b>{e['ans']})</b> {e['final']}</li>
      {wrong_li}
    </ol>
    <div class="ctrl"></div>
  </div>""")
    out.append("</section>")
    return "\n".join(out)


def trampas(u: dict) -> str:
    items = "".join(f'<div class="trap"><b>{t}.</b> {d}</div>' for t, d in u["trampas"])
    return f"""
<section class="sec" id="{u['id']}-errores" data-block="errores" data-title="Trampas típicas">
  <h2>Trampas típicas</h2>
  {items}
</section>"""


def practica(u: dict) -> str:
    uid = u["id"]
    qs = u["practica"]
    mod = u.get("module", 2)
    pace = PACE[mod]
    minutes = round(len(qs) * pace)
    rows = []
    for i, q in enumerate(qs, 1):
        btns = "".join(f'<button type="button" data-o="{LETTERS[j]}"><b>{LETTERS[j]})</b> {o}</button>' for j, o in enumerate(q["opts"]))
        fbs = "".join(f'<p class="fb" data-o="{LETTERS[j]}">{f}</p>' for j, f in enumerate(q["fb"]))
        rows.append(f"""    <div class="q" data-correct="{q['ans']}">
      <p class="qt">{i}. {q['q']}</p>
      <div class="opts">{btns}</div>
      {fbs}
    </div>""")
    body = "\n".join(rows)
    return f"""
<section class="sec" id="{uid}-practica" data-block="practica" data-title="Práctica cronometrada">
  <h2>Práctica cronometrada</h2>
  <p>{len(qs)} preguntas en {minutes} minutos, el ritmo del módulo {mod} ({num_es(pace)} minutos por pregunta). Usa solo la Casio fx-82MS y el FE Handbook. Inicia el reloj, responde todo y recién después mira la corrección de cada una.</p>
  <div class="simulacro" id="{uid}-crono" data-minutes="{minutes}" data-total="{len(qs)}">
    <div class="sim-bar"><div><span class="eb-lbl">Tiempo</span> <span class="sim-time"></span></div>
      <div class="eb-btns"><button type="button" class="sim-start primary">Iniciar</button><button type="button" class="sim-reset">Reiniciar</button></div></div>
  </div>
  <div class="quiz" id="{uid}-quiz-1">
{body}
  </div>
</section>"""


def registro(u: dict) -> str:
    return f"""
<section class="sec" id="{u['id']}-registro" data-block="registro" data-title="Registro de errores">
  <h2>Registro de errores</h2>
  <p>Cada pregunta que falles (aquí, en la guía oficial o en un simulacro) va a una tabla en tu cuaderno con estas columnas. Repásala el día antes del módulo {u.get("module", 2)}.</p>
  <div class="formulas"><table><thead><tr><th>Columna</th><th>Qué anotar</th><th>Ejemplo</th></tr></thead>
  <tbody class="fam"><tr class="fam-head"><th colspan="3" scope="colgroup">Tabla de errores</th></tr>
   <tr><td>Fuente</td><td>Dónde estaba la pregunta</td><td>{u['registro_ej'][0]}</td></tr>
   <tr><td>Tema</td><td>Sección de esta unidad</td><td>{u['registro_ej'][1]}</td></tr>
   <tr><td>Causa</td><td>Concepto, cálculo, lectura del enunciado o tiempo</td><td>{u['registro_ej'][2]}</td></tr>
   <tr><td>Regla</td><td>La frase que te evita repetirlo</td><td>{u['registro_ej'][3]}</td></tr></tbody></table></div>
</section>"""


def formulas(u: dict) -> str:
    fams = []
    for name, rows in u["formulas"]:
        trs = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
        fams.append(f'<tbody class="fam"><tr class="fam-head"><th colspan="3" scope="colgroup">{name}</th></tr>{trs}</tbody>')
    head = "".join(f"<th>{h}</th>" for h in u.get("formulas_head", ["Fórmula", "Significado", "Válida si"]))
    return f"""
<section class="sec" id="{u['id']}-formulas" data-block="formulas" data-title="Tarjeta de fórmulas">
  <h2>Tarjeta de fórmulas</h2>
  <div class="formulas"><table><thead><tr>{head}</tr></thead>
  {''.join(fams)}</table></div>
</section>"""


def render(u: dict) -> str:
    for e in u["ejemplos"]:
        assert e["ans"] in LETTERS[: len(e["opts"])], e["title"]
    for q in u["practica"]:
        assert q["ans"] in LETTERS[: len(q["opts"])] and len(q["fb"]) == len(q["opts"]), q["q"][:40]
    head = (f'<!-- Generado por scripts/gen_unit.py desde unidades/src/{u["id"]}.py. Editar el .py, no este archivo. -->\n'
            f'<section class="unit" id="{u["id"]}" data-num="{u["num"]}" data-title="{u["title"]}">\n'
            f'  <header class="unit-head"><span class="unit-num">{u["num"]}</span><h1>{u["title"]}</h1>'
            f'<span class="unit-weight">{u["weight"]}</span></header>')
    parts = [head, mapa(u), teoria(u), ejemplos(u), trampas(u), practica(u), registro(u), formulas(u), "</section>\n"]
    return "\n".join(parts)


def main() -> int:
    src = Path(sys.argv[1]).resolve()
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    u = load(src)
    out = BASE / "unidades" / u["file"]
    out.write_text(render(u), encoding="utf-8")
    print(out.relative_to(BASE), f"{len(u['ejemplos'])} resueltas, {len(u['practica'])} de práctica")
    return 0


if __name__ == "__main__":
    sys.exit(main())
