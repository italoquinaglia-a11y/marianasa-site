"""Gerador estático de SEO + GEO para marianasa.arq.br (Mariana Sá — Arquitetura e Interiores).
Uso: python3 seo_build.py
Gera:
  - /blog/index.html e /blog/<slug>/index.html (8 guias SEO + GEO com design editorial da marca)
  - /sitemap.xml
  - /robots.txt (Google, Bing e crawlers de IA + Sitemap + proteção /crm e /login)
  - /llms.txt e /llms-full.txt (padrão GEO para ChatGPT, Claude, Perplexity e Gemini)
  - Atualiza /index.html e /404.html corrigindo canonical (marianasa.arq.br), OG/Twitter,
    JSON-LD @graph completo e HTML semântico pré-renderizado dentro de #root (substituído pelo React).
"""

import json
import re
from pathlib import Path
from blog_posts import DATE_LABEL, DATE_PUB, POSTS
from landing_pages import LANDINGS
from quiz_page import render_quiz_page

ROOT = Path(__file__).parent
SITE_URL = "https://marianasa.arq.br"
INDEXNOW_KEY = "8f4c2a9b7e1d4c6a9b3f5e2d8a1c7b4e"
OG_IMG = f"{SITE_URL}/assets/hero-bg-CFqURGBZ.jpg"
AUTHOR_IMG = f"{SITE_URL}/assets/mariana-sobre-CIRpS4XB.jpg"
GTM_ID = "GTM-MCNJTSXH"
META_PIXEL_ID = "4834732430087891"
PHONE_DISPLAY = "+55 84 99900-9158"
PHONE_SCHEMA = "+5584999009158"
EMAIL = "arquitetamarianasa@gmail.com"
INSTAGRAM_URL = "https://www.instagram.com/arquitetamarianasa"

HOME_FAQ = [
    (
        "A consultoria pode ser feita online?",
        "Sim! Realizamos consultoria 100% online para todo o Brasil e para brasileiros nos Estados Unidos. Utilizamos videochamada, fotos e plantas ou medidas aproximadas para entender seu espaço e entregar orientações completas — onde quer que você esteja.",
    ),
    (
        "Qual o prazo médio de um projeto?",
        "A consultoria é entregue em até 15 dias úteis. Projetos de interiores levam de 30 a 60 dias, e projetos arquitetônicos entre 60 e 120 dias, dependendo da complexidade. Prazos são alinhados no briefing inicial.",
    ),
    (
        "Como são definidos os valores?",
        "Cada projeto é único, por isso os valores são personalizados conforme metragem, complexidade e serviço escolhido. Após o briefing inicial (gratuito), enviamos uma proposta detalhada sem compromisso.",
    ),
    (
        "O que preciso enviar para começar?",
        "Para uma avaliação inicial, envie fotos do ambiente, planta baixa (se tiver), medidas aproximadas e suas referências de estilo. Não se preocupe em ter tudo perfeito — orientamos você nesse processo.",
    ),
    (
        "Vocês atendem em qualquer cidade?",
        "Sim! Nosso atendimento é online para todo o Brasil e também para brasileiros nos EUA. Realizamos projetos completos à distância com a mesma qualidade. Para acompanhamento de obra presencial em Natal/RN e região, avaliamos caso a caso com visitas técnicas programadas.",
    ),
    (
        "Quais as formas de pagamento?",
        "Trabalhamos com Pix, transferência bancária e parcelamento no cartão de crédito. O pagamento é feito de forma parcelada conforme as etapas do projeto, garantindo tranquilidade para você.",
    ),
]

SERVICES = [
    (
        "Consultoria de Decoração Online",
        "Rápida, prática e sem reforma. Você envia fotos e medidas e recebe um guia em PDF com moodboard, layout com a posição de cada peça e lista de compras com loja, medida e link de cada item, com 1 rodada de ajuste e entrega em até 15 dias úteis.",
    ),
    (
        "Projeto de Interiores",
        "Otimização completa de espaços residenciais já construídos com foco em estética, conforto, funcionalidade e segurança. Inclui layout, mobiliário, cores, iluminação e revestimentos, com 2 revisões e prazo médio de 30 a 60 dias.",
    ),
    (
        "Projeto Arquitetônico",
        "Construção do zero em terreno com soluções técnicas e estéticas compatibilizadas com engenharia, paisagismo e orçamento controlado. Prazo médio de 60 a 120 dias.",
    ),
    (
        "Projetos Comerciais",
        "Reforma e planejamento de lojas, clínicas, escritórios e restaurantes com foco em lucratividade, fluxo operacional, funcionalidade e branding. Atendimento presencial em Natal/RN ou online.",
    ),
]

FONTS_HTML = (
    '<link rel="preconnect" href="https://fonts.googleapis.com" />\n'
    '    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
    '    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400&family=DM+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />'
)

ARROW_SVG = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

