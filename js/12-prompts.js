/* ---------- Copyable study prompts (unidades/a01-estudiar-con-ia.html) ----------
   Each .pr block holds a prompt template in <pre>. The course selector fills {{RAMO}} and the
   module fields; {{TEORIA}} is replaced on copy by the theory and formula sections of that unit,
   read from its <template>, where formulas are still raw TeX. Nothing is sent anywhere. */
(function () {
  "use strict";

  function theory(uid) {
    var tpl = document.getElementById("tpl-" + uid);
    if (!tpl) return "";
    var secs = tpl.content.querySelectorAll('section.sec[data-block="teoria"], section.sec[data-block="formulas"]');
    return Array.prototype.map.call(secs, window.GuideAI.blockText).join("\n\n")
      .replace(/\s*(\$\$[\s\S]*?\$\$)\s*/g, "\n$1\n"); // keep display formulas apart from the text around them
  }

  function setup(root) {
    var select = root.querySelector("#a01-ramo");
    if (!select) return;
    var blocks = Array.prototype.map.call(root.querySelectorAll(".pr"), function (block) {
      var pre = block.querySelector("pre");
      return { block: block, pre: pre, tpl: pre.textContent };
    });

    function fill(tpl, theoryText) {
      var opt = select.selectedOptions[0];
      var mod = opt.parentNode.dataset;
      var values = {
        RAMO: opt.textContent, MODULO: mod.modulo, RITMO: mod.ritmo,
        MINUTOS: mod.minutos, REPARTO: mod.reparto, TEORIA: theoryText
      };
      return tpl.replace(/\{\{(\w+)\}\}/g, function (_, key) { return values[key]; });
    }

    function paint() {
      var name = select.selectedOptions[0].textContent;
      blocks.forEach(function (b) {
        b.pre.textContent = fill(b.tpl, "(Al copiar se agrega aquí la teoría y las fórmulas de " + name + ".)");
        b.status.textContent = "";
      });
    }

    blocks.forEach(function (b) {
      var acts = document.createElement("div");
      acts.className = "pr-acts";
      var btn = document.createElement("button");
      btn.type = "button";
      btn.textContent = "Copiar prompt";
      btn.setAttribute("aria-label", "Copiar prompt: " + b.block.querySelector("h3").textContent);
      b.status = document.createElement("span");
      b.status.setAttribute("role", "status");
      btn.addEventListener("click", function () {
        var material = "MATERIAL DE LA GUÍA (fórmulas en LaTeX):\n\n" + theory(select.value);
        window.GuideAI.copyText(fill(b.tpl, material)).then(
          function () { b.status.textContent = "Copiado. Pégalo en un chat nuevo."; },
          function () { b.status.textContent = "No se pudo copiar. Selecciona el texto y cópialo a mano."; }
        );
      });
      acts.appendChild(btn);
      acts.appendChild(b.status);
      b.block.insertBefore(acts, b.pre);
    });
    select.addEventListener("change", paint);
    paint();
  }

  window.Guide.onMount(function (root, first) { if (first) setup(root); });
})();
