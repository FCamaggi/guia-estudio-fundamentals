/* ---------- Mock exams of the Fundamentals (simulacros S1 to S6), diagnostic and Saturday review ----------
   Markup (scripts/gen_sim.py):
   <div class="examen" data-sim="s03" data-module="2" data-n="48" data-meta="24">
     … <div class="q exq" data-correct="b" data-ramo="Química" data-sec="u05-t2">
          <p class="qt">…</p><div class="opts"><button data-o="a">…</button>…</div><div class="ex-sol">…</div></div>
     … <button class="ex-grade"> <button class="ex-clear"> <div class="ex-result">
   </div>
   Unlike the unit quizzes, picking an option gives no feedback: answers are graded together with
   Corregir. The first graded attempt of each mock exam is kept and feeds the 110-question total.
   data-kind="diagnostico" and data-kind="ensayo" share the grading but stay out of that total. */
(function () {
  "use strict";
  var KEY = "fundamentals-simulacros";
  var PASS = 66, TOTAL = 110;
  var MOD = { 1: { name: "M1", n: 30, meta: 18 }, 2: { name: "M2", n: 48, meta: 24 }, 3: { name: "M3", n: 32, meta: 26 } };

  function load() { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* blocked */ } }
  var state = load();
  state.ans = state.ans || {}; state.done = state.done || {}; state.first = state.first || {}; state.last = state.last || {};
  window.Guide.live(KEY, state);

  function confirmable(btn, text, needed, action) {
    var label = btn.textContent, t = null;
    function idle() { btn.classList.remove("confirming"); btn.textContent = label; if (t) { clearTimeout(t); t = null; } }
    btn.addEventListener("click", function () {
      if (btn.classList.contains("confirming") || !needed()) { idle(); action(); return; }
      btn.classList.add("confirming");
      btn.textContent = typeof text === "function" ? text() : text;
      t = setTimeout(idle, 4000);
    });
  }

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  function totalHtml(current) {
    var mods = [1, 2, 3], sum = 0, est = 0, missing = [];
    var best = {};
    Object.keys(state.first).forEach(function (sim) {
      var r = state.first[sim];
      if (!best[r.m] || r.at > best[r.m].at) best[r.m] = r;   // latest first attempt per module
    });
    var cells = mods.map(function (m) {
      var r = best[m];
      if (r) { sum += +r.ok; est += +r.ok; return "<td>" + +r.ok + " / " + MOD[m].n + " <span class=\"muted\">(" + esc(r.sim.toUpperCase()) + ")</span></td>"; }
      missing.push(MOD[m].name); est += MOD[m].meta;
      return "<td class=\"muted\">sin rendir</td>";
    });
    var h = "<h3>Total de los tres módulos</h3><div class=\"formulas\"><table><thead><tr><th>M1</th><th>M2</th><th>M3</th></tr></thead><tbody><tr>" + cells.join("") + "</tr></tbody></table></div>";
    if (!missing.length) {
      h += "<p class=\"ex-verdict " + (sum >= PASS ? "ok" : "bad") + "\">" + sum + " de " + TOTAL + ": " + (sum >= PASS ? "aprobarías (se necesitan " + PASS + ")." : "te faltan " + (PASS - sum) + " para los " + PASS + " que se necesitan.") + "</p>";
    } else {
      h += "<p>Falta rendir " + missing.join(" y ") + ". Si en " + (missing.length > 1 ? "esos módulos" : "ese módulo") + " sacas la meta de referencia del plan, sumarías " + est + " de " + TOTAL + " (se necesitan " + PASS + ").</p>";
    }
    return h;
  }

  /* Diagnostic: rank the plan weeks 2 to 6 by the exam questions expected to be lost. */
  var WEEKS = [
    { w: 2, units: ["u06"] }, { w: 3, units: ["u07", "u08"] }, { w: 4, units: ["u01", "u02", "u03"] },
    { w: 5, units: ["u04"] }, { w: 6, units: ["u09", "u10", "u11"] }
  ];
  var WEIGHT = { u01: 10, u02: 4, u03: 4, u04: 12, u05: 12, u06: 12, u07: 12, u08: 12, u09: 12, u10: 12, u11: 8 };
  function unitTitle(u) { return window.Guide.data.units.filter(function (x) { return x.id === u; })[0].title; }
  function paintDiag() {
    var box = document.querySelector(".diag-result");
    if (!box) return;
    var res = {}, missing = [];
    [["d01m1", "M1"], ["d01m2", "M2"], ["d01m3", "M3"]].forEach(function (p) {
      var r = state.done[p[0]] && state.last[p[0]];
      if (!r) { missing.push(p[1]); return; }
      Object.keys(r.units).forEach(function (u) { if (WEIGHT[u]) res[u] = +r.units[u]; });
    });
    var units = Object.keys(res).sort();
    if (!units.length) { box.innerHTML = "<p>Corrige al menos una parte para ver tu resultado.</p>"; return; }
    function lost(u) { return WEIGHT[u] * (1 - res[u] / 5); }
    var h = "<div class=\"tbl-scroll\"><table><thead><tr><th>Ramo</th><th>Correctas</th><th>Preguntas en el examen</th><th>Perderías cerca de</th></tr></thead><tbody>" +
      units.map(function (u) { return "<tr><td><a href=\"#" + u + "\">" + esc(unitTitle(u)) + "</a></td><td>" + res[u] + " / 5</td><td>" + WEIGHT[u] + "</td><td>" + Math.round(lost(u)) + "</td></tr>"; }).join("") + "</tbody></table></div>";
    if (missing.length) {
      h += "<p>Falta " + missing.join(" y ") + " para sugerir un orden.</p>";
    } else {
      var order = WEEKS.map(function (x) { return { w: x.w, units: x.units, lost: x.units.reduce(function (t, u) { return t + lost(u); }, 0) }; })
        .sort(function (a, b) { return b.lost - a.lost || a.w - b.w; });
      h += "<h3>Orden sugerido para las semanas 2 a 6</h3><ol>" + order.map(function (x) {
        return "<li>" + x.units.map(function (u) { return esc(unitTitle(u)); }).join(", ") + " <span class=\"muted\">(semana " + x.w + " del plan, unas " + Math.round(x.lost) + " preguntas por ganar)</span></li>";
      }).join("") + "</ol><p>Si cambias el orden, deja cada simulacro para después de terminar los ramos de su módulo. La portada sigue mostrando el orden original del plan.</p>";
    }
    h += "<p class=\"muted\">Con 5 preguntas por ramo esto es una orientación: una diferencia de una pregunta puede ser azar.</p>";
    box.innerHTML = h;
  }

  function setup(ex) {
    var kind = ex.getAttribute("data-kind") || "simulacro";
    var sim = ex.getAttribute("data-sim");
    var mod = parseInt(ex.getAttribute("data-module"), 10);
    var n = parseInt(ex.getAttribute("data-n"), 10);
    var meta = parseInt(ex.getAttribute("data-meta"), 10);
    var qs = Array.prototype.slice.call(ex.querySelectorAll(".exq"));
    var ans = state.ans[sim] = state.ans[sim] || {};
    var root = ex.closest(".simulacro") || ex;
    var count = root.querySelector(".ex-count");
    var out = ex.querySelector(".ex-result");
    var bGrade = ex.querySelector(".ex-grade"), bClear = ex.querySelector(".ex-clear");

    function answered() { return Object.keys(ans).length; }
    function paintCount() {
      if (count) count.textContent = state.done[sim] ? "Corregido" : answered() + "/" + n + " respondidas";
    }
    function paintPicks() {
      qs.forEach(function (q, i) {
        q.querySelectorAll(".opts button").forEach(function (b) {
          b.classList.toggle("picked", ans[i] === b.getAttribute("data-o"));
          b.setAttribute("aria-pressed", ans[i] === b.getAttribute("data-o") ? "true" : "false");
        });
      });
    }
    function grade(record) {
      var ok = 0, byRamo = {}, order = [], wrong = [];
      qs.forEach(function (q, i) {
        var c = q.getAttribute("data-correct"), p = ans[i], ramo = q.getAttribute("data-ramo");
        if (!byRamo[ramo]) { byRamo[ramo] = { ok: 0, n: 0, sec: q.getAttribute("data-sec").split("-")[0] }; order.push(ramo); }
        byRamo[ramo].n++;
        q.classList.add("answered");
        q.classList.toggle("correct", p === c);
        q.querySelectorAll(".opts button").forEach(function (b) {
          var o = b.getAttribute("data-o");
          b.disabled = true;
          b.classList.toggle("right", o === c);
          b.classList.toggle("wrong", o === p && p !== c);
        });
        if (p === c) { ok++; byRamo[ramo].ok++; } else wrong.push(i + 1);
        if (record) window.Errores.record(q.getAttribute("data-qid") || q.id, p, p === c);
      });
      ex.classList.add("done");
      if (record) {
        var r = { sim: sim, m: mod, ok: ok, n: n, at: Date.now() };
        if (kind === "simulacro" && !state.first[sim]) state.first[sim] = Object.assign({}, r); // its own copy: last changes later
        if (kind === "diagnostico") {
          r.units = {};
          order.forEach(function (k) { r.units[byRamo[k].sec] = byRamo[k].ok; });
        }
        state.last[sim] = r;
        state.done[sim] = true;
        save(state);
      }
      var first = state.first[sim];
      var rows = order.map(function (k) {
        var r = byRamo[k];
        return "<tr><td>" + esc(k) + "</td><td>" + r.ok + " / " + r.n + "</td><td><a href=\"#" + r.sec + "-mapa\">Unidad " + r.sec.toUpperCase() + "</a></td></tr>";
      }).join("");
      var h = kind === "simulacro"
        ? "<p class=\"ex-verdict " + (ok >= meta ? "ok" : "bad") + "\">" + ok + " de " + n + " correctas. Meta de referencia del plan para " + MOD[mod].name + ": " + meta + ".</p>"
        : "<p class=\"ex-verdict\">" + ok + " de " + n + " correctas.</p>";
      if (first && first.ok !== ok) h += "<p class=\"muted\">Primera corrección de este simulacro: " + +first.ok + " de " + n + ". Esa es la que cuenta para el total.</p>";
      h += "<div class=\"formulas\"><table><thead><tr><th>Ramo</th><th>Correctas</th><th>Repasar</th></tr></thead><tbody>" + rows + "</tbody></table></div>";
      if (wrong.length) h += "<p>Preguntas incorrectas o en blanco: " + wrong.map(function (k) { return "<a href=\"#" + sim + "-q" + k + "\">" + k + "</a>"; }).join(", ") + ". Cada una muestra su solución y quedó en tu <a href=\"#e01\">registro de errores</a>: agrégale la causa.</p>";
      if (kind === "simulacro") h += totalHtml();
      if (out) out.innerHTML = h;
      paintCount();
      if (kind === "diagnostico") paintDiag();
    }
    function clearAll() {
      Object.keys(ans).forEach(function (k) { delete ans[k]; });
      delete state.done[sim];
      save(state);
      ex.classList.remove("done");
      qs.forEach(function (q) {
        q.classList.remove("answered", "correct");
        q.querySelectorAll(".opts button").forEach(function (b) { b.disabled = false; b.classList.remove("right", "wrong"); });
      });
      if (out) out.innerHTML = "";
      paintPicks(); paintCount();
      if (kind === "diagnostico") paintDiag();
    }

    qs.forEach(function (q, i) {
      q.querySelectorAll(".opts button").forEach(function (b) {
        b.addEventListener("click", function () {
          if (state.done[sim]) return;
          var o = b.getAttribute("data-o");
          if (ans[i] === o) delete ans[i]; else ans[i] = o;
          save(state); paintPicks(); paintCount();
        });
      });
    });
    if (bGrade) confirmable(bGrade, function () { return "Faltan " + (n - answered()) + ": confirmar"; },
      function () { return !state.done[sim] && answered() < n; },
      function () { if (!state.done[sim]) grade(true); });
    if (bClear) confirmable(bClear, "Confirmar: borrar", function () { return answered() > 0 || !!state.done[sim]; }, clearAll);

    paintPicks();
    if (state.done[sim]) grade(false);
    paintCount();
  }

  window.Examen = { setup: setup }; // reused by js/15-ensayo.js

  window.Guide.onMount(function (root, first) {
    if (first) { root.querySelectorAll(".examen").forEach(setup); paintDiag(); }
  });
})();