BLOG_CSS = """
:root{
  --bg:#FAF7F2;
  --card:#F4EFE7;
  --secondary:#ECE5DC;
  --fg:#231E1A;
  --muted:#6B6056;
  --olive:#4E663D;
  --olive-hover:#3E5230;
  --terra:#B96446;
  --border:#E3DCD4;
  --white:#FFFFFF;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{
  font-family:'DM Sans',system-ui,-apple-system,sans-serif;
  background:var(--bg);
  color:var(--fg);
  line-height:1.68;
  -webkit-font-smoothing:antialiased;
}
h1,h2,h3,.serif{
  font-family:'Cormorant Garamond',Georgia,serif;
  font-weight:600;
  line-height:1.18;
  color:var(--fg);
}
a{color:inherit}
img{max-width:100%;display:block}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
header.site-nav{
  position:sticky;top:0;z-index:50;
  background:rgba(250,247,242,.92);
  backdrop-filter:blur(10px);
  border-bottom:1px solid var(--border);
}
header.site-nav .wrap{
  display:flex;align-items:center;justify-content:space-between;
  gap:16px;height:68px;
}
.brand{
  font-family:'Cormorant Garamond',Georgia,serif;
  font-size:23px;font-weight:600;text-decoration:none;
  color:var(--fg);letter-spacing:.01em;white-space:nowrap;
}
.nav-links{display:flex;align-items:center;gap:24px}
.nav-links a.lk{
  font-size:14px;color:var(--muted);text-decoration:none;
  transition:color .2s;
}
.nav-links a.lk:hover,.nav-links a.lk.active{color:var(--fg)}
.btn{
  display:inline-flex;align-items:center;justify-content:center;gap:8px;
  background:var(--olive);color:#FAF7F2;
  font-family:'DM Sans',sans-serif;font-size:14px;font-weight:500;
  text-decoration:none;padding:11px 20px;border-radius:3px;
  border:1px solid var(--olive);transition:background .2s,transform .15s;
  white-space:nowrap;
}
.btn:hover{background:var(--olive-hover);border-color:var(--olive-hover)}
.btn-lg{padding:14px 26px;font-size:15px}
.btn-outline{
  background:transparent;color:var(--olive);border:1px solid var(--olive);
}
.btn-outline:hover{background:var(--olive);color:#FAF7F2}

.eyebrow{
  font-size:12px;font-weight:600;letter-spacing:.2em;
  text-transform:uppercase;color:var(--olive);margin-bottom:12px;
}

/* Blog Index */
.blog-hero{padding:64px 0 40px;max-width:780px}
.blog-hero h1{font-size:clamp(36px,5.2vw,54px);margin-bottom:16px}
.blog-hero p.lead{font-size:17px;color:var(--muted);max-width:660px}
.pill-row{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
.pill{
  font-size:12.5px;color:var(--muted);background:var(--card);
  border:1px solid var(--border);padding:6px 12px;border-radius:2px;
}
.bgrid{
  display:grid;grid-template-columns:repeat(2,1fr);gap:24px;
  padding:8px 0 48px;
}
.bcard{
  display:flex;flex-direction:column;text-decoration:none;
  background:var(--white);border:1px solid var(--border);
  border-radius:3px;overflow:hidden;
  transition:border-color .2s,transform .2s,box-shadow .2s;
}
.bcard:hover{
  border-color:rgba(78,102,61,.45);
  transform:translateY(-2px);
  box-shadow:0 12px 30px rgba(35,30,26,.06);
}
.bcard-img{width:100%;aspect-ratio:16/10;object-fit:cover;background:var(--secondary)}
.bcard-body{padding:24px;display:flex;flex-direction:column;gap:10px;flex:1}
.bmeta{
  display:flex;align-items:center;gap:8px;flex-wrap:wrap;
  font-size:12px;color:var(--muted);
}
.btag{
  font-size:11px;font-weight:600;letter-spacing:.12em;
  text-transform:uppercase;color:var(--olive);
  background:rgba(78,102,61,.1);padding:4px 9px;border-radius:2px;
}
.bcard h2{font-size:26px;line-height:1.22}
.bcard p{font-size:14.5px;color:var(--muted);flex:1}
.bcard .more{
  display:inline-flex;align-items:center;gap:6px;margin-top:6px;
  font-size:14px;font-weight:600;color:var(--olive);
}

/* Article */
.art{max-width:780px;margin:0 auto;padding:36px 20px 72px}
.crumb{font-size:13px;color:var(--muted);margin-bottom:18px}
.crumb a{text-decoration:none;border-bottom:1px solid transparent}
.crumb a:hover{color:var(--fg);border-bottom-color:var(--border)}
.art h1{font-size:clamp(34px,5vw,48px);margin:14px 0 14px}
.art .sub{font-size:17.5px;color:var(--muted);margin-bottom:22px}
.byline{
  display:flex;align-items:center;gap:14px;
  padding:14px 0;margin-bottom:24px;
  border-top:1px solid var(--border);border-bottom:1px solid var(--border);
}
.byline img{width:46px;height:46px;flex-shrink:0;border-radius:50%;object-fit:cover;object-position:center 22%}
.byline b{display:block;font-size:15px;color:var(--fg)}
.byline span{font-size:13px;color:var(--muted)}
.cover-wrap{
  margin:0 0 28px;border-radius:3px;overflow:hidden;
  border:1px solid var(--border);background:var(--secondary);
}
.cover-wrap img{width:100%;aspect-ratio:16/9;object-fit:cover}
.tldr{
  background:var(--card);border:1px solid var(--border);
  border-left:3px solid var(--olive);border-radius:3px;
  padding:22px 24px;margin-bottom:28px;
}
.tldr .lbl{
  display:block;font-size:11.5px;font-weight:700;letter-spacing:.16em;
  text-transform:uppercase;color:var(--olive);margin-bottom:8px;
}
.tldr p{font-size:15.5px;color:var(--fg);margin:0}
.twrap{
  overflow-x:auto;margin:0 0 32px;
  border:1px solid var(--border);border-radius:3px;background:var(--white);
}
table.bt{width:100%;border-collapse:collapse;font-size:14.5px;min-width:520px}
table.bt th{
  text-align:left;padding:13px 16px;background:var(--secondary);
  font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;
  color:var(--fg);border-bottom:1px solid var(--border);
}
table.bt td{
  padding:13px 16px;border-bottom:1px solid var(--border);
  color:var(--fg);vertical-align:top;
}
table.bt tr:last-child td{border-bottom:0}
.art h2{font-size:clamp(26px,3.6vw,34px);margin:36px 0 14px}
.art p.p{font-size:16px;color:#332C26;margin-bottom:15px}
.art p.p b{color:var(--fg)}

.cta-box{
  background:var(--card);border:1px solid rgba(78,102,61,.3);
  border-radius:3px;padding:30px 28px;margin:34px 0;
}
.cta-box .eyebrow{margin-bottom:8px}
.cta-box h3{font-size:clamp(25px,3.4vw,32px);margin-bottom:10px}
.cta-box p{font-size:15.5px;color:var(--muted);margin-bottom:20px;max-width:600px}
.cta-actions{display:flex;flex-wrap:wrap;gap:12px;align-items:center}

details.faq-item{
  background:var(--white);border:1px solid var(--border);
  border-radius:3px;padding:18px 20px;margin-bottom:10px;
}
details.faq-item summary{
  cursor:pointer;font-weight:600;font-size:15.5px;color:var(--fg);
  list-style:none;display:flex;justify-content:space-between;align-items:center;gap:12px;
}
details.faq-item summary::-webkit-details-marker{display:none}
details.faq-item summary::after{
  content:"+";font-size:20px;color:var(--olive);font-weight:400;line-height:1;
}
details.faq-item[open] summary::after{content:"–"}
details.faq-item p{
  font-size:15px;color:var(--muted);margin-top:12px;padding-top:10px;
  border-top:1px solid var(--border);
}

.rel{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:16px}
.rel a{
  background:var(--white);border:1px solid var(--border);
  border-radius:3px;padding:18px;text-decoration:none;
  display:flex;flex-direction:column;gap:8px;transition:border-color .2s;
}
.rel a:hover{border-color:var(--olive)}
.rel span{
  font-size:11px;font-weight:600;letter-spacing:.12em;
  text-transform:uppercase;color:var(--olive);
}
.rel b{
  font-family:'Cormorant Garamond',Georgia,serif;
  font-size:20px;line-height:1.25;color:var(--fg);
}

/* Landing Pages */
.lp-hero{
  display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center;
  padding:56px 0 44px;
}
.lp-hero h1{font-size:clamp(34px,4.8vw,50px);margin-bottom:16px}
.lp-hero p.lead{font-size:16.5px;color:var(--muted);margin-bottom:24px}
.lp-hero-img{
  border-radius:3px;overflow:hidden;border:1px solid var(--border);
  background:var(--secondary);
}
.lp-hero-img img{width:100%;aspect-ratio:4/3;object-fit:cover}
.lp-sec{padding:44px 0;border-top:1px solid var(--border)}
.lp-sec h2{font-size:clamp(28px,3.8vw,38px);margin-bottom:22px}
.lp-cards{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
.lp-card{
  background:var(--white);border:1px solid var(--border);border-radius:3px;padding:24px;
}
.lp-card h3{font-size:24px;margin-bottom:8px}
.lp-card p{font-size:15px;color:var(--muted)}
.lp-list{list-style:none;display:grid;grid-template-columns:repeat(2,1fr);gap:14px}
.lp-list li{
  background:var(--card);border:1px solid var(--border);border-radius:3px;
  padding:16px 18px;font-size:15px;color:var(--fg);display:flex;gap:10px;align-items:flex-start;
}
.lp-list li::before{content:"✓";color:var(--olive);font-weight:700;flex-shrink:0}
.lp-steps{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.lp-step{
  background:var(--white);border:1px solid var(--border);border-radius:3px;padding:22px;
}
.lp-step .num{
  font-family:'Cormorant Garamond',Georgia,serif;font-size:28px;font-weight:600;
  color:var(--olive);display:block;margin-bottom:6px;
}
.lp-step h3{font-size:21px;margin-bottom:6px}
.lp-step p{font-size:14.5px;color:var(--muted)}
.lp-stats{
  display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:24px;
}
.lp-stat{
  background:var(--card);border:1px solid var(--border);border-radius:3px;padding:14px 16px;
}
.lp-stat b{
  display:block;font-family:'Cormorant Garamond',Georgia,serif;
  font-size:28px;color:var(--olive);line-height:1.1;
}
.lp-stat span{font-size:12.5px;color:var(--muted)}

footer.site-foot{
  background:#231E1A;color:rgba(250,247,242,.72);
  padding:48px 0 36px;margin-top:48px;font-size:14px;
}
footer.site-foot .fgrid{
  display:grid;grid-template-columns:1.2fr 1fr 1fr 1fr;gap:28px;
  padding-bottom:32px;border-bottom:1px solid rgba(250,247,242,.12);
}
footer.site-foot .fbrand{
  font-family:'Cormorant Garamond',Georgia,serif;
  font-size:24px;color:#FAF7F2;margin-bottom:8px;display:block;text-decoration:none;
}
footer.site-foot h4{
  font-family:'DM Sans',sans-serif;font-size:12px;letter-spacing:.14em;
  text-transform:uppercase;color:#FAF7F2;margin-bottom:12px;font-weight:600;
}
footer.site-foot a{text-decoration:none;display:block;margin-bottom:7px;transition:color .2s}
footer.site-foot a:hover{color:#FAF7F2}
footer.site-foot .fcopy{
  padding-top:24px;display:flex;flex-wrap:wrap;justify-content:space-between;
  gap:12px;font-size:12.5px;color:rgba(250,247,242,.48);
}

@media(max-width:860px){
  .bgrid,.lp-hero,.lp-cards,.lp-list{grid-template-columns:1fr}
  .lp-steps{grid-template-columns:1fr 1fr}
  .rel{grid-template-columns:1fr}
  .nav-links a.lk-hide{display:none}
  footer.site-foot .fgrid{grid-template-columns:1fr;gap:24px}
}
@media(max-width:560px){
  header.site-nav .wrap{height:62px}
  .brand{font-size:20px}
  .nav-links{gap:12px}
  .nav-links .btn{padding:9px 14px;font-size:13px}
  .blog-hero,.lp-hero{padding:36px 0 28px}
  .lp-steps,.lp-stats{grid-template-columns:1fr}
  .art{padding:24px 16px 56px}
  .cta-box{padding:24px 20px}
  .cta-box .btn,.lp-hero .btn{width:100%}
}
"""


