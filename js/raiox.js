/* Raio-X Universal Mariana Sá (marianasa.arq.br)
 * - Audita 100% das visitas em todas as páginas (Home /, /quiz/, /blog/, landings)
 * - Envia UUID v4, tela (modelo iPhone aprox.), UTMs, scroll, tempo e CTAs para visita-decor/funil-decor
 * - Configura Microsoft Clarity (zu90a8xwnv) + Custom Tags por ab_destino, ab_quiz e utm_content
 * - Conecta CTAs da Home (/) ao /quiz/ mantendo o mesmo visit_id e UTMs da sessão
 */
(function () {
  if (window.__MS_RAIOX_INIT__) return;
  window.__MS_RAIOX_INIT__ = true;

  var CENTRAL = "https://central-gestao-teste.italoquinaglia.workers.dev";
  var CLARITY_ID = "zu90a8xwnv";

  function uuid4() {
    if (typeof crypto !== "undefined" && crypto.randomUUID) return crypto.randomUUID();
    return "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, function (c) {
      var r = (Math.random() * 16) | 0;
      return (c === "x" ? r : (r & 0x3) | 0x8).toString(16);
    });
  }

  function safeGet(store, k) {
    try { return store.getItem(k) || ""; } catch (e) { return ""; }
  }
  function safeSet(store, k, v) {
    try { store.setItem(k, v); } catch (e) {}
  }

  // UUID persistente na sessão (Home -> Quiz fica na mesma linha do Raio-X)
  var vid = safeGet(sessionStorage, "ms_rx_vid");
  if (!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(vid)) {
    vid = uuid4();
    safeSet(sessionStorage, "ms_rx_vid", vid);
  }

  // Captura e persiste UTMs + ab_dest da primeira entrada na sessão
  var qs = new URLSearchParams(window.location.search);
  var utmKeys = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "ab_dest"];
  var ctx = {};
  utmKeys.forEach(function (k) {
    var fromUrl = qs.get(k) || "";
    var saved = safeGet(sessionStorage, "ms_rx_" + k);
    var val = fromUrl || saved;
    if (fromUrl) safeSet(sessionStorage, "ms_rx_" + k, fromUrl);
    ctx[k] = val;
  });

  var path = window.location.pathname || "/";
  var isQuiz = path.indexOf("/quiz") === 0;
  var isHome = path === "/" || path === "/index.html";
  if (!ctx.ab_dest) {
    ctx.ab_dest = isQuiz ? "quiz" : isHome ? "site" : path.indexOf("/blog") === 0 ? "blog" : "landing";
    safeSet(sessionStorage, "ms_rx_ab_dest", ctx.ab_dest);
  }

  // Variante A/B do quiz (4p sem investimento vs 5p com investimento)
  var abQuiz = (function () {
    var forced = (qs.get("v") || "").toLowerCase();
    if (forced === "4p" || forced === "5p") {
      safeSet(localStorage, "ms_quiz_ab_v1", forced);
      return forced;
    }
    var saved = safeGet(localStorage, "ms_quiz_ab_v1");
    if (saved === "4p" || saved === "5p") return saved;
    var chosen = Math.random() < 0.5 ? "4p" : "5p";
    safeSet(localStorage, "ms_quiz_ab_v1", chosen);
    return chosen;
  })();

  function postCentral(endpoint, body) {
    try {
      fetch(CENTRAL + endpoint, {
        method: "POST",
        headers: { "Content-Type": "text/plain" },
        body: JSON.stringify(body),
        keepalive: true,
      }).catch(function () {});
    } catch (e) {}
  }

  function sendResp(passo, valor) {
    postCentral("/api/publico/visita-decor", { v: vid, t: "resp", d: { passo: passo, valor: String(valor) } });
  }
  function sendFunil(funil, etapa) {
    postCentral("/api/publico/funil-decor", { id: vid, f: funil, e: etapa });
  }
  function sendFim(tipo) {
    postCentral("/api/publico/visita-decor", { v: vid, t: "fim", d: { tipo: tipo } });
  }
  function sendWa() {
    postCentral("/api/publico/visita-decor", { v: vid, t: "wa", d: {} });
  }

  // Microsoft Clarity (garante carregamento + aplica custom tags do Laboratório A/B)
  (function initClarity() {
    if (!window.clarity) {
      (function (c, l, a, r, i, t, y) {
        c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
        t = l.createElement(r); t.async = 1; t.src = "https://www.clarity.ms/tag/" + i;
        y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
      })(window, document, "clarity", "script", CLARITY_ID);
    }
    try {
      window.clarity("set", "ab_destino", ctx.ab_dest);
      window.clarity("set", "ab_quiz", abQuiz);
      window.clarity("set", "pagina", path);
      window.clarity("set", "visit_id", vid.slice(0, 8));
      if (ctx.utm_content) window.clarity("set", "anuncio", ctx.utm_content);
      if (ctx.utm_campaign) window.clarity("set", "campanha", ctx.utm_campaign);
    } catch (e) {}
  })();

  // Registra 100% das visitas no Raio-X (inicio na 1ª página da sessão)
  var tela = (screen.width || window.innerWidth) + "x" + (screen.height || window.innerHeight) + "@" + Math.round(window.devicePixelRatio || 1);
  var fuso = "";
  try { fuso = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
  var funilTag = ctx.ab_dest === "site" ? "site_home" : isQuiz ? "quiz_" + abQuiz : ctx.ab_dest;

  if (!safeGet(sessionStorage, "ms_rx_started")) {
    safeSet(sessionStorage, "ms_rx_started", "1");
    postCentral("/api/publico/visita-decor", {
      v: vid,
      t: "inicio",
      d: {
        utm_source: ctx.utm_source,
        utm_medium: ctx.utm_medium,
        utm_campaign: ctx.utm_campaign,
        utm_content: ctx.utm_content,
        ref: document.referrer || "",
        pagina: path,
        tela: tela,
        idioma: navigator.language || "",
        fuso: fuso,
        funil: funilTag,
      },
    });
    sendResp("destino", ctx.ab_dest);
    sendFunil("lab_" + ctx.ab_dest, "visita");
  }

  // Auditoria de profundidade de scroll e tempo ativo nas páginas de conteúdo (Home, Landings, Blog)
  if (!isQuiz) {
    var maxScrollSent = 0;
    var marks = [25, 50, 75, 90];
    function checkScroll() {
      var doc = document.documentElement;
      var h = Math.max(doc.scrollHeight - window.innerHeight, 1);
      var pct = Math.min(100, Math.round(((window.scrollY || doc.scrollTop || 0) / h) * 100));
      for (var i = 0; i < marks.length; i++) {
        if (pct >= marks[i] && marks[i] > maxScrollSent) {
          maxScrollSent = marks[i];
          sendResp("scroll", marks[i] + "%");
          sendFunil("lab_" + ctx.ab_dest, "scroll_" + marks[i]);
        }
      }
    }
    window.addEventListener("scroll", checkScroll, { passive: true });
    [10, 30, 60].forEach(function (sec) {
      setTimeout(function () {
        if (!document.hidden) sendResp("tempo", sec + "s");
      }, sec * 1000);
    });
  }

  // Na Home (/): redireciona cliques nos CTAs de orçamento/projeto para /quiz/ (mantendo UUID, ab_dest=site e UTMs)
  if (isHome && qs.get("quiz") !== "1" && qs.get("diag") !== "1") {
    var CTA_PATTERNS = /quero meu projeto|fazer orçamento|solicitar orçamento|começar simulação/i;
    document.addEventListener(
      "click",
      function (ev) {
        var el = ev.target && ev.target.closest ? ev.target.closest("button, a") : null;
        if (!el) return;
        var txt = (el.textContent || "").trim();
        if (!CTA_PATTERNS.test(txt)) return;
        // Ignora links que já vão para outra rota externa ou /blog/
        if (el.tagName === "A" && el.getAttribute("href") && el.getAttribute("href").indexOf("/blog") === 0) return;
        ev.preventDefault();
        ev.stopPropagation();
        sendResp("cta_home", txt.slice(0, 40));
        sendFunil("lab_" + ctx.ab_dest, "cta_quiz");
        try { window.clarity("set", "cta_home", txt.slice(0, 40)); } catch (e) {}
        var params = new URLSearchParams();
        utmKeys.forEach(function (k) { if (ctx[k]) params.set(k, ctx[k]); });
        params.set("ab_dest", "site");
        window.location.href = "/quiz/?" + params.toString();
      },
      true
    );
  }

  // Expõe API limpa para o /quiz/ compartilhar o mesmo UUID e contexto A/B
  window.MSRaioX = {
    vid: vid,
    ctx: ctx,
    abQuiz: abQuiz,
    sendResp: sendResp,
    sendFunil: sendFunil,
    sendFim: sendFim,
    sendWa: sendWa,
    setClarityTag: function (k, v) {
      try { if (window.clarity) window.clarity("set", k, String(v)); } catch (e) {}
    },
  };
})();
