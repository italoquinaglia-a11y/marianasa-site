"""Gera a página ultraleve /quiz/ integrada ao Raio-X universal (/js/raiox.js) e Microsoft Clarity (zu90a8xwnv).
Teste A/B automático 50/50:
  - Variante 4p: 4 toques (País -> Objetivo -> Ambiente -> Prazo) SEM pergunta de investimento
  - Variante 5p: 5 toques (País -> Objetivo -> Ambiente -> Prazo -> Faixa de investimento)
Sem atalho "ir direto ao WhatsApp" na tela (100% passam pelo filtro).
"""

SITE_URL = "https://marianasa.arq.br"
GTM_ID = "GTM-MCNJTSXH"
META_PIXEL_ID = "4834732430087891"
TINTIM_URL = "https://tintim.link/whatsapp/5a9dccd9-df42-4b1f-b3a4-5c04256cd5d3/d4f36330-9a74-4cbf-a2e3-d4172e105b87"


def render_quiz_page() -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>Diagnóstico rápido do seu ambiente | Mariana Sá — Arquitetura e Interiores</title>
  <meta name="description" content="Responda perguntas rápidas de 1 toque e descubra se o seu espaço pede Consultoria de Decoração sem obra ou Projeto de Interiores." />
  <meta name="robots" content="noindex, follow" />
  <meta name="theme-color" content="#FAF7F2" />
  <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
  <link rel="icon" type="image/x-icon" href="/favicon.ico" />
  <link rel="apple-touch-icon" href="/apple-touch-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />

  <!-- Google Tag Manager -->
  <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>
  <!-- Meta Pixel -->
  <script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','{META_PIXEL_ID}');fbq('track','PageView');</script>
  <!-- Raio-X Universal + Microsoft Clarity -->
  <script src="/js/raiox.js"></script>

  <style>
    :root{{
      --bg:#FAF7F2;--surface:#FFFFFF;--card:#F4EFE7;--fg:#231E1A;--muted:#6B6056;
      --olive:#4E663D;--olive-h:#3E5230;--wa:#1F8E4D;--wa-h:#18733D;--border:#E3DCD4;
    }}
    *{{box-sizing:border-box;margin:0;padding:0}}
    html,body{{height:100%;font-family:'DM Sans',system-ui,-apple-system,sans-serif;background:var(--bg);color:var(--fg);-webkit-font-smoothing:antialiased}}
    body{{display:flex;align-items:center;justify-content:center;padding:12px}}
    .shell{{
      width:100%;max-width:460px;height:min(94svh,760px);
      background:var(--surface);border:1px solid var(--border);border-radius:18px;
      display:flex;flex-direction:column;overflow:hidden;
      box-shadow:0 18px 48px rgba(35,30,26,.09);
    }}
    @media(max-width:520px){{
      body{{padding:0;background:var(--surface)}}
      .shell{{height:100svh;max-width:100%;border:0;border-radius:0;box-shadow:none}}
    }}
    .top{{
      display:flex;align-items:center;gap:12px;padding:14px 16px;
      border-bottom:1px solid var(--border);background:var(--surface);flex-shrink:0;
    }}
    .av{{position:relative;flex-shrink:0}}
    .av img{{width:42px;height:42px;border-radius:50%;object-fit:cover;display:block}}
    .av i{{position:absolute;right:0;bottom:0;width:11px;height:11px;border-radius:50%;background:#22C55E;border:2px solid #fff}}
    .who{{flex:1;min-width:0}}
    .who b{{display:block;font-size:15px;font-weight:700;line-height:1.2}}
    .who span{{display:block;font-size:12.5px;color:var(--muted)}}
    .step-lbl{{font-size:12px;font-weight:600;color:var(--olive);background:#EEF3E9;padding:4px 9px;border-radius:999px;white-space:nowrap}}
    .pbar{{height:3px;background:#ECE6DD;flex-shrink:0}}
    .pbar>div{{height:100%;width:20%;background:var(--olive);transition:width .28s ease}}
    .chat{{
      flex:1;overflow-y:auto;padding:16px 14px 20px;background:#FAF7F2;
      display:flex;flex-direction:column;gap:10px;
    }}
    .msg{{
      max-width:88%;padding:12px 14px;border-radius:16px;font-size:14.5px;line-height:1.45;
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
    }}
    .msg b{{font-weight:700}}
    .resumo-card{{
      background:#FFFFFF;border:1px solid rgba(78,102,61,.32);border-left:4px solid var(--olive);
      border-radius:12px;padding:14px;font-size:14px;line-height:1.5;max-width:94%;
    }}
    .resumo-card h3{{font-family:'Cormorant Garamond',Georgia,serif;font-size:22px;margin-bottom:6px;color:var(--fg)}}
    .resumo-card ul{{margin:8px 0 0 18px;color:#3A332C}}
    .resumo-card li{{margin-bottom:4px}}
    .dock{{
      padding:12px 14px calc(12px + env(safe-area-inset-bottom));
      border-top:1px solid var(--border);background:var(--surface);flex-shrink:0;
    }}
    .opts{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}
    .opts.single{{grid-template-columns:1fr}}
    .opt{{
      appearance:none;border:1.5px solid #D5CEC4;background:#FFFFFF;color:var(--fg);
      font-family:inherit;font-size:14px;font-weight:600;padding:12px 12px;
      border-radius:11px;cursor:pointer;text-align:center;line-height:1.25;
      transition:border-color .15s,background .15s,transform .1s;
    }}
    .opt:hover{{border-color:var(--olive);background:#F4F7F0}}
    .opt:active{{transform:scale(.98)}}
    .opt.full{{grid-column:1 / -1}}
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
</head>
<body>
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>

  <main class="shell" aria-label="Diagnóstico rápido de arquitetura e interiores">
    <header class="top">
      <div class="av">
        <img src="/assets/mariana-sobre-CIRpS4XB.jpg" alt="Atendimento Mariana Sá Arquitetura" width="42" height="42" />
        <i aria-hidden="true"></i>
      </div>
      <div class="who">
        <b>Atendimento Online · Arquitetura</b>
        <span>Online agora · Brasil e EUA</span>
      </div>
      <span class="step-lbl" id="stepLbl">1 de 4</span>
    </header>
    <div class="pbar"><div id="pFill"></div></div>

    <section class="chat" id="chat" aria-live="polite"></section>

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
    var rx = window.MSRaioX || {{
      abQuiz: "4p",
      ctx: {{ab_dest: "quiz", utm_content: ""}},
      sendResp: function(){{}},
      sendFunil: function(){{}},
      sendFim: function(){{}},
      sendWa: function(){{}},
      setClarityTag: function(){{}}
    }};

    var variant = rx.abQuiz; // "4p" ou "5p"
    var destino = (rx.ctx && rx.ctx.ab_dest) || "quiz";
    var adContent = (rx.ctx && rx.ctx.utm_content) || "";
    var totalSteps = variant === "5p" ? 5 : 4;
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

    var state = {{local:"", objetivo:"", servico:"consultoria", ambiente:"", prazo:"", investimento:""}};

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
        b.textContent = item.label;
        b.onclick = function(){{ item.onClick(); }};
        optsEl.appendChild(b);
      }});
    }}

    function trackStep(step, val){{
      rx.sendResp(step, val);
      rx.sendFunil(funnelName, step);
      rx.setClarityTag("etapa_quiz", step);
    }}

    function askLocal(){{
      setProgress(1);
      addMsg("Oi! Em <b>" + totalSteps + " toques rápidos</b> eu te indico o melhor serviço para o seu espaço — sem precisar digitar nada.<br><br>Primeiro: <b>onde fica o imóvel?</b>", "bot");
      renderOptions([
        {{label:"🇧🇷 No Brasil", onClick:function(){{ pickLocal("Brasil"); }}}},
        {{label:"🇺🇸 Nos Estados Unidos", onClick:function(){{ pickLocal("Estados Unidos"); }}}}
      ]);
    }}

    function pickLocal(val){{
      state.local = val;
      addMsg(val === "Brasil" ? "No Brasil" : "Nos Estados Unidos", "user");
      trackStep("local", val);
      setProgress(2);
      addMsg("Perfeito! E qual é o seu objetivo hoje?", "bot");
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
      setProgress(3);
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
      setProgress(4);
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
      setProgress(5);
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
      addMsg("Seu resumo já está pronto! Toque no botão abaixo para abrir o WhatsApp — a arquiteta explica como funciona e envia sua proposta personalizada por lá.", "bot");
      scrollBottom();

      var refTag = "[ref:" + destino + "|" + variant + (adContent ? "|" + adContent : "") + "]";
      var msgLines = [
        "Oi! Fiz o diagnóstico rápido no site e quero saber da " + tituloServ + ".",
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
        chatEl.innerHTML = "";
        footHint.textContent = "Leva ~20 segundos · sem digitação";
        footRight.textContent = "100% online";
        askLocal();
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

    askLocal();
  }})();
  </script>
</body>
</html>
"""