def gtm_head() -> str:
    return (
        f"<!-- Google Tag Manager -->\n"
        f"    <script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':\n"
        f"    new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],\n"
        f"    j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=\n"
        f"    'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);\n"
        f"    }})(window,document,'script','dataLayer','{GTM_ID}');</script>\n"
        f"    <!-- End Google Tag Manager -->"
    )


def meta_pixel_head() -> str:
    return (
        f"<!-- Meta Pixel -->\n"
        f"    <script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?\n"
        f"    n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;\n"
        f"    n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;\n"
        f"    t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,\n"
        f"    document,'script','https://connect.facebook.net/en_US/fbevents.js');\n"
        f"    fbq('init','{META_PIXEL_ID}');fbq('track','PageView');</script>"
    )


def gtm_noscript() -> str:
    return (
        f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" '
        f'height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'
    )


def jsonld_script(obj: dict) -> str:
    data = json.dumps(obj, ensure_ascii=False, indent=2).replace("<", r"\u003c")
    return f'<script type="application/ld+json">\n{data}\n    </script>'


def blog_header(active_blog: bool = True, cta_campaign: str = "header") -> str:
    cls = "lk active" if active_blog else "lk"
    return f"""<header class="site-nav">
  <div class="wrap">
    <a class="brand" href="/">Mariana Sá</a>
    <nav class="nav-links" aria-label="Navegação principal">
      <a class="lk lk-hide" href="/consultoria-online/">Consultoria Online</a>
      <a class="lk lk-hide" href="/arquiteta-natal-rn/">Natal/RN</a>
      <a class="lk lk-hide" href="/arquiteta-online-eua/">EUA</a>
      <a class="{cls}" href="/blog/">Guias</a>
      <a class="btn" href="/quiz/?utm_source=blog&utm_medium=seo&utm_campaign={cta_campaign}">Fazer diagnóstico</a>
    </nav>
  </div>
</header>"""


