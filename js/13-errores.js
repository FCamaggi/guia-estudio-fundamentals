/* ---------- Error log ----------
   Every wrong answer (unit practice, diagnostic, mock exams, Saturday review) is stored by question
   id; the student adds cause and rule. Question text is read from the unit <template>s, so only
   the answer and the notes are saved.
   <div class="err-log" data-unit="u05"> lists one course; without data-unit it lists all of them.
   Store: { questionId: { p: picked option or "", at: ms, n: times failed, c: cause, r: rule, ok: reviewed } } */
(function () {
  "use strict";
  var KEY = "fundamentals-errores";
  var CAUSES = ["Concepto", "Cálculo", "Lectura del enunciado", "Tiempo", "No la sabía"];

  function load() { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* blocked */ } }

  function find(qid) {
    var uid = window.Guide.unitOf(qid);
    var tpl = uid && document.getElementById("tpl-" + uid);
    var q = tpl && tpl.content.getElementById(qid);
    if (!q) return null;
    var ramo = q.hasAttribute("data-sec") ? q.getAttribute("data-sec").split("-")[0] : uid;
    return { q: q, source: uid, ramo: ramo };
  }
  function unit(uid) { return window.Guide.data.units.filter(function (u) { return u.id === uid; })[0]; }

  function record(qid, pick, correct) {
    var s = load(), e = s[qid];
    if (correct) {
      if (!e || e.ok) return;
      e.ok = true;
    } else {
      e = s[qid] = e || { n: 0, c: "", r: "" };
      e.p = pick || ""; e.at = Date.now(); e.n++; e.ok = false;
    }
    save(s);
    renderAll();
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }
  function optionHtml(q, letter) {
    var b = /^[a-e]$/.test(letter) && q.querySelector('.opts button[data-o="' + letter + '"]');
    return b ? (b.querySelector("b") ? "" : "<b>" + letter + ")</b> ") + b.innerHTML : "en blanco";
  }

  function card(qid, e, f) {
    var d = el("details", "err" + (e.ok ? " err-ok" : ""));
    var sum = el("summary");
    sum.appendChild(el("span", "err-src", unit(f.source).num + " · " + unit(f.ramo).title));
    sum.appendChild(el("span", "err-state", e.ok ? "Repasada" : e.c || "Sin causa"));
    d.appendChild(sum);
    var body = el("div", "err-body");
    body.innerHTML = f.q.querySelector(".qt").outerHTML +
      "<p>Marcaste: " + optionHtml(f.q, e.p) + "</p><p>Correcta: " + optionHtml(f.q, f.q.getAttribute("data-correct")) + "</p>";
    var form = el("div", "err-form");
    var lc = el("label", null, "Causa "), sel = el("select");
    [""].concat(CAUSES).forEach(function (c) {
      var o = el("option", null, c || "Elegir…"); o.value = c; sel.appendChild(o);
    });
    sel.value = e.c;
    lc.appendChild(sel);
    var lr = el("label", null, "Regla para no repetirlo "), inp = el("input");
    inp.type = "text"; inp.value = e.r;
    lr.appendChild(inp);
    function update(k, v) { var s = load(); if (s[qid]) { s[qid][k] = v; save(s); } }
    sel.addEventListener("change", function () { update("c", sel.value); if (!e.ok) sum.lastChild.textContent = sel.value || "Sin causa"; });
    inp.addEventListener("input", function () { update("r", inp.value.trim()); });
    var acts = el("div", "err-acts");
    var bOk = el("button", null, e.ok ? "Volver a pendientes" : "Marcar como repasada");
    bOk.type = "button";
    bOk.addEventListener("click", function () { update("ok", !e.ok); renderAll(); });
    var a = el("a", null, "Ver la pregunta con su solución");
    a.href = "#" + qid;
    acts.appendChild(bOk); acts.appendChild(a);
    form.appendChild(lc); form.appendChild(lr);
    body.appendChild(form); body.appendChild(acts);
    d.appendChild(body);
    d.addEventListener("toggle", function () { if (d.open) window.Guide.typeset([body]); });
    return d;
  }

  function render(box) {
    var only = box.getAttribute("data-unit"), s = load();
    var items = Object.keys(s).map(function (id) { return { id: id, e: s[id], f: find(id) }; })
      .filter(function (x) { return x.f && (!only || x.f.ramo === only); })
      .sort(function (a, b) { return (a.e.ok ? 1 : 0) - (b.e.ok ? 1 : 0) || b.e.at - a.e.at; });
    var open = items.filter(function (x) { return !x.e.ok; });
    box.innerHTML = "";
    if (!items.length) {
      box.appendChild(el("p", "muted", "Todavía no hay errores anotados" + (only ? " de este ramo." : ".")));
      return;
    }
    box.appendChild(el("p", null, open.length + " por repasar, " + (items.length - open.length) + " repasadas."));
    if (!only && open.length) {
      var count = {};
      open.forEach(function (x) { count[x.f.ramo] = (count[x.f.ramo] || 0) + 1; });
      box.appendChild(el("p", "muted", "Por ramo: " + Object.keys(count).sort(function (a, b) { return count[b] - count[a]; })
        .map(function (r) { return unit(r).title + " " + count[r]; }).join(", ") + "."));
    }
    items.forEach(function (x) { box.appendChild(card(x.id, x.e, x.f)); });
  }
  function renderAll() { document.querySelectorAll(".err-log").forEach(render); }

  window.Errores = { record: record, all: load, find: find };
  window.Guide.onMount(function (root) { root.querySelectorAll(".err-log").forEach(render); });
})();
