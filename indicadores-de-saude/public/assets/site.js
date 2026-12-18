/* Troca de idioma (português/inglês) e pequenos ajustes. Sem dependências.
   Sem scripts embutidos no HTML (compatível com CSP "script-src 'self'"). */
(function () {
  'use strict';
  var root = document.documentElement;
  var STORE = 'indicadores-lang';

  function detect() {
    var q = /[?&]lang=(pt|en)(?:&|#|$)/i.exec(location.search);
    if (q) { return q[1].toLowerCase(); }
    try {
      var s = localStorage.getItem(STORE);
      if (s === 'pt' || s === 'en') { return s; }
    } catch (e) { /* armazenamento indisponível */ }
    var n = (navigator.languages && navigator.languages[0]) || navigator.language || 'pt';
    return /^pt/i.test(n) ? 'pt' : 'en';
  }

  function withLang(lang) {
    // mantém o idioma ao navegar entre as páginas
    var links = document.querySelectorAll('a[data-page]');
    for (var i = 0; i < links.length; i++) {
      var base = links[i].getAttribute('data-page');
      links[i].setAttribute('href', base + (lang === 'en' ? '?lang=en' : '') + (links[i].getAttribute('data-hash') || ''));
    }
  }

  function apply(lang, persist) {
    root.lang = lang === 'en' ? 'en' : 'pt-BR';
    var t = root.getAttribute('data-title-' + lang);
    if (t) { document.title = t; }
    var d = root.getAttribute('data-desc-' + lang);
    var meta = document.querySelector('meta[name="description"]');
    if (meta && d) { meta.setAttribute('content', d); }
    var btns = document.querySelectorAll('[data-set-lang]');
    for (var i = 0; i < btns.length; i++) {
      btns[i].setAttribute('aria-pressed', String(btns[i].getAttribute('data-set-lang') === lang));
    }
    withLang(lang);
    if (persist) {
      try { localStorage.setItem(STORE, lang); } catch (e) { /* ignora */ }
      try {
        var u = new URL(location.href);
        u.searchParams.set('lang', lang);
        history.replaceState(null, '', u.toString());
      } catch (e2) { /* ignora */ }
    }
  }

  root.className = root.className.replace(/\bno-js\b/, 'js');
  apply(detect(), false);

  document.addEventListener('DOMContentLoaded', function () {
    apply(root.lang === 'en' ? 'en' : 'pt', false);
    document.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('[data-set-lang]') : null;
      if (b) { apply(b.getAttribute('data-set-lang') === 'en' ? 'en' : 'pt', true); }
    });
    // no celular o índice de tópicos começa fechado; no computador fica sempre aberto
    var side = document.querySelector('.side');
    if (side && window.matchMedia('(min-width: 60rem)').matches) { side.setAttribute('open', ''); }

    // fórmulas largas rolam na horizontal; quem usa teclado precisa conseguir focar a caixa para rolar
    var eqs = document.querySelectorAll('.eq');
    function eqFocus() {
      for (var j = 0; j < eqs.length; j++) {
        if (eqs[j].scrollWidth > eqs[j].clientWidth + 1) { eqs[j].setAttribute('tabindex', '0'); }
        else if (eqs[j].getClientRects().length) { eqs[j].removeAttribute('tabindex'); }
      }
    }
    eqFocus();
    window.addEventListener('resize', eqFocus);
    window.addEventListener('load', eqFocus);
    document.addEventListener('click', function () { setTimeout(eqFocus, 0); });

    // gráficos: a animação começa quando a figura aparece na tela (e só se a pessoa não pediu menos movimento)
    var figs = document.querySelectorAll('figure.fig');
    var calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (figs.length && 'IntersectionObserver' in window && !calm) {
      root.classList.add('js-anim');
      var io = new IntersectionObserver(function (items) {
        items.forEach(function (it) {
          if (it.isIntersecting) { it.target.classList.add('in'); io.unobserve(it.target); }
        });
      }, { threshold: 0.35 });
      for (var i = 0; i < figs.length; i++) { io.observe(figs[i]); }
    }
  });
})();