def blog_footer() -> str:
    return f"""<footer class="site-foot">
  <div class="wrap">
    <div class="fgrid">
      <div>
        <a class="fbrand" href="/">Mariana Sá</a>
        <p>Arquitetura e Interiores · Natal/RN<br />Atendimento 100% online para todo o Brasil e brasileiros nos EUA.<br />Seg–Sex, 9h às 18h (horário de Brasília)</p>
      </div>
      <div>
        <h4>Atendimento</h4>
        <a href="/consultoria-online/">Consultoria de Decoração Online</a>
        <a href="/arquiteta-natal-rn/">Arquiteta em Natal/RN</a>
        <a href="/arquiteta-online-eua/">Arquiteta Online nos EUA</a>
        <a href="/quiz/?utm_source=blog&utm_medium=seo&utm_campaign=footer">Diagnóstico online</a>
      </div>
      <div>
        <h4>Navegação</h4>
        <a href="/">Início</a>
        <a href="/#servicos">Serviços</a>
        <a href="/#portfolio">Portfólio</a>
        <a href="/blog/">Guias de Arquitetura</a>
      </div>
      <div>
        <h4>Contato</h4>
        <a href="tel:+5584999009158">{PHONE_DISPLAY}</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="{INSTAGRAM_URL}" target="_blank" rel="noopener noreferrer">@arquitetamarianasa</a>
      </div>
    </div>
    <div class="fcopy">
      <span>© 2026 Mariana Sá — Arquitetura e Interiores. Todos os direitos reservados.</span>
      <span>Seus dados são protegidos conforme a LGPD (Lei nº 13.709/2018).</span>
    </div>
  </div>
</footer>"""


def blog_page_shell(
    title: str,
    desc: str,
    canonical: str,
    og_type: str,
    og_image: str,
    schema_obj: dict,
    body_html: str,
) -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
    <meta name="description" content="{desc}" />
    <meta name="author" content="Mariana Sá — Arquitetura e Interiores" />
    <meta name="robots" content="index, follow" />
    <meta name="theme-color" content="#FAF7F2" />

    <link rel="canonical" href="{canonical}" />
    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="icon" type="image/x-icon" href="/favicon.ico" />
    <link rel="apple-touch-icon" href="/apple-touch-icon.png" />

    <meta property="og:site_name" content="Mariana Sá — Arquitetura e Interiores" />
    <meta property="og:type" content="{og_type}" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:title" content="{title}" />
    <meta property="og:description" content="{desc}" />
    <meta property="og:image" content="{og_image}" />

    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{title}" />
    <meta name="twitter:description" content="{desc}" />
    <meta name="twitter:image" content="{og_image}" />

    {FONTS_HTML}
    {gtm_head()}
    {meta_pixel_head()}
    <script src="/js/raiox.js" defer></script>
    {jsonld_script(schema_obj)}
    <style>{BLOG_CSS}</style>
  <script src="/js/medidor.js" defer></script>
  </head>
  <body>
    {gtm_noscript()}
    {body_html}
  </body>
</html>
"""


def render_blog_index() -> str:
    cards_html = "".join(
        f'<a class="bcard" href="/blog/{p["slug"]}/">'
        f'<img class="bcard-img" src="{p["cover"]}" alt="{p["cover_alt"]}" loading="lazy" />'
        f'<div class="bcard-body">'
        f'<div class="bmeta"><span class="btag">{p["tag"]}</span><span>·</span><span>{p["tempo"]}</span></div>'
        f'<h2>{p["title"]}</h2>'
        f'<p>{p["desc"]}</p>'
        f'<span class="more">Ler guia completo {ARROW_SVG}</span>'
        f'</div></a>'
        for p in POSTS
    )
    body = f"""{blog_header(active_blog=True, cta_campaign="blog_index_header")}
<main class="wrap">
  <section class="blog-hero">
    <p class="eyebrow">Guias de Arquitetura e Interiores</p>
    <h1>Orientações práticas para transformar sua casa sem errar nas compras nem na obra</h1>
    <p class="lead">Conteúdo direto escrito a partir de mais de 150 projetos entregues por Mariana Sá — arquiteta em Natal/RN com atendimento 100% online para todo o Brasil e brasileiros nos Estados Unidos.</p>
    <div class="pill-row">
      <span class="pill">Consultoria de Decoração Online</span>
      <span class="pill">Projeto de Interiores</span>
      <span class="pill">Natal/RN e Litoral</span>
      <span class="pill">Brasileiros nos EUA</span>
      <span class="pill">Iluminação e Layout</span>
    </div>
  </section>
  <section class="bgrid" aria-label="Lista de guias">{cards_html}</section>
  <section class="cta-box">
    <p class="eyebrow">Atendimento online · Brasil e EUA</p>
    <h3>Quer descobrir qual solução resolve o seu ambiente hoje?</h3>
    <p>Responda 6 perguntas rápidas no chat da Mariana Sá. Em menos de 2 minutos você descobre se o seu caso pede Consultoria de Decoração sem obra ou Projeto de Interiores — e já recebe o direcionamento para o seu espaço.</p>
    <div class="cta-actions">
      <a class="btn btn-lg" href="/quiz/?utm_source=blog&utm_medium=seo&utm_campaign=blog_index">Começar diagnóstico online {ARROW_SVG}</a>
      <a class="btn btn-lg btn-outline" href="/">Conhecer o escritório</a>
    </div>
  </section>
</main>
{blog_footer()}"""

    canonical = f"{SITE_URL}/blog/"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Blog",
                "@id": f"{canonical}#blog",
                "name": "Guias de Arquitetura e Interiores | Mariana Sá",
                "url": canonical,
                "inLanguage": "pt-BR",
                "description": "Guias práticos sobre consultoria de decoração online, projeto de interiores, iluminação, decoração sem reforma, arquitetura em Natal/RN e projetos online para brasileiros nos EUA.",
                "author": {
                    "@type": "Person",
                    "@id": f"{SITE_URL}/#mariana",
                    "name": "Mariana Sá",
                    "jobTitle": "Arquiteta e Urbanista",
                    "url": f"{SITE_URL}/",
                },
                "blogPost": [
                    {
                        "@type": "BlogPosting",
                        "headline": p["title"],
                        "url": f"{SITE_URL}/blog/{p['slug']}/",
                        "datePublished": DATE_PUB,
                        "dateModified": DATE_PUB,
                        "image": f"{SITE_URL}{p['cover']}",
                    }
                    for p in POSTS
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE_URL}/"},
                    {"@type": "ListItem", "position": 2, "name": "Guias", "item": canonical},
                ],
            },
        ],
    }
    return blog_page_shell(
        title="Guias de Arquitetura e Interiores Online | Mariana Sá — Natal/RN",
        desc="Guias práticos sobre consultoria de decoração online, projeto de interiores sem erro, iluminação residencial, arquitetura em Natal/RN e decoração para brasileiros nos EUA.",
        canonical=canonical,
        og_type="website",
        og_image=OG_IMG,
        schema_obj=schema,
        body_html=body,
    )


def render_blog_post(p: dict, by_slug: dict) -> str:
    diag_url = f'/quiz/?utm_source=blog&utm_medium=seo&utm_campaign={p["slug"]}'
    t = p["tabela"]
    thead = "".join(f"<th>{c}</th>" for c in t["cols"])
    tbody = "".join(
        "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>"
        for row in t["rows"]
    )
    secs_html = []
    for idx, (h2, paras) in enumerate(p["secoes"]):
        secs_html.append(
            f"<h2>{h2}</h2>" + "".join(f'<p class="p">{para}</p>' for para in paras)
        )
        if idx == 0:
            secs_html.append(
                f'<div class="cta-box">'
                f'<p class="eyebrow">Diagnóstico personalizado</p>'
                f'<h3>Quer saber exatamente o que funciona para o seu ambiente?</h3>'
                f'<p>No chat rápido da Mariana Sá você conta o momento do imóvel (no Brasil ou nos EUA) e recebe o direcionamento ideal entre Consultoria de Decoração sem obra e Projeto de Interiores.</p>'
                f'<div class="cta-actions"><a class="btn btn-lg" href="{diag_url}">Fazer diagnóstico agora {ARROW_SVG}</a></div>'
                f'</div>'
            )

    faq_html = "".join(
        f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in p["faq"]
    )
    rel_html = "".join(
        f'<a href="/blog/{slug}/"><span>{by_slug[slug]["tag"]}</span><b>{by_slug[slug]["title"]}</b></a>'
        for slug in p["relacionados"]
        if slug in by_slug
    )

    body = f"""{blog_header(active_blog=True, cta_campaign=p["slug"])}
