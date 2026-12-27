/* ---------- Saturday review: 20 questions from the courses already studied ----------
   Failed questions still to review go first; the rest come from unit practice, spread evenly over
   the courses and preferring the ones used least. Grading is shared with js/11-examen.js.
   Store: { "ens-2027-01-16": [question ids] } */
(function () {
  "use strict";
  var KEY = "fundamentals-ensayos", SIZE = 20;
  var PACE = { u01: 5, u02: 5, u03: 5, u04: 5, u05: 4.4, u06: 4.4, u07: 4.4, u08: 4.4, u09: 3.6, u10: 3.6, u11: 3.6 };

  function load() { try { return JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* blocked */ } }
  function shuffle(a) {
    for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; }
    return a;
  }

  function choose(ramos) {
    var errors = window.Errores.all(), used = {}, past = load();
    Object.keys(past).forEach(function (k) { past[k].forEach(function (id) { used[id] = (used[id] || 0) + 1; }); });
    var out = Object.keys(errors).filter(function (id) {
      var f = !errors[id].ok && window.Errores.find(id);
      return f && ramos.indexOf(f.ramo) >= 0;
    }).sort(function (a, b) { return errors[b].n - errors[a].n || errors[a].at - errors[b].at; }).slice(0, SIZE);
    var pools = shuffle(ramos.slice()).map(function (u) {
      var ids = Array.prototype.map.call(document.getElementById("tpl-" + u).content.querySelectorAll(".quiz .q[id]"), function (q) { return q.id; });
      return shuffle(ids.filter(function (id) { return out.indexOf(id) < 0; }))
        .sort(function (a, b) { return (used[a] || 0) - (used[b] || 0); });
    });
    while (out.length < SIZE && pools.some(function (p) { return p.length; })) {
      pools.forEach(function (p) { if (p.length && out.length < SIZE) out.push(p.shift()); });
    }
    return shuffle(out);
  }

  // Practice and exam questions use different markup; both become an .exq block.
  function build(sim, qid, i) {
    var f = window.Errores.find(qid);
    if (!f) return null;
    var q = f.q.cloneNode(true), correct = q.getAttribute("data-correct");
    var unit = window.Guide.data.units.filter(function (u) { return u.id === f.ramo; })[0];
    q.className = "q exq";
    q.id = sim + "-q" + (i + 1);
    q.setAttribute("data-qid", qid);
    q.setAttribute("data-ramo", unit.title);
    if (!q.hasAttribute("data-sec")) q.setAttribute("data-sec", f.ramo + "-mapa");
    q.querySelector(".qt").innerHTML = q.querySelector(".qt").innerHTML.replace(/^\s*\d+\.\s*/, i + 1 + ". ");
    if (!q.querySelector(".ex-sol")) {
      var sol = document.createElement("div");
      sol.className = "ex-sol";
      sol.innerHTML = '<p class="ex-ans">Respuesta: <b>' + correct + ")</b></p>";
      q.querySelectorAll(".fb").forEach(function (fb) {
        var p = document.createElement("p");
        p.innerHTML = "<b>" + fb.getAttribute("data-o") + ")</b> " + fb.innerHTML;
        sol.appendChild(p);
        fb.remove();
      });
      q.appendChild(sol);
    }
    return q;
  }

  function show(box, sim, ids) {
    var qs = ids.map(function (id, i) { return build(sim, id, i); }).filter(Boolean);
    var minutes = Math.round(ids.reduce(function (t, id) { var f = window.Errores.find(id); return t + (f ? PACE[f.ramo] : 0); }, 0));
    box.innerHTML = '<div class="simulacro" id="' + sim + '-crono" data-minutes="' + minutes + '" data-total="' + qs.length + '">' +
      '<div class="sim-bar"><div><span class="eb-lbl">Tiempo</span> <span class="sim-time"></span></div><div class="eb-btns"><button type="button" class="sim-start primary">Iniciar</button><button type="button" class="sim-reset">Reiniciar</button></div><div class="eb-score"><span class="ex-count"></span></div></div>' +
      '<div class="examen" data-kind="ensayo" data-sim="' + sim + '" data-n="' + qs.length + '"><div class="ens-qs"></div>' +
      '<div class="ex-bar"><button type="button" class="ex-grade primary">Corregir</button><button type="button" class="ex-clear">Borrar respuestas</button></div><div class="ex-result" aria-live="polite"></div></div></div>';
    var list = box.querySelector(".ens-qs");
    qs.forEach(function (q) { list.appendChild(q); });
    window.Simulacro.setup(box.querySelector(".simulacro"));
    window.Examen.setup(box.querySelector(".examen"));
    window.Guide.typeset([list]);
  }

  function setup(root) {
    var box = root.querySelector(".ensayo");
    if (!box) return;
    var all = load(), dates = Object.keys(all).filter(function (k) { return /^ens-[\d-]+$/.test(k); }).sort(), last = dates[dates.length - 1];
    var btn = root.querySelector(".ens-new"), msg = root.querySelector(".ens-msg");
    btn.addEventListener("click", function () {
      var ramos = window.Plan.studied();
      if (!ramos.length) { msg.textContent = "Todavía no hay ramos estudiados. Marca un bloque como hecho en la portada y vuelve."; return; }
      var sim = "ens-" + window.Plan.today(), s = load(), n = 2;
      while (s[sim]) sim = "ens-" + window.Plan.today() + "-" + n++;
      s[sim] = choose(ramos);
      save(s);
      msg.textContent = "";
      show(box, sim, s[sim]);
    });
    if (last) show(box, last, all[last]);
  }

  window.Guide.onMount(function (root, first) { if (first) setup(root); });
})();
