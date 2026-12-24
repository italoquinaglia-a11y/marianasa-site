// Medidor de visitas da Central (Raio-X). Sem texto digitado nem dado pessoal; respeita "nao rastrear".
(function () {
  if (document.querySelector('script[src*="raiox-loja.js"]')) return;
  var p = location.pathname;
  var tipo = p === '/' || p === '/index.html' ? 'inicio' : /^\/blog\/?$/.test(p) ? 'blog' : /^\/blog\//.test(p) ? 'artigo' : 'pagina';
  var s = document.createElement('script');
  s.src = 'https://painel.liduares.com.br/raiox-loja.js';
  s.referrerPolicy = 'no-referrer';
  s.setAttribute('data-loja', 'mariana-afiliado');
  s.setAttribute('data-tipo', tipo);
  s.setAttribute('data-consentimento', 'site');
  s.setAttribute('data-acoes', '1');
  document.head.appendChild(s);
})();