<article class="art">
  <nav class="crumb" aria-label="Breadcrumb"><a href="/">Início</a> › <a href="/blog/">Guias</a> › <span>{p["tag"]}</span></nav>
  <div class="bmeta"><span class="btag">{p["tag"]}</span><span>·</span><span>{p["tempo"]}</span><span>·</span><span>Atualizado em {DATE_LABEL}</span></div>
  <h1>{p["title"]}</h1>
  <p class="sub">{p["desc"]}</p>
  <div class="byline">
    <img src="/assets/mariana-contato-DjjSoLk5.jpg" alt="Mariana Sá, arquiteta e urbanista" width="46" height="46" />
    <div>
      <b>Mariana Sá</b>
      <span>Arquiteta e Urbanista · +150 projetos entregues · Natal/RN, Brasil e EUA</span>
    </div>
  </div>
  <div class="cover-wrap">
    <img src="{p["cover"]}" alt="{p["cover_alt"]}" loading="eager" />
  </div>
  <div class="tldr">
    <b class="lbl">Resumo direto</b>
    <p>{p["resumo"]}</p>
  </div>
  <div class="twrap">
    <table class="bt">
      <thead><tr>{thead}</tr></thead>
      <tbody>{tbody}</tbody>
    </table>
  </div>
  {"".join(secs_html)}
  <h2>Perguntas frequentes</h2>
  {faq_html}
  <div class="cta-box">
    <p class="eyebrow">Próximo passo sem compromisso</p>
    <h3>Transforme seu ambiente sem medo de comprar o móvel errado</h3>
    <p>Conte rapidamente sobre o seu espaço no diagnóstico online da Mariana Sá. Em menos de 2 minutos você entende o serviço ideal para o seu caso e pode conversar direto pelo WhatsApp para receber uma proposta personalizada.</p>
    <div class="cta-actions">
      <a class="btn btn-lg" href="{diag_url}">Iniciar diagnóstico online {ARROW_SVG}</a>
      <a class="btn btn-lg btn-outline" href="/blog/">Ver todos os guias</a>
    </div>
  </div>
  <h2>Continue lendo</h2>
  <div class="rel">{rel_html}</div>
</article>
{blog_footer()}"""

    url = f"{SITE_URL}/blog/{p['slug']}/"
    cover_abs = f"{SITE_URL}{p['cover']}"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "@id": f"{url}#article",
                "headline": p["title"],
                "description": p["desc"],
                "image": cover_abs,
                "datePublished": DATE_PUB,
                "dateModified": DATE_PUB,
                "inLanguage": "pt-BR",
                "mainEntityOfPage": url,
                "author": {
                    "@type": "Person",
                    "@id": f"{SITE_URL}/#mariana",
                    "name": "Mariana Sá",
                    "jobTitle": "Arquiteta e Urbanista",
                    "url": f"{SITE_URL}/",
                    "sameAs": [INSTAGRAM_URL],
                },
                "publisher": {
                    "@type": "ProfessionalService",
                    "@id": f"{SITE_URL}/#escritorio",
                    "name": "Mariana Sá — Arquitetura e Interiores",
                    "url": f"{SITE_URL}/",
                },
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE_URL}/"},
                    {"@type": "ListItem", "position": 2, "name": "Guias", "item": f"{SITE_URL}/blog/"},
                    {"@type": "ListItem", "position": 3, "name": p["title"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in p["faq"]
                ],
            },
        ],
    }
    return blog_page_shell(
        title=p["meta_title"],
        desc=p["desc"],
        canonical=url,
        og_type="article",
        og_image=cover_abs,
        schema_obj=schema,
        body_html=body,
    )


def build_home_schema() -> dict:
    home = f"{SITE_URL}/"
    return {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "ProfessionalService",
                "@id": f"{home}#escritorio",
                "name": "Mariana Sá — Arquitetura e Interiores",
                "description": "Escritório de arquitetura e design de interiores liderado por Mariana Sá em Natal/RN, com consultoria de decoração online, projetos de interiores, projetos arquitetônicos e projetos comerciais para todo o Brasil e brasileiros nos Estados Unidos.",
                "url": home,
                "image": OG_IMG,
                "telephone": PHONE_SCHEMA,
                "email": EMAIL,
                "founder": {"@id": f"{home}#mariana"},
                "address": {
                    "@type": "PostalAddress",
                    "addressLocality": "Natal",
                    "addressRegion": "RN",
                    "addressCountry": "BR",
                },
                "areaServed": [
                    {"@type": "City", "name": "Natal", "addressRegion": "RN", "addressCountry": "BR"},
                    {"@type": "Country", "name": "Brasil"},
                    {"@type": "Country", "name": "Estados Unidos"},
                ],
                "openingHoursSpecification": [
                    {
                        "@type": "OpeningHoursSpecification",
                        "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                        "opens": "09:00",
                        "closes": "18:00",
                    }
                ],
                "sameAs": [INSTAGRAM_URL],
                "hasOfferCatalog": {
                    "@type": "OfferCatalog",
                    "name": "Serviços de Arquitetura e Interiores",
                    "itemListElement": [
                        {
                            "@type": "Offer",
                            "itemOffered": {
                                "@type": "Service",
                                "name": name,
                                "description": desc,
                            },
                        }
                        for name, desc in SERVICES
                    ],
                },
            },
            {
                "@type": "Person",
                "@id": f"{home}#mariana",
                "name": "Mariana Sá",
                "jobTitle": "Arquiteta e Urbanista",
                "image": AUTHOR_IMG,
                "url": home,
                "worksFor": {"@id": f"{home}#escritorio"},
                "sameAs": [INSTAGRAM_URL],
            },
            {
                "@type": "WebSite",
                "@id": f"{home}#website",
                "url": home,
                "name": "Mariana Sá — Arquitetura e Interiores",
                "inLanguage": "pt-BR",
                "publisher": {"@id": f"{home}#escritorio"},
            },
            {
                "@type": "FAQPage",
                "@id": f"{home}#faq",
                "url": home,
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in HOME_FAQ
                ],
            },
        ],
    }


def render_landing_page(lp: dict, by_slug: dict) -> str:
    diag_url = f'/quiz/?utm_source=landing&utm_medium=seo&utm_campaign={lp["slug"]}'
    url = f"{SITE_URL}/{lp['slug']}/"
    cover_abs = f"{SITE_URL}{lp['cover']}"

    cards_html = "".join(
        f'<div class="lp-card"><h3>{h}</h3><p>{d}</p></div>'
        for h, d in lp["highlights"]
    )
    quem_html = "".join(f"<li><span>{item}</span></li>" for item in lp["para_quem"])
    steps_html = "".join(
        f'<div class="lp-step"><span class="num">{n}</span><h3>{t}</h3><p>{d}</p></div>'
        for n, t, d in lp["etapas"]
    )
    faq_html = "".join(
        f'<details class="faq-item"><summary>{q}</summary><p>{a}</p></details>'
        for q, a in lp["faq"]
    )
    rel_html = "".join(
        f'<a href="/blog/{slug}/"><span>{by_slug[slug]["tag"]}</span><b>{by_slug[slug]["title"]}</b></a>'
        for slug in lp["guias"]
        if slug in by_slug
    )

    body = f"""{blog_header(active_blog=False, cta_campaign=lp["slug"])}
