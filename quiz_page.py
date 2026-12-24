"""Gera a página ultraleve /quiz/ integrada ao Raio-X universal (/js/raiox.js) e Microsoft Clarity (zu90a8xwnv).
Melhorias de apresentação e conversão:
  - Avatar close-up mariana-contato-DjjSoLk5.jpg com object-position: center 22% (sem cortar rosto)
  - Cartão de apresentação acolhedor com prova social real (+150 projetos · 98% satisfação)
  - Detecção automática de Brasil/EUA quando veio de campanha BR ou EUA (pula 1 etapa!)
  - Quando entra direto/orgânico sem UTM de país, exibe bandeiras SVG coloridas reais (funciona no Windows/Mac/iOS/Android)
  - Teste A/B automático 50/50: 4p (sem pergunta de investimento) vs 5p (com pergunta de investimento)
  - Sem atalho "ir direto ao WhatsApp" na tela (todos passam pela qualificação)
"""

SITE_URL = "https://marianasa.arq.br"
GTM_ID = "GTM-MCNJTSXH"
META_PIXEL_ID = "4834732430087891"
TINTIM_URL = "https://tintim.link/whatsapp/5a9dccd9-df42-4b1f-b3a4-5c04256cd5d3/d4f36330-9a74-4cbf-a2e3-d4172e105b87"

FLAG_BR_SVG = (
    '<svg class="flag" viewBox="0 0 28 20" aria-hidden="true">'
    '<rect width="28" height="20" rx="2" fill="#009B3A"/>'
    '<polygon points="14,2.2 25.2,10 14,17.8 2.8,10" fill="#FFDF00"/>'
    '<circle cx="14" cy="10" r="4.3" fill="#002776"/>'
    '<path d="M10.1,9.3 Q14,8.0 18.0,10.7" fill="none" stroke="#FFFFFF" stroke-width="0.9"/>'
    '</svg>'
)

FLAG_US_SVG = (
    '<svg class="flag" viewBox="0 0 28 20" aria-hidden="true">'
    '<rect width="28" height="20" rx="2" fill="#FFFFFF"/>'
    '<rect y="0" width="28" height="1.54" fill="#B22234"/>'
    '<rect y="3.08" width="28" height="1.54" fill="#B22234"/>'
    '<rect y="6.16" width="28" height="1.54" fill="#B22234"/>'
    '<rect y="9.24" width="28" height="1.54" fill="#B22234"/>'
    '<rect y="12.32" width="28" height="1.54" fill="#B22234"/>'
    '<rect y="15.40" width="28" height="1.54" fill="#B22234"/>'
    '<rect y="18.46" width="28" height="1.54" fill="#B22234"/>'
    '<rect width="12.2" height="10.78" rx="1" fill="#3C3B6E"/>'
    '<g fill="#FFFFFF">'
    '<circle cx="2.2" cy="2.2" r="0.65"/><circle cx="4.8" cy="2.2" r="0.65"/><circle cx="7.4" cy="2.2" r="0.65"/><circle cx="10.0" cy="2.2" r="0.65"/>'
    '<circle cx="3.5" cy="4.3" r="0.65"/><circle cx="6.1" cy="4.3" r="0.65"/><circle cx="8.7" cy="4.3" r="0.65"/>'
    '<circle cx="2.2" cy="6.4" r="0.65"/><circle cx="4.8" cy="6.4" r="0.65"/><circle cx="7.4" cy="6.4" r="0.65"/><circle cx="10.0" cy="6.4" r="0.65"/>'
    '<circle cx="3.5" cy="8.5" r="0.65"/><circle cx="6.1" cy="8.5" r="0.65"/><circle cx="8.7" cy="8.5" r="0.65"/>'
    '</g></svg>'
)


