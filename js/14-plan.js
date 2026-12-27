/* ---------- Study plan: "Hoy toca" on the cover ----------
   35 weekday blocks (PLAN.md weeks 1 to 7) plus the exam week. Marks are kept per date and the last
   section read is kept to offer "Seguir donde quedaste".
   Store: { done: { "2027-01-04": 1 }, last: "sectionId" } */
(function () {
  "use strict";
  var KEY = "fundamentals-plan";
  // [date, what to do, ids to open]
  var BLOCKS = [
    ["2027-01-04", "Diagnóstico, parte M1", ["d01m1"]],
    ["2027-01-05", "Diagnóstico, parte M2", ["d01m2"]],
    ["2027-01-06", "Diagnóstico, parte M3, y conversión de unidades", ["d01m3", "u05-t1"]],
    ["2027-01-07", "Química: estados de la materia y equilibrio", ["u05-t2", "u05-t3"]],
    ["2027-01-08", "Química: ácidos, redox y práctica", ["u05-t4", "u05-t5", "u05-practica"]],
    ["2027-01-11", "Dinámica: cinemática y vínculos", ["u06-t1"]],
    ["2027-01-12", "Dinámica: leyes de Newton y roce", ["u06-t2"]],
    ["2027-01-13", "Dinámica: energía y momentum", ["u06-t3", "u06-t4"]],
    ["2027-01-14", "Dinámica: cuerpo rígido y dimensiones", ["u06-t5", "u06-t6"]],
    ["2027-01-15", "Dinámica: resueltas y práctica", ["u06-ejemplos", "u06-practica"]],
    ["2027-01-18", "Termodinámica: temperatura, calor y primera ley", ["u07-t1", "u07-t2", "u07-t3"]],
    ["2027-01-19", "Termodinámica: segunda ley, ciclos y tablas de vapor", ["u07-t4", "u07-t5", "u07-t6"]],
    ["2027-01-20", "Termodinámica: práctica. EyM: campo y potencial", ["u07-practica", "u08-t1", "u08-t2"]],
    ["2027-01-21", "EyM: capacitores y circuitos", ["u08-t3", "u08-t4", "u08-t5"]],
    ["2027-01-22", "EyM: magnetismo e inducción, y práctica", ["u08-t6", "u08-practica"]],
    ["2027-01-25", "Cálculo: gráficos, derivadas, áreas y volúmenes", ["u01-t1", "u01-t2", "u01-t3"]],
    ["2027-01-26", "Cálculo: impropias, series, rectas y planos", ["u01-t4", "u01-t5"]],
    ["2027-01-27", "Cálculo: integrales dobles, gradiente y práctica", ["u01-t6", "u01-t7", "u01-practica"]],
    ["2027-01-28", "Ecuaciones Diferenciales completa", ["u02-mapa", "u02-practica"]],
    ["2027-01-29", "Álgebra Lineal completa", ["u03-mapa", "u03-practica"]],
    ["2027-02-01", "Probabilidades: Bayes, variables y distribuciones", ["u04-t1", "u04-t2", "u04-t3"]],
    ["2027-02-02", "Probabilidades: conjuntas e intervalos de confianza", ["u04-t4", "u04-t5"]],
    ["2027-02-03", "Probabilidades: chi cuadrado, regresión y práctica", ["u04-t6", "u04-t7", "u04-practica"]],
    ["2027-02-04", "Simulacro S3 de M2, primera mitad (24 preguntas)", ["s03"]],
    ["2027-02-05", "Simulacro S3 de M2, segunda mitad y corrección", ["s03"]],
    ["2027-02-08", "Economía", ["u09-mapa", "u09-practica"]],
    ["2027-02-09", "Computación", ["u10-mapa", "u10-practica"]],
    ["2027-02-10", "Ética", ["u11-mapa", "u11-practica"]],
    ["2027-02-11", "Simulacro S1 de M1, primeras 20 preguntas", ["s01"]],
    ["2027-02-12", "Simulacro S1 de M1, últimas 10 y corrección", ["s01"]],
    ["2027-02-15", "Simulacro S4 de M2, primera mitad (24 preguntas)", ["s04"]],
    ["2027-02-16", "Simulacro S4 de M2, segunda mitad y corrección", ["s04"]],
    ["2027-02-17", "Refuerzo de los ramos más débiles", ["e01"]],
    ["2027-02-18", "Simulacro S5 de M3 completo", ["s05"]],
    ["2027-02-19", "Refuerzo de los ramos más débiles", ["e01"]]
  ];
  var EXTRA = {
    "2027-02-22": ["Simulacro oficial completo, primer día (repositorio privado)", []],
    "2027-02-23": ["Simulacro oficial completo, segundo día (repositorio privado)", []],
    "2027-02-24": ["Repaso liviano: registro de errores y tarjetas de fórmulas", ["e01"]],
    "2027-02-25": ["Examen: M1 a las 09:10 y M3 a las 12:10", []],
    "2027-02-26": ["Examen: M2 a las 09:10", []]
  };
  var SATURDAY_FROM = "2027-01-16", SATURDAY_TO = "2027-02-20";
  var DAYS = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];
  var MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];

  function load() {
    var s = {};
    try { s = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { /* corrupt or blocked */ }
    s.done = s.done || {};
    return s;
  }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* blocked */ } }
  function iso(d) { return d.getFullYear() + "-" + ("0" + (d.getMonth() + 1)).slice(-2) + "-" + ("0" + d.getDate()).slice(-2); }
  function dayOf(date) { return new Date(date + "T12:00:00"); }
  function human(date) { var d = dayOf(date); return DAYS[d.getDay()] + " " + d.getDate() + " de " + MONTHS[d.getMonth()]; }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }
  function titleOf(id) {
    var u = window.Guide.data.units.filter(function (x) { return x.id === window.Guide.unitOf(id); })[0];
    var link = document.querySelector('#toc a.sub[href="#' + id + '"]');
    return u ? u.num + (link ? ": " + link.textContent : ": " + u.title) : id;
  }
  function links(ids) {
    var p = el("p", "hoy-links");
    ids.forEach(function (id) { var a = el("a", null, titleOf(id)); a.href = "#" + id; p.appendChild(a); });
    return p;
  }

  function check(date, box) {
    var l = el("label", "hoy-check"), c = el("input");
    c.type = "checkbox";
    c.checked = !!load().done[date];
    c.addEventListener("change", function () {
      var s = load();
      if (c.checked) s.done[date] = 1; else delete s.done[date];
      save(s);
      render(box);
    });
    l.appendChild(c);
    l.appendChild(document.createTextNode(" Hecho"));
    return l;
  }
  function row(b, box) {
    var r = el("div", "hoy-row");
    r.appendChild(el("span", "hoy-date", human(b[0])));
    var t = el("div");
    t.appendChild(el("div", null, b[1]));
    t.appendChild(links(b[2]));
    r.appendChild(t);
    r.appendChild(check(b[0], box));
    return r;
  }

  function render(box) {
    var s = load(), today = iso(new Date());
    var wasOpen = Array.prototype.map.call(box.querySelectorAll("details"), function (d) { return d.open; });
    var block = BLOCKS.filter(function (b) { return b[0] === today; })[0];
    var next = BLOCKS.filter(function (b) { return b[0] > today && !s.done[b[0]]; })[0];
    var late = BLOCKS.filter(function (b) { return b[0] < today && !s.done[b[0]]; });
    var done = BLOCKS.filter(function (b) { return s.done[b[0]]; }).length;
    box.innerHTML = "";
    var main = el("div", "hoy-main");
    main.appendChild(el("div", "hoy-day", human(today)));
    if (block) {
      main.appendChild(el("p", "hoy-what", block[1]));
      main.appendChild(links(block[2]));
      main.appendChild(check(today, box));
    } else if (EXTRA[today]) {
      main.appendChild(el("p", "hoy-what", EXTRA[today][0]));
      main.appendChild(links(EXTRA[today][1]));
    } else if (dayOf(today).getDay() === 6 && today >= SATURDAY_FROM && today <= SATURDAY_TO) {
      main.appendChild(el("p", "hoy-what", "Ensayo del sábado (opcional): 20 preguntas"));
      main.appendChild(links(["e02"]));
    } else {
      main.appendChild(el("p", "hoy-what", "Hoy no hay bloque de estudio."));
    }
    if (next && !block) main.appendChild(el("p", "muted", "Siguiente: " + human(next[0]) + ", " + next[1] + "."));
    if (s.last && window.Guide.unitOf(s.last)) {
      var p = el("p", null, "Seguir donde quedaste: "), a = el("a", null, titleOf(s.last));
      a.href = "#" + s.last;
      p.appendChild(a);
      main.appendChild(p);
    }
    box.appendChild(main);
    function list(title, blocks, i) {
      var d = el("details", "hoy-list");
      d.open = !!wasOpen[i];
      d.appendChild(el("summary", null, title));
      blocks.forEach(function (b) { d.appendChild(row(b, box)); });
      box.appendChild(d);
    }
    list("Bloques atrasados: " + late.length, late, 0);
    list("Todos los bloques: " + done + " de " + BLOCKS.length + " hechos", BLOCKS, 1);
  }

  // Courses with at least one block done or already past: the Saturday review draws from these.
  function studied() {
    var s = load(), today = iso(new Date()), out = [];
    BLOCKS.forEach(function (b) {
      if (!s.done[b[0]] && b[0] > today) return;
      b[2].forEach(function (id) { var u = id.split("-")[0]; if (/^u\d\d$/.test(u) && out.indexOf(u) < 0) out.push(u); });
    });
    return out;
  }

  /* Last section read, any page except the cover. */
  var t = null;
  window.addEventListener("scroll", function () {
    if (t) clearTimeout(t);
    t = setTimeout(function () {
      if (!window.Guide.current || window.Guide.current === "r01") return;
      var pos = window.Guide.readingAnchor();
      var id = pos && (pos.sec || pos.unit), s = load();
      if (id && s.last !== id) { s.last = id; save(s); }
    }, 800);
  }, { passive: true });

  window.Plan = { studied: studied, today: function () { return iso(new Date()); } };
  window.Guide.onMount(function (root) { root.querySelectorAll(".hoy").forEach(render); });
})();