<main class="wrap">
  <section class="lp-hero">
    <div>
      <nav class="crumb" aria-label="Breadcrumb"><a href="/">Início</a> › <span>{lp["service_name"]}</span></nav>
      <p class="eyebrow">{lp["eyebrow"]}</p>
      <h1>{lp["title"]}</h1>
      <p class="lead">{lp["lead"]}</p>
      <div class="cta-actions">
        <a class="btn btn-lg" href="{diag_url}">{lp["cta_label"]} {ARROW_SVG}</a>
        <a class="btn btn-lg btn-outline" href="/blog/">Ler guias práticos</a>
      </div>
      <div class="lp-stats">
        <div class="lp-stat"><b>+150</b><span>Projetos entregues</span></div>
        <div class="lp-stat"><b>98%</b><span>Clientes satisfeitos</span></div>
        <div class="lp-stat"><b>8+ anos</b><span>De experiência</span></div>
      </div>
    </div>
    <div class="lp-hero-img">
      <img src="{lp["cover"]}" alt="{lp["cover_alt"]}" loading="eager" />
    </div>
  </section>

  <section class="lp-sec">
    <p class="eyebrow">O que está incluso</p>
    <h2>Clareza do começo ao fim — sem compras por impulso</h2>
    <div class="lp-cards">{cards_html}</div>
  </section>

  <section class="lp-sec">
    <p class="eyebrow">Para quem é</p>
    <h2>Quando esse atendimento é o caminho ideal</h2>
    <ul class="lp-list">{quem_html}</ul>
  </section>

  <section class="lp-sec">
    <p class="eyebrow">Como funciona</p>
    <h2>4 etapas simples para transformar seu espaço</h2>
    <div class="lp-steps">{steps_html}</div>
  </section>

  <section class="lp-sec" style="max-width:780px">
    <p class="eyebrow">Dúvidas frequentes</p>
    <h2>Perguntas comuns antes de começar</h2>
    {faq_html}
  </section>

  <section class="cta-box">
    <p class="eyebrow">Atendimento personalizado · Sem compromisso</p>
    <h3>Vamos entender o seu espaço em menos de 2 minutos?</h3>
    <p>Responda às perguntas rápidas no chat da Mariana Sá e receba o direcionamento certo para o seu ambiente, com proposta personalizada enviada pelo WhatsApp.</p>
    <div class="cta-actions">
      <a class="btn btn-lg" href="{diag_url}">{lp["cta_label"]} {ARROW_SVG}</a>
      <a class="btn btn-lg btn-outline" href="/">Ver portfólio completo</a>
    </div>
  </section>

  <section class="lp-sec">
    <p class="eyebrow">Conteúdo relacionado</p>
    <h2>Guias para planejar melhor o seu projeto</h2>
    <div class="rel">{rel_html}</div>
  </section>