def render_quiz_page() -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>Diagnóstico do seu ambiente | Mariana Sá — Arquitetura e Interiores</title>
  <meta name="description" content="Responda poucos toques rápidos e descubra se o seu espaço pede Consultoria de Decoração sem obra ou Projeto de Interiores." />
  <meta name="robots" content="noindex, follow" />
  <meta name="theme-color" content="#FAF7F2" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="icon" type="image/x-icon" href="/favicon.ico" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />

  <!-- Google Tag Manager -->
  <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>
  <!-- Meta Pixel -->
  <script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','{META_PIXEL_ID}');fbq('track','PageView');</script>
  <!-- Raio-X Universal + Microsoft Clarity -->
  <script src="/js/raiox.js"></script>

  <style>
    :root{{
      --bg:#F3EFE8;--surface:#FFFFFF;--card:#FAF7F2;--fg:#231E1A;--muted:#6B6056;
      --olive:#4E663D;--olive-h:#3E5230;--wa:#1F8E4D;--wa-h:#18733D;--border:#E3DCD4;
    }}
    *{{box-sizing:border-box;margin:0;padding:0}}
    html,body{{height:100%;font-family:'DM Sans',system-ui,-apple-system,sans-serif;background:var(--bg);color:var(--fg);-webkit-font-smoothing:antialiased}}
    body{{display:flex;align-items:center;justify-content:center;padding:16px}}
    .shell{{
      width:100%;max-width:470px;height:min(92svh,740px);
      background:var(--surface);border:1px solid var(--border);border-radius:18px;
      display:flex;flex-direction:column;overflow:hidden;
      box-shadow:0 20px 56px rgba(35,30,26,.10);
    }}
    @media(max-width:520px){{
      body{{padding:0;background:var(--surface)}}
      .shell{{height:100svh;max-width:100%;border:0;border-radius:0;box-shadow:none}}
    }}
    .top{{
      display:flex;align-items:center;gap:12px;padding:13px 16px;
      border-bottom:1px solid var(--border);background:var(--surface);flex-shrink:0;
    }}
    .av{{position:relative;flex-shrink:0}}
    .av img{{
      width:46px;height:46px;border-radius:50%;object-fit:cover;
      object-position:center 22%;display:block;border:1.5px solid #E8E1D8;
    }}
    .av i{{position:absolute;right:0;bottom:0;width:12px;height:12px;border-radius:50%;background:#22C55E;border:2px solid #fff}}
    .who{{flex:1;min-width:0}}
    .who b{{display:block;font-size:15.5px;font-weight:700;line-height:1.2;color:var(--fg)}}
    .who span{{display:block;font-size:12.5px;color:var(--muted);margin-top:2px}}
    .step-lbl{{font-size:12px;font-weight:700;color:var(--olive);background:#EEF3E9;padding:5px 10px;border-radius:999px;white-space:nowrap}}
    .pbar{{height:3px;background:#ECE6DD;flex-shrink:0}}
    .pbar>div{{height:100%;width:20%;background:var(--olive);transition:width .28s ease}}
    .chat{{
      flex:1;overflow-y:auto;padding:16px 15px 20px;background:#FAF7F2;
      display:flex;flex-direction:column;gap:11px;
    }}
    .intro-card{{
      background:#FFFFFF;border:1px solid var(--border);border-radius:14px;
      overflow:hidden;box-shadow:0 4px 16px rgba(35,30,26,.04);flex-shrink:0;
    }}
    .intro-banner{{position:relative;height:122px;overflow:hidden;background:#ECE5DC}}
    .intro-banner img{{width:100%;height:100%;object-fit:cover;object-position:center 55%;display:block}}
    .intro-banner::after{{
      content:"";position:absolute;inset:0;
      background:linear-gradient(180deg, rgba(35,30,26,0) 35%, rgba(35,30,26,.65) 100%);
    }}
    .intro-tag{{
      position:absolute;left:12px;right:12px;bottom:10px;z-index:2;
      font-size:11px;font-weight:600;letter-spacing:.03em;color:#FAF7F2;line-height:1.25;
    }}
    .intro-body{{padding:13px 14px;display:flex;align-items:center;gap:12px}}
    .intro-body img{{
      width:52px;height:52px;border-radius:50%;object-fit:cover;
      object-position:center 22%;flex-shrink:0;border:2px solid #F0EAE1;
    }}
    .intro-body h1{{
      font-family:'Cormorant Garamond',Georgia,serif;font-size:21px;line-height:1.15;
      color:var(--fg);margin-bottom:3px;font-weight:700;
    }}
    .intro-body p{{font-size:12.5px;color:var(--muted);line-height:1.35}}
    .msg{{
      max-width:90%;padding:12px 14px;border-radius:16px;font-size:14.5px;line-height:1.45;
      animation:fadeUp .2s ease;
    }}
    @keyframes fadeUp{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:translateY(0)}}}}
    .msg.bot{{
      align-self:flex-start;background:#FFFFFF;color:var(--fg);
      border:1px solid var(--border);border-bottom-left-radius:4px;
    }}
    .msg.user{{
      align-self:flex-end;background:var(--olive);color:#FAF7F2;
      border-bottom-right-radius:4px;font-weight:500;
      display:inline-flex;align-items:center;gap:8px;
    }}
    .msg b{{font-weight:700}}
    .resumo-card{{
      background:#FFFFFF;border:1px solid rgba(78,102,61,.32);border-left:4px solid var(--olive);
      border-radius:12px;padding:14px;font-size:14px;line-height:1.5;max-width:96%;
    }}
    .resumo-card h3{{font-family:'Cormorant Garamond',Georgia,serif;font-size:22px;margin-bottom:6px;color:var(--fg)}}
    .resumo-card ul{{margin:8px 0 0 18px;color:#3A332C}}
    .resumo-card li{{margin-bottom:4px}}
    .dock{{
      padding:13px 15px calc(13px + env(safe-area-inset-bottom));
      border-top:1px solid var(--border);background:var(--surface);flex-shrink:0;
    }}
    .opts{{display:grid;grid-template-columns:1fr 1fr;gap:9px}}
    .opts.single{{grid-template-columns:1fr}}
    .opt{{
      appearance:none;border:1.5px solid #D5CEC4;background:#FFFFFF;color:var(--fg);
      font-family:inherit;font-size:14px;font-weight:600;padding:13px 12px;
      border-radius:11px;cursor:pointer;text-align:center;line-height:1.25;
      display:inline-flex;align-items:center;justify-content:center;gap:8px;
      transition:border-color .15s,background .15s,transform .1s;
    }}
    .opt:hover{{border-color:var(--olive);background:#F4F7F0}}
    .opt:active{{transform:scale(.98)}}
    .opt.full{{grid-column:1 / -1}}
    .flag{{width:22px;height:16px;border-radius:2px;flex-shrink:0;box-shadow:0 1px 2px rgba(0,0,0,.15)}}
    .wa-btn{{
      display:flex;align-items:center;justify-content:center;gap:10px;width:100%;
      background:var(--wa);color:#FFFFFF;text-decoration:none;font-size:15.5px;font-weight:700;
      padding:15px 18px;border-radius:12px;border:0;cursor:pointer;
      box-shadow:0 8px 20px rgba(31,142,77,.25);transition:background .15s;
    }}
    .wa-btn:hover{{background:var(--wa-h)}}
    .wa-btn svg{{width:20px;height:20px;flex-shrink:0}}
    .sub-foot{{
      display:flex;align-items:center;justify-content:space-between;gap:10px;
      margin-top:10px;font-size:12px;color:var(--muted);
    }}
    .restart{{background:none;border:0;color:var(--muted);font:inherit;font-size:12px;text-decoration:underline;cursor:pointer}}
  </style>
<script src="/js/medidor.js" defer></script>
</head>
<body>
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>

  <main class="shell" aria-label="Diagnóstico rápido de arquitetura e interiores">
    <header class="top">
      <div class="av">
        <img src="/assets/mariana-contato-DjjSoLk5.jpg" alt="Mariana Sá — Arquiteta e Urbanista" width="46" height="46" />
        <i aria-hidden="true"></i>
      </div>
      <div class="who">
        <b>Mariana Sá · Arquiteta</b>
        <span id="subTitle">Online agora · +150 projetos entregues</span>
      </div>
      <span class="step-lbl" id="stepLbl">1 de 4</span>
    </header>
    <div class="pbar"><div id="pFill"></div></div>

    <section class="chat" id="chat" aria-live="polite">
      <div class="intro-card">
        <div class="intro-banner">
          <img src="/assets/hero-bg-CFqURGBZ.jpg" alt="Ambiente projetado por Mariana Sá Arquitetura" />
          <span class="intro-tag">+150 projetos entregues · 98% de satisfação · 100% online</span>
        </div>
        <div class="intro-body">
          <img src="/assets/mariana-contato-DjjSoLk5.jpg" alt="Mariana Sá" width="52" height="52" />
          <div>
            <h1>Diagnóstico do seu espaço</h1>
            <p>Toque nas opções abaixo para receber a indicação certa para o seu ambiente — sem digitar nada.</p>
          </div>
        </div>
      </div>
    </section>

    <div class="dock">
      <div class="opts" id="opts"></div>
      <div class="sub-foot">
        <span id="footHint">Leva ~20 segundos · sem digitação</span>
        <span id="footRight">100% online</span>
      </div>
    </div>
  </main>

  <script>
  (function(){{
    var TINTIM = "{TINTIM_URL}";
    var FLAG_BR = '{FLAG_BR_SVG}';
    var FLAG_US = '{FLAG_US_SVG}';

    var rx = window.MSRaioX || {{
      abQuiz: "4p",
      ctx: {{ab_dest: "quiz", utm_content: "", utm_campaign: ""}},
      sendResp: function(){{}},
      sendFunil: function(){{}},
      sendFim: function(){{}},
      sendWa: function(){{}},
      setClarityTag: function(){{}}
    }};

    var qs = new URLSearchParams(window.location.search);
    var variant = rx.abQuiz; // "4p" (sem investimento) ou "5p" (com investimento)
    var destino = (rx.ctx && rx.ctx.ab_dest) || "quiz";
    var adContent = (rx.ctx && rx.ctx.utm_content) || "";
    var adCampaign = ((rx.ctx && rx.ctx.utm_campaign) || "").toLowerCase();
    var contentLow = adContent.toLowerCase();
    var forcedLocal = (qs.get("local") || "").toLowerCase();

    // Se veio de campanha EUA ou Brasil (ou ?local=br|eua), pula a pergunta de país automaticamente!
    var detectedLocal = "";
    if (forcedLocal === "eua" || forcedLocal === "us" || adCampaign.indexOf("eua") !== -1 || contentLow.indexOf("eua") !== -1) {{
      detectedLocal = "Estados Unidos";
    }} else if (forcedLocal === "br" || adCampaign.indexOf("br_") !== -1 || contentLow.indexOf("br_") !== -1 || adCampaign.indexOf("brasil") !== -1) {{
      detectedLocal = "Brasil";
    }}

    var askCountry = !detectedLocal;
    var baseCount = variant === "5p" ? 4 : 3;
    var totalSteps = baseCount + (askCountry ? 1 : 0);
    var funnelName = "quiz_" + variant;

    rx.sendResp("ab_quiz", variant);
    rx.sendFunil(funnelName, "abriu");
    rx.setClarityTag("etapa_quiz", "inicio");

    var chatEl = document.getElementById("chat");
    var optsEl = document.getElementById("opts");
    var stepLbl = document.getElementById("stepLbl");
    var pFill = document.getElementById("pFill");
    var footHint = document.getElementById("footHint");
    var footRight = document.getElementById("footRight");
    var subTitle = document.getElementById("subTitle");

    if (detectedLocal === "Estados Unidos") {{
      subTitle.textContent = "Online agora · Atendimento em português nos EUA";
    }} else if (detectedLocal === "Brasil") {{
      subTitle.textContent = "Online agora · Atendimento para todo o Brasil";
    }}

    var state = {{local: detectedLocal, objetivo:"", servico:"consultoria", ambiente:"", prazo:"", investimento:""}};

    function scrollBottom(){{
      requestAnimationFrame(function(){{
        chatEl.scrollTop = chatEl.scrollHeight;
        setTimeout(function(){{ chatEl.scrollTop = chatEl.scrollHeight; }}, 80);
      }});
    }}
    function addMsg(html, who){{
      var div = document.createElement("div");
      div.className = "msg " + who;
      div.innerHTML = html;
      chatEl.appendChild(div);
      scrollBottom();
    }}
    function setProgress(n){{
      if (n <= totalSteps) {{
        stepLbl.textContent = n + " de " + totalSteps;
        pFill.style.width = Math.round((n / (totalSteps + 0.5)) * 100) + "%";
      }} else {{
        stepLbl.textContent = "Pronto!";
        pFill.style.width = "100%";
      }}
    }}
    function renderOptions(list, singleCol){{
      optsEl.className = singleCol ? "opts single" : "opts";
      optsEl.innerHTML = "";
      list.forEach(function(item){{
        var b = document.createElement("button");
        b.type = "button";
        b.className = "opt" + (item.full ? " full" : "");
        if (item.html) b.innerHTML = item.html;
        else b.textContent = item.label;
        b.onclick = function(){{ item.onClick(); }};
        optsEl.appendChild(b);
      }});
    }}

    function trackStep(step, val){{
      rx.sendResp(step, val);
      rx.sendFunil(funnelName, step);
      rx.setClarityTag("etapa_quiz", step);
    }}

    function stepOffset(idx){{ return idx + (askCountry ? 1 : 0); }}

    function startFlow(){{
      if (askCountry) {{
        setProgress(1);
        addMsg("Oi! Em <b>" + totalSteps + " toques rápidos</b> eu te indico o melhor caminho para o seu espaço.<br><br>Primeiro: <b>onde fica o imóvel?</b>", "bot");
        renderOptions([
          {{html: FLAG_BR + "<span>Brasil</span>", onClick:function(){{ pickLocal("Brasil"); }}}},
          {{html: FLAG_US + "<span>Estados Unidos</span>", onClick:function(){{ pickLocal("Estados Unidos"); }}}}
        ]);
      }} else {{
        rx.sendResp("local", detectedLocal);
        var saudacao = detectedLocal === "Estados Unidos"
          ? "Oi! Atendo brasileiros em todos os estados dos EUA, 100% online em português. Em <b>" + totalSteps + " toques rápidos</b> eu te indico o melhor serviço para o seu espaço."
          : "Oi! Em <b>" + totalSteps + " toques rápidos</b> eu te indico o melhor serviço para o seu espaço — sem precisar digitar nada.";
        addMsg(saudacao, "bot");
        askObjetivo();
      }}
    }}

    function pickLocal(val){{
      state.local = val;
      addMsg((val === "Brasil" ? FLAG_BR : FLAG_US) + "<span>" + val + "</span>", "user");
      trackStep("local", val);
      askObjetivo();
    }}

    function askObjetivo(){{
      setProgress(stepOffset(1));
      addMsg("Qual é o seu objetivo hoje?", "bot");
      renderOptions([
        {{label:"Decorar sem obra", onClick:function(){{ pickObj("Decorar sem obra", "consultoria"); }}}},
        {{label:"Casa ou apê novo", onClick:function(){{ pickObj("Casa ou apartamento novo", "consultoria"); }}}},
        {{label:"Vou reformar ou construir", full:true, onClick:function(){{ pickObj("Reformar ou construir", "projeto"); }}}}
      ]);
    }}

    function pickObj(label, serv){{
      state.objetivo = label;
      state.servico = serv;
      addMsg(label, "user");
      trackStep("momento", label);
      setProgress(stepOffset(2));
      addMsg("Qual ambiente você quer transformar agora?", "bot");
      renderOptions([
        {{label:"Sala", onClick:function(){{ pickAmb("Sala"); }}}},
        {{label:"Quarto / Suíte", onClick:function(){{ pickAmb("Quarto / Suíte"); }}}},
        {{label:"Cozinha / Gourmet", onClick:function(){{ pickAmb("Cozinha / Área gourmet"); }}}},
        {{label:"2 ou mais ambientes", onClick:function(){{ pickAmb("2 ou mais ambientes"); }}}}
      ]);
    }}

    function pickAmb(val){{
      state.ambiente = val;
      addMsg(val, "user");
      trackStep("ambiente", val);
      setProgress(stepOffset(3));
      addMsg("Para quando você pretende começar?", "bot");
      renderOptions([
        {{label:"Este mês", onClick:function(){{ pickPrazo("Este mês"); }}}},
        {{label:"Nos próximos 3 meses", onClick:function(){{ pickPrazo("Em até 3 meses"); }}}},
        {{label:"Só pesquisando ideias", full:true, onClick:function(){{ pickPrazo("Só pesquisando ideias"); }}}}
      ]);
    }}

    function pickPrazo(val){{
      state.prazo = val;
      addMsg(val, "user");
      trackStep("prazo", val);
      if (variant === "4p") {{
        finishQuiz("");
        return;
      }}
      setProgress(stepOffset(4));
      var isUS = state.local === "Estados Unidos";
      addMsg("Última pergunta: para direcionar o plano no tamanho certo, <b>qual faixa você planeja investir nesse ambiente</b> (móveis, decoração ou reforma)?", "bot");
      var faixas = isUS
        ? ["Até US$ 1.500", "US$ 1.500 a US$ 5.000", "US$ 5.000 a US$ 15.000", "Mais de US$ 15.000", "Ainda não defini"]
        : ["Até R$ 2 mil", "R$ 2 mil a R$ 8 mil", "R$ 8 mil a R$ 20 mil", "Mais de R$ 20 mil", "Ainda não defini"];
      renderOptions(faixas.map(function(f, idx){{
        return {{label: f, full: idx === faixas.length - 1, onClick: function(){{
          addMsg(f, "user");
          trackStep("invest", f);
          finishQuiz(f);
        }}}};
      }}));
    }}

    function finishQuiz(faixa){{
      state.investimento = faixa;
      rx.sendFim("completou_" + variant);
      rx.sendFunil(funnelName, "completou");
      rx.sendFunil("lab_" + destino, "completou");
      rx.setClarityTag("etapa_quiz", "completou");
      setProgress(totalSteps + 1);

      var isProj = state.servico === "projeto";
      var isUS = state.local === "Estados Unidos";
      var isPrazoQuente = state.prazo === "Este mês" || state.prazo === "Em até 3 meses";
      var isFaixaMinima = faixa === "Até R$ 2 mil" || faixa === "Até US$ 1.500";
      var qualificado = variant === "5p" ? (isPrazoQuente && !isFaixaMinima) : isPrazoQuente;

      var tituloServ = isProj ? "Projeto de Interiores Online" : "Consultoria de Decoração Online";
      var itens = isProj
        ? [
            "Layout completo, mobiliário, cores, iluminação e revestimentos",
            "2 rodadas de revisão para ficar exatamente do seu jeito",
            "Atendimento 100% online" + (isUS ? " em português para os EUA" : " para todo o Brasil")
          ]
        : [
            "Guia completo em PDF com moodboard e paleta de cores",
            "Layout com o lugar e a medida certa de cada móvel" + (isUS ? " (ft/in ou metros)" : ""),
            "Lista de compras com loja, medida e link" + (isUS ? " para lojas nos EUA" : "") + " + 1 rodada de ajuste"
          ];

      var card = document.createElement("div");
      card.className = "resumo-card";
      card.innerHTML =
        "<h3>Indicação para o seu espaço: " + tituloServ + "</h3>" +
        "<p>Pelo que você marcou (<b>" + state.ambiente + "</b> · " + state.local + "), esse formato resolve sem compras erradas:</p>" +
        "<ul>" + itens.map(function(x){{ return "<li>" + x + "</li>"; }}).join("") + "</ul>";
      chatEl.appendChild(card);
      addMsg("Seu resumo já está pronto! Toque no botão abaixo para abrir o WhatsApp — eu te explico como funciona e envio sua proposta personalizada por lá.", "bot");
      scrollBottom();

      var refTag = "[ref:" + destino + "|" + variant + (adContent ? "|" + adContent : "") + "]";
      var msgLines = [
        "Oi, Mariana! Fiz o diagnóstico rápido no site e quero saber da " + tituloServ + ".",
        "",
        "• Imóvel: " + state.local,
        "• Objetivo: " + state.objetivo,
        "• Ambiente: " + state.ambiente,
        "• Prazo: " + state.prazo
      ];
      if (faixa) msgLines.push("• Faixa prevista no ambiente: " + faixa);
      msgLines.push("", "Como funciona e qual o investimento para o meu caso?", refTag);
      var waUrl = TINTIM + "?text=" + encodeURIComponent(msgLines.join("\\n"));

      optsEl.className = "opts single";
      optsEl.innerHTML =
        '<a class="wa-btn" id="waFinal" href="' + waUrl + '" target="_blank" rel="noopener noreferrer">' +
        '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3z"/></svg>' +
        '<span>Continuar no WhatsApp com meu resumo</span></a>';

      footHint.innerHTML = '<button type="button" class="restart" id="btnRestart">Refazer respostas</button>';
      footRight.textContent = "Resumo pronto";

      document.getElementById("btnRestart").onclick = function(){{
        var intro = chatEl.querySelector(".intro-card");
        chatEl.innerHTML = "";
        if (intro) chatEl.appendChild(intro);
        footHint.textContent = "Leva ~20 segundos · sem digitação";
        footRight.textContent = "100% online";
        startFlow();
      }};

      document.getElementById("waFinal").addEventListener("click", function(){{
        rx.sendWa();
        rx.sendFunil(funnelName, qualificado ? "wa_qualificado" : "wa_morno");
        rx.sendFunil("lab_" + destino, qualificado ? "wa_qualificado" : "wa_morno");
        rx.setClarityTag("etapa_quiz", qualificado ? "wa_qualificado" : "wa_morno");
        if (typeof fbq === "function") {{
          fbq("track", "Lead", {{content_name: tituloServ, content_category: state.local, ab_variant: variant, ab_dest: destino}});
          if (qualificado) {{
            var mult = state.ambiente === "2 ou mais ambientes" ? 2 : 1;
            var baseVal = isProj ? 950 : 450;
            fbq("trackCustom", "LeadPronto", {{value: baseVal * mult, currency: "BRL", num_items: mult, ab_variant: variant, ab_dest: destino}});
          }}
        }}
      }});
    }}

    startFlow();
  }})();
  </script>
</body>
</html>
"""
