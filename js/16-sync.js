/* ---------- Progress sync between devices (Supabase) ----------
   The guide always works from localStorage; this module mirrors the stores below to one row of
   public.fundamentals_progress when the owner is signed in. Every value carries the time it changed
   and the newest one wins, so two devices can both advance offline and merge later.
   The key below is the project's publishable key: it only identifies the project. Row level
   security is what keeps the row private. */
(function () {
  "use strict";
  var URL_BASE = "https://agufnvenzveshvxtbord.supabase.co";
  var API_KEY = "sb_publishable_EWWxqbY5tSG8lvbWsbPAvw_RBPu1sqF";
  var STORES = ["fundamentals-progress", "fundamentals-simulacros", "fundamentals-steps", "fundamentals-errores", "fundamentals-plan", "fundamentals-ensayos"];
  var SESSION = "fundamentals-session", META = "fundamentals-sync";
  var EVERY = 20000;
  var status = "", busy = false;

  function read(k) { try { return JSON.parse(localStorage.getItem(k) || "null"); } catch (e) { return null; } }
  function write(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }

  /* ---------- Values with timestamps: { "[store,key,…]": [ms, value or null when deleted] } ---------- */
  function isObj(v) { return v && typeof v === "object" && !Array.isArray(v); }
  // An attempt (first or last grade of a mock exam) is one value: its fields never mix across devices.
  function isRecord(path) { return path[0] === "fundamentals-simulacros" && (path[1] === "first" || path[1] === "last") && path.length === 3; }
  function flatten(value, path, out) {
    if (isObj(value) && !isRecord(path)) {
      Object.keys(value).forEach(function (k) { flatten(value[k], path.concat(k), out); });
    } else if (value !== null && value !== undefined) {
      out[JSON.stringify(path)] = value;
    }
    return out;
  }
  // Postgres reorders object keys, so compare with sorted keys.
  function canon(v) {
    if (Array.isArray(v)) return "[" + v.map(canon).join() + "]";
    if (isObj(v)) return "{" + Object.keys(v).sort().map(function (k) { return JSON.stringify(k) + ":" + canon(v[k]); }).join() + "}";
    return JSON.stringify(v);
  }
  function same(a, b) { return canon(a) === canon(b); }

  function build(meta, store) {
    var doc = {};
    Object.keys(meta).forEach(function (p) {
      var path = JSON.parse(p), at = doc;
      if (path[0] !== store || meta[p][1] === null) return;
      path.slice(1, -1).forEach(function (k) { at = at[k] = at[k] || {}; });
      at[path[path.length - 1]] = meta[p][1];
    });
    return doc;
  }
  function put(store, doc) {
    if (!write(store, doc)) return false;
    window.dispatchEvent(new StorageEvent("storage", { key: store })); // refresh the modules of this tab too
    return true;
  }

  /* Stamp what changed since the last call. Runs every 2 s, signed in or not, so a stamp is the time
     of the change and not of the sync. On the first run ever the age of the data is unknown: it gets
     0 and loses against anything stamped. */
  function collect() {
    var meta = read(META), now = meta ? Date.now() : 0, flat = {}, dirty = !meta;
    meta = meta || {};
    // Newer than the value it replaces even if the other device's clock runs ahead.
    function stamp(p, v) { meta[p] = [meta[p] ? Math.max(now, meta[p][0] + 1) : now, v]; dirty = true; }
    STORES.forEach(function (s) {
      var doc = read(s);
      if (!isObj(doc)) { // missing or corrupt is not "deleted": restore it from the stamped copy
        doc = build(meta, s);
        if (Object.keys(doc).length) put(s, doc);
      }
      flatten(doc, [s], flat);
    });
    Object.keys(flat).forEach(function (p) { if (!meta[p] || !same(meta[p][1], flat[p])) stamp(p, flat[p]); });
    Object.keys(meta).forEach(function (p) { if (!(p in flat) && meta[p][1] !== null) stamp(p, null); });
    if (dirty) write(META, meta);
    return meta;
  }
  function wins(p, a, b) { // does a replace b? Ties keep b
    var path = JSON.parse(p);
    if (isRecord(path) && path[1] === "first" && a[1] && b[1]) return a[1].at < b[1].at; // the first attempt is the earliest
    return a[0] > b[0];
  }
  function merge(local, remote) {
    var out = Object.assign({}, remote);
    Object.keys(local).forEach(function (p) { if (!out[p] || wins(p, local[p], out[p])) out[p] = local[p]; });
    return out;
  }
  function differs(a, b) { return Object.keys(b).some(function (p) { return !same(a[p] ? a[p][1] : null, b[p][1]); }); }
  function apply(meta) {
    return STORES.every(function (s) { return put(s, build(meta, s)); }) && write(META, meta);
  }

  /* ---------- Requests ---------- */
  function request(path, options, token) {
    options.headers = Object.assign({ apikey: API_KEY, "Content-Type": "application/json" }, token ? { Authorization: "Bearer " + token } : {}, options.headers);
    return fetch(URL_BASE + path, options).then(function (r) {
      return r.text().then(function (t) {
        if (r.ok) return t ? JSON.parse(t) : null;
        var e = new Error("HTTP " + r.status);
        e.status = r.status;
        throw e;
      });
    });
  }
  function keep(s) {
    write(SESSION, { token: s.access_token, refresh: s.refresh_token, until: Date.now() + s.expires_in * 1000, user: s.user.id, email: s.user.email });
  }
  function grant(type, body) {
    return request("/auth/v1/token?grant_type=" + type, { method: "POST", body: JSON.stringify(body) });
  }
  function session() {
    var s = read(SESSION);
    if (!s || s.until > Date.now() + 60000) return Promise.resolve(s);
    return grant("refresh_token", { refresh_token: s.refresh }).then(function (fresh) {
      if (read(SESSION)) keep(fresh); // unless the user signed out meanwhile
      return read(SESSION);
    }, function (e) {
      var now = read(SESSION);
      if (now && now.refresh !== s.refresh) return now; // another tab refreshed it first
      if (e.status === 400 || e.status === 401 || e.status === 403) localStorage.removeItem(SESSION); // expired or revoked
      throw e;
    });
  }

  // Loading new data reloads the page: never during a timed exam or while typing.
  function occupied() {
    var f = document.activeElement;
    return !!document.querySelector(".sim-bar.running") || !!(f && f.matches("select, textarea, input:not([type=checkbox])"));
  }

  function sync() {
    collect();
    if (busy || !read(SESSION)) return Promise.resolve();
    busy = true;
    return session().then(function (s) {
      if (!s) return;
      return request("/rest/v1/fundamentals_progress?select=data", { method: "GET" }, s.token).then(function (rows) {
        var remote = (rows[0] && rows[0].data) || {}, merged = merge(collect(), remote);
        var stale = Object.keys(merged).some(function (p) { return !remote[p] || remote[p][0] !== merged[p][0]; }) || differs(remote, merged);
        return (!stale ? Promise.resolve() : request("/rest/v1/fundamentals_progress?on_conflict=user_id", {
          method: "POST", headers: { Prefer: "resolution=merge-duplicates,return=minimal" },
          body: JSON.stringify({ user_id: s.user, data: merged, updated_at: new Date().toISOString() })
        }, s.token)).then(function () {
          if (!read(SESSION)) return;
          var local = collect(); // again: something may have changed during the requests
          merged = merge(local, merged);
          if (!differs(local, merged)) { write(META, merged); say("Sincronizado a las " + new Date().toTimeString().slice(0, 5) + "."); return; }
          if (occupied()) { say("Hay avance de otro dispositivo; se carga cuando pares el reloj o termines de escribir."); return; }
          if (apply(merged)) location.reload();
          else say("Este navegador no tiene espacio para guardar el avance de otro dispositivo.");
        });
      });
    }).catch(function (e) {
      say(!read(SESSION) ? "La sesión venció. Vuelve a entrar." : e.status ? "No se pudo sincronizar (" + e.message + "). El avance sigue guardado en este navegador." : "Sin conexión. El avance se guarda en este navegador y se sincroniza después.");
    }).then(function () { busy = false; });
  }

  /* ---------- Account box on the cover ---------- */
  function say(text) {
    status = text;
    document.querySelectorAll(".sync").forEach(function (b) {
      if (!!b.querySelector("form") === !!read(SESSION)) paint(b);
      else b.querySelector(".sync-status").textContent = text;
    });
  }
  function paint(box) {
    var s = read(SESSION);
    box.innerHTML = s
      ? '<p><span class="sync-status" role="status"></span> <button type="button">Cerrar sesión</button></p>'
      : '<details><summary>Sincronizar entre dispositivos</summary><p class="muted">Sin sesión, tu avance queda solo en este navegador.</p><form><label>Correo <input type="email" autocomplete="username" required></label><label>Contraseña <input type="password" autocomplete="current-password" required></label><button type="submit">Entrar</button></form></details><p class="sync-status" role="status"></p>';
    box.querySelector(".sync-status").textContent = status;
    if (s) {
      box.querySelector("button").addEventListener("click", function () {
        request("/auth/v1/logout?scope=local", { method: "POST" }, s.token).catch(function () { /* the local session is removed anyway */ });
        localStorage.removeItem(SESSION);
        say("Sesión cerrada en este dispositivo.");
      });
      return;
    }
    box.querySelector("form").addEventListener("submit", function (e) {
      e.preventDefault();
      var f = e.target.querySelectorAll("input");
      say("Entrando…");
      grant("password", { email: f[0].value.trim(), password: f[1].value }).then(function (s) { keep(s); say("Sincronizando…"); return sync(); }, function (err) {
        say(err.status ? "Correo o contraseña incorrectos." : "Sin conexión. Inténtalo de nuevo.");
      });
    });
  }

  window.Guide.onMount(function (root) { root.querySelectorAll(".sync").forEach(paint); });
  // Another tab wrote progress: the modules here already took it in, but the page still shows the old one.
  var outdated = false;
  window.addEventListener("storage", function (e) { if (e.isTrusted && STORES.indexOf(e.key) >= 0) outdated = true; });
  document.addEventListener("visibilitychange", function () {
    if (!document.hidden && outdated && !occupied()) { collect(); location.reload(); return; }
    sync();
  });
  window.addEventListener("pagehide", collect);
  window.addEventListener("online", sync);
  setInterval(collect, 2000);
  setInterval(function () { if (!document.hidden) sync(); }, EVERY);
  sync();
})();