</main>
{blog_footer()}"""

    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Service",
                "@id": f"{url}#service",
                "name": lp["service_name"],
                "description": lp["desc"],
                "url": url,
                "image": cover_abs,
                "provider": {
                    "@type": "ProfessionalService",
                    "@id": f"{SITE_URL}/#escritorio",
                    "name": "Mariana Sá — Arquitetura e Interiores",
                    "url": f"{SITE_URL}/",
                    "telephone": PHONE_SCHEMA,
                    "email": EMAIL,
                },
                "areaServed": [{"@type": "Place", "name": a} for a in lp["area_served"]],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE_URL}/"},
                    {"@type": "ListItem", "position": 2, "name": lp["service_name"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "@id": f"{url}#faq",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in lp["faq"]
                ],
            },
        ],
    }
    return blog_page_shell(
        title=lp["meta_title"],
        desc=lp["desc"],
        canonical=url,
        og_type="website",
        og_image=cover_abs,
        schema_obj=schema,
        body_html=body,
    )


def build_home_prerender_html() -> str:
    """HTML semântico dentro de #root para bots sem JS e LLMs; React substitui ao montar."""
    serv_li = "".join(
        f"<li><h3>{name}</h3><p>{desc}</p></li>" for name, desc in SERVICES
    )
    landings_li = "".join(
        f'<li><a href="/{lp["slug"]}/">{lp["service_name"]}</a> — {lp["desc"]}</li>'
        for lp in LANDINGS
    )
    faq_dl = "".join(
        f"<dt>{q}</dt><dd>{a}</dd>" for q, a in HOME_FAQ
    )
    guides_li = "".join(
        f'<li><a href="/blog/{p["slug"]}/">{p["title"]}</a> — {p["desc"]}</li>'
        for p in POSTS
    )
    return f"""
      <div class="ssr-fallback" style="max-width:960px;margin:0 auto;padding:32px 20px;font-family:'DM Sans',sans-serif;color:#231E1A;background:#FAF7F2">
        <header>
          <p><strong>Mariana Sá — Arquitetura e Interiores | Natal/RN</strong></p>
          <nav aria-label="Navegação">
            <a href="/consultoria-online/">Consultoria Online</a> ·
            <a href="/arquiteta-natal-rn/">Arquiteta em Natal/RN</a> ·
            <a href="/arquiteta-online-eua/">Brasileiros nos EUA</a> ·
            <a href="/blog/">Guias de Arquitetura</a> ·
            <a href="/diagnostico">Diagnóstico online</a>
          </nav>
        </header>
        <main>
          <h1>Arquitetura com personalidade e propósito — Natal/RN e 100% online para Brasil e EUA</h1>
          <p>Transformamos espaços em histórias. Mais de 150 projetos entregues, 98% de clientes satisfeitos e mais de 8 anos de experiência em consultoria de decoração online, projetos de interiores, projetos arquitetônicos e projetos comerciais.</p>
          <p><a href="/diagnostico">Fazer diagnóstico rápido do ambiente online</a></p>
          <section id="atendimento">
            <h2>Páginas de atendimento especializado</h2>
            <ul>{landings_li}</ul>
          </section>
          <section id="servicos">
            <h2>Serviços de Arquitetura e Interiores</h2>
            <ul>{serv_li}</ul>
          </section>
          <section id="sobre">
            <h2>Sobre a Arquiteta Mariana Sá</h2>
            <p>Arquiteta e urbanista com base em Natal/RN e atendimento 100% online para todo o Brasil e brasileiros nos Estados Unidos. Da consultoria rápida de decoração sem reforma ao projeto completo de interiores ou comercial, o processo une estética contemporânea, funcionalidade e cuidado com cada detalhe.</p>
          </section>
          <section id="guias">
            <h2>Guias práticos de Arquitetura, Decoração e Interiores</h2>
            <ul>{guides_li}</ul>
            <p><a href="/blog/">Ver todos os guias no blog</a></p>
          </section>
          <section id="faq">
            <h2>Perguntas frequentes</h2>
            <dl>{faq_dl}</dl>
          </section>
        </main>
        <footer>
          <p>Contato: {PHONE_DISPLAY} · {EMAIL} · Instagram @arquitetamarianasa · Natal/RN, atendimento online Brasil e EUA.</p>
        </footer>
      </div>
    """


def extract_vite_assets(html_text: str) -> tuple[str, str]:
    js_m = re.search(r'<script[^>]+src="(/assets/index-[^"]+\.js)"[^>]*></script>', html_text)
    css_m = re.search(r'<link[^>]+href="(/assets/index-[^"]+\.css)"[^>]*>', html_text)
    if not js_m or not css_m:
        raise RuntimeError("Não foi possível localizar bundle Vite JS/CSS em index.html")
    return js_m.group(1), css_m.group(1)


def render_spa_html(js_src: str, css_href: str, is_404: bool = False) -> str:
    canonical_line = "" if is_404 else f'    <link rel="canonical" href="{SITE_URL}/" />\n'
    robots_line = '    <meta name="robots" content="noindex, follow" />\n' if is_404 else '    <meta name="robots" content="index, follow" />\n'
    root_inner = "" if is_404 else build_home_prerender_html()
    return f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />

    <title>Mariana Sá — Arquitetura e Interiores | Natal/RN e Online Brasil e EUA</title>
    <meta name="description" content="Consultoria de decoração online sem reforma, projetos de interiores, arquitetônicos e comerciais com a arquiteta Mariana Sá. Sede em Natal/RN e atendimento 100% online para Brasil e EUA." />
    <meta name="author" content="Mariana Sá — Arquitetura e Interiores" />
{robots_line}    <meta name="theme-color" content="#FAF7F2" />

    <meta property="og:site_name" content="Mariana Sá — Arquitetura e Interiores" />
    <meta property="og:title" content="Mariana Sá — Arquitetura e Interiores | Natal/RN e Online" />
    <meta property="og:description" content="Consultoria de decoração online, projetos de interiores, arquitetônicos e comerciais com estética contemporânea e funcionalidade." />
    <meta property="og:type" content="website" />
    <meta property="og:locale" content="pt_BR" />
    <meta property="og:url" content="{SITE_URL}/" />
    <meta property="og:image" content="{OG_IMG}" />

    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="Mariana Sá — Arquitetura e Interiores" />
    <meta name="twitter:description" content="Consultoria de decoração online, projetos de interiores, arquitetônicos e comerciais — Natal/RN, Brasil e EUA." />
    <meta name="twitter:image" content="{OG_IMG}" />

{canonical_line}    <link rel="icon" type="image/svg+xml" href="/favicon.svg" />
    <link rel="icon" type="image/x-icon" href="/favicon.ico" />
    <link rel="apple-touch-icon" href="/apple-touch-icon.png" />

    {gtm_head()}
    <script src="/js/raiox.js" defer></script>

    <!-- Schema.org @graph (ProfessionalService + Person + WebSite + FAQPage) -->
    {jsonld_script(build_home_schema())}
    <script type="module" crossorigin src="{js_src}"></script>
    <link rel="stylesheet" crossorigin href="{css_href}" />
  <script src="/js/medidor.js" defer></script>
  </head>
  <body>
    {gtm_noscript()}
    <div id="root">{root_inner}</div>
  </body>
</html>
"""


def all_indexable_urls() -> list[str]:
    return (
        [f"{SITE_URL}/"]
        + [f"{SITE_URL}/{lp['slug']}/" for lp in LANDINGS]
        + [f"{SITE_URL}/blog/"]
        + [f"{SITE_URL}/blog/{p['slug']}/" for p in POSTS]
    )


def build_sitemap() -> str:
    urls = all_indexable_urls()
    items = "\n".join(
        f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{DATE_PUB}</lastmod>\n  </url>"
        for u in urls
    )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{items}\n"
        "</urlset>\n"
    )


def build_robots_txt() -> str:
    return f"""User-agent: *
Allow: /
Disallow: /crm
Disallow: /login

User-agent: Googlebot
Allow: /
Disallow: /crm
Disallow: /login

User-agent: Bingbot
Allow: /
Disallow: /crm
Disallow: /login

User-agent: GPTBot
Allow: /
Disallow: /crm
Disallow: /login

User-agent: OAI-SearchBot
Allow: /
Disallow: /crm
Disallow: /login

User-agent: ChatGPT-User
Allow: /
Disallow: /crm
Disallow: /login

User-agent: ClaudeBot
Allow: /
Disallow: /crm
Disallow: /login

