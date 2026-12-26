/* ORIVEXY Verify · landing page. Everything works without this file: it only makes the three live parts respond
   (the document switch, the four steps, the email against the certificate) and staggers entrances. */
(function () {
  'use strict';
  var data = {};
  try { data = JSON.parse(document.getElementById('i18n').textContent); } catch (err) { return; }

  /* ---------------------------------------------------------- 1 · the document attached to the ticket */
  var verdict = document.querySelector('.ch--verdict');
  if (verdict) {
    var head = verdict.querySelector('[data-ctl-head]');
    var para = verdict.querySelector('[data-ctl-p]');
    var value = verdict.querySelector('[data-ctl-value]');
    verdict.addEventListener('change', function (ev) {
      var k = ev.target && ev.target.value;
      var t = data.ctl && data.ctl[k];
      if (!t) return;
      verdict.setAttribute('data-verdict', k);
      head.textContent = t[0];
      value.textContent = t[1];
      para.textContent = t[2];
    });
  }

  /* ---------------------------------------------------------- 2 · the four steps of a payment */
  var range = document.querySelector('[data-how-range]');
  if (range) {
    var clause = document.querySelector('[data-how-clause]');
    var hp = document.querySelector('[data-how-p]');
    var pics = document.querySelectorAll('[data-stage-pic]');
    var names = document.querySelectorAll('.how__names li');
    var show = function () {
      var i = parseInt(range.value, 10) || 0;
      var s = data.how[i];
      clause.textContent = s[1];
      hp.textContent = s[2];
      range.setAttribute('aria-valuetext', s[0]);
      pics.forEach(function (p, n) { p.classList.toggle('is-on', n === i); });
      names.forEach(function (li, n) { li.classList.toggle('is-on', n === i); });
    };
    range.addEventListener('input', show);
    names.forEach(function (li, n) {
      li.addEventListener('click', function () { range.value = n; show(); });
    });
  }

  /* ---------------------------------------------------------- 4 · an email against the certificate */
  var io = document.querySelector('[data-io]');
  if (io) {
    var box = io.querySelector('[data-io-email]');
    var card = io.querySelector('[data-io-card]');
    var plain = io.querySelector('[data-io-plain]');
    var badge = io.querySelector('[data-io-badge]');
    var docOut = io.querySelector('[data-io-doc]');
    var note = io.querySelector('[data-io-note]');
    var mod97 = function (iban) {
      var s = iban.slice(4) + iban.slice(0, 4), r = 0;
      for (var i = 0; i < s.length; i++) {
        var c = s.charCodeAt(i);
        var d = c >= 65 ? String(c - 55) : s[i];
        for (var j = 0; j < d.length; j++) r = (r * 10 + (d.charCodeAt(j) - 48)) % 97;
      }
      return r === 1;
    };
    var pretty = function (s) { return s.replace(/(.{4})/g, '$1 ').trim(); };
    var check = function () {
      var m = box.value.toUpperCase().match(/\b[A-Z]{2}\d{2}(?:\s?[A-Z0-9]){10,30}/);
      var kind, iban = '';
      if (!m) { kind = 'none'; }
      else {
        iban = m[0].replace(/\s+/g, '');
        if (!mod97(iban)) kind = 'invalid';
        else kind = iban === data.cert ? 'match' : 'mismatch';
      }
      var t = data.io[kind];
      card.classList.remove('vcard--match', 'vcard--mismatch', 'vcard--none');
      card.classList.add(kind === 'match' ? 'vcard--match' : kind === 'none' ? 'vcard--none' : 'vcard--mismatch');
      plain.textContent = t[0];
      badge.textContent = t[1];
      note.textContent = t[2];
      docOut.textContent = iban ? pretty(iban) : '—';
    };
    box.addEventListener('input', check);
    check();
  }

  /* ---------------------------------------------------------- the product video plays only while it is on screen */
  var film = document.querySelector('[data-autoplay]');
  if (film && 'IntersectionObserver' in window && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    new IntersectionObserver(function (en) {
      if (en[0].isIntersecting) { var p = film.play(); if (p) p.catch(function () {}); } else film.pause();
    }, { threshold: .35 }).observe(film);
  }

  /* ---------------------------------------------------------- entrances, below the first screen only */
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) {
    document.querySelectorAll('[data-reveal]').forEach(function (el) { el.classList.add('is-in'); });
    return;
  }
  var groups = [
    ['.ch--verdict', ['.verdict__text h2', '.verdict__text p', '.verdict__ctl']],
    ['.ch--how', ['.how__left h2', '.how__left p', '.how__right', '.how__rail']],
    ['.ch--io', ['.io__in', '.io__out', '.io__head']],
    ['.ch--price', ['.ticket__main h2', '.ticket__lines', '.ticket__stub']],
    ['.ch--faq', ['.faq__title', '.faq__list details']],
    ['.ch--cta', ['.cta__text h2', '.cta__text p', '.dlg']],
    ['.foot', ['.foot__top', '.foot__mail', '.foot__meta']]
  ];
  var watch = [];
  groups.forEach(function (g) {
    var sec = document.querySelector(g[0]);
    if (!sec) return;
    var i = 0;
    g[1].forEach(function (sel) {
      sec.querySelectorAll(sel).forEach(function (el) { el.classList.add('reveal-kid'); el.style.setProperty('--i', i++); });
    });
    watch.push(sec);
  });
  var io2 = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('is-in'); io2.unobserve(en.target); }
    });
  }, { rootMargin: '0px 0px -12% 0px' });
  watch.forEach(function (s) { io2.observe(s); });
  document.querySelectorAll('[data-reveal]').forEach(function (el) { io2.observe(el); });
}());