User-agent: PerplexityBot
Allow: /
Disallow: /crm
Disallow: /login

User-agent: Google-Extended
Allow: /
Disallow: /crm
Disallow: /login

User-agent: Applebot-Extended
Allow: /
Disallow: /crm
Disallow: /login

Sitemap: {SITE_URL}/sitemap.xml
"""


def build_llms_txt() -> str:
    servicos = "\n".join(f"- **{name}:** {desc}" for name, desc in SERVICES)
    landings = "\n".join(
        f"- [{lp['service_name']}]({SITE_URL}/{lp['slug']}/): {lp['desc']}"
        for lp in LANDINGS
    )
    guias = "\n".join(
        f"- [{p['title']}]({SITE_URL}/blog/{p['slug']}/): {p['desc']}"
        for p in POSTS
    )
    faqs = "\n".join(f"- **{q}** {a}" for q, a in HOME_FAQ)
    return f"""# Mariana Sá — Arquitetura e Interiores

> Arquiteta e urbanista com base em Natal/RN e atendimento 100% online para todo o Brasil e brasileiros nos Estados Unidos. Especialista em consultoria de decoração online (sem obra), projetos de interiores residenciais, projetos arquitetônicos e projetos comerciais.

## Credenciais e diferenciais
- Mais de 150 projetos entregues com 98% de satisfação dos clientes e mais de 8 anos de experiência.
- Atendimento presencial avaliado em Natal/RN e região + atendimento 100% online em português para todo o Brasil e para brasileiros que moram nos Estados Unidos.
- Foco em clareza de entregáveis e compras sem erro: na Consultoria de Decoração online, o cliente envia fotos e medidas e recebe um guia em PDF com moodboard, layout com a posição de cada peça e lista de compras com loja, medida e link de cada item (com 1 rodada de ajuste).
- Orçamentos personalizados conforme metragem, quantidade de ambientes e complexidade, apresentados após diagnóstico inicial sem compromisso.

## Serviços oferecidos
{servicos}

## Páginas principais e de atendimento dedicado
- [Site oficial, portfólio e FAQ]({SITE_URL}/)
{landings}
- [Diagnóstico rápido online do ambiente]({SITE_URL}/diagnostico)
- [Guias práticos de Arquitetura e Interiores]({SITE_URL}/blog/)
- [Versão completa da base de conhecimento para IAs (llms-full.txt)]({SITE_URL}/llms-full.txt)

## Guias publicados
{guias}

## Perguntas frequentes
{faqs}

## Contato e canais oficiais
- Site oficial: {SITE_URL}/
- WhatsApp / Telefone: {PHONE_DISPLAY}
- E-mail: {EMAIL}
- Instagram: {INSTAGRAM_URL}
- Localização base: Natal, RN, Brasil (atendimento online para todo o Brasil e EUA)
- Horário de atendimento: segunda a sexta, das 9h às 18h (horário de Brasília)
"""


def build_llms_full_txt() -> str:
    blocks = [build_llms_txt(), "\n---\n\n# Resumos técnicos dos guias publicados\n"]
    for p in POSTS:
        url = f"{SITE_URL}/blog/{p['slug']}/"
        rows = "\n".join(
            "| " + " | ".join(r) + " |" for r in p["tabela"]["rows"]
        )
        cols = "| " + " | ".join(p["tabela"]["cols"]) + " |"
        sep = "| " + " | ".join("---" for _ in p["tabela"]["cols"]) + " |"
        faqs = "\n".join(f"- **{q}** {a}" for q, a in p["faq"])
        blocks.append(
            f"## {p['title']}\n"
            f"URL: {url}\n\n"
            f"**Resumo:** {p['resumo']}\n\n"
            f"{cols}\n{sep}\n{rows}\n\n"
            f"**Dúvidas frequentes:**\n{faqs}\n"
        )
    return "\n".join(blocks)


def patch_spa_nav_for_blog(js_src: str) -> None:
    """Adiciona link 'Guias' (/blog/) no menu superior e no rodapé do bundle SPA sem alterar lógica."""
    js_path = ROOT / js_src.lstrip("/")
    js = js_path.read_text(encoding="utf-8")
    old_nav = '{label:"Serviços",href:"#servicos"},{label:"Portfólio",href:"#portfolio"},{label:"FAQ",href:"#faq"},{label:"Contato",href:"#formulario"}'
    new_nav = '{label:"Serviços",href:"#servicos"},{label:"Portfólio",href:"#portfolio"},{label:"Guias",href:"/blog/"},{label:"FAQ",href:"#faq"},{label:"Contato",href:"#formulario"}'
    if new_nav in js:
        print("nav já possui link Guias (/blog/)")
        return
    count = js.count(old_nav)
    if count == 0:
        print("AVISO: padrão de menu não encontrado no bundle JS — pulando patch de menu")
        return
    js_updated = js.replace(old_nav, new_nav)
    js_path.write_text(js_updated, encoding="utf-8")
    print(f"ok {js_src}: link 'Guias' (/blog/) adicionado em {count} menus (topo e rodapé)")


def write(rel: str, content: str) -> None:
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    print("ok", rel, len(content))


if __name__ == "__main__":
    current_index = (ROOT / "index.html").read_text(encoding="utf-8")
    js_src, css_href = extract_vite_assets(current_index)
    print("Bundle detectado:", js_src, css_href)

    # 1. Atualizar index.html e 404.html (SEO técnico + JSON-LD @graph + HTML semântico)
    write("index.html", render_spa_html(js_src, css_href, is_404=False))
    write("404.html", render_spa_html(js_src, css_href, is_404=True))

    # 2. Adicionar link Guias (/blog/) no menu e rodapé da SPA
    patch_spa_nav_for_blog(js_src)

    # 3. Gerar /blog/, 8 guias e 3 landing pages dedicadas (Consultoria, Natal/RN, EUA)
    by_slug = {p["slug"]: p for p in POSTS}
    write("blog/index.html", render_blog_index())
    for post in POSTS:
        write(f"blog/{post['slug']}/index.html", render_blog_post(post, by_slug))
    for lp in LANDINGS:
        write(f"{lp['slug']}/index.html", render_landing_page(lp, by_slug))

    # 4. Gerar sitemap.xml, robots.txt, llms.txt, llms-full.txt, chave IndexNow e /quiz/
    write("sitemap.xml", build_sitemap())
    write("robots.txt", build_robots_txt())
    write("llms.txt", build_llms_txt())
    write("llms-full.txt", build_llms_full_txt())
    write(f"{INDEXNOW_KEY}.txt", INDEXNOW_KEY + "\n")
    write("quiz/index.html", render_quiz_page())

