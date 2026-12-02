/* ============================================================
   BRIKMA CONSTRUCTION — main.js
   ============================================================ */
(function () {
  'use strict';

  var root = document.documentElement;
  // chemin vers la racine du site (les pages de secteurs sont 2 niveaux plus bas)
  var base = document.body.getAttribute('data-base') || '';

  /* --- En-tête : ombre au défilement ----------------------- */
  var header = document.querySelector('.site-header');
  function onScroll() { if (header) header.classList.toggle('scrolled', window.scrollY > 10); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* --- Menu cellulaire ------------------------------------- */
  var toggle = document.querySelector('.nav-toggle');
  var mobileNav = document.getElementById('mobile-nav');
  var mobileClose = document.querySelector('.mobile-nav-close');
  function setMenu(open) {
    if (!mobileNav) return;
    mobileNav.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    document.body.style.overflow = open ? 'hidden' : '';
    if (open) mobileClose.focus(); else toggle.focus();
  }
  if (toggle && mobileNav) {
    toggle.addEventListener('click', function () { setMenu(true); });
    mobileClose.addEventListener('click', function () { setMenu(false); });
    mobileNav.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { mobileNav.classList.remove('open'); document.body.style.overflow = ''; });
    });
  }

  /* --- Réalisations : photos + vidéos ---------------------- */
  var ICON_PHOTO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="M21 15l-5-5L5 21"/></svg>';
  var ICON_VIDEO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="2" y="5" width="15" height="14" rx="2"/><path d="M17 10l5-3v10l-5-3z"/></svg>';
  var ICON_PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>';

  function url(p) { return /^(https?:)?\/\//.test(p) || p.charAt(0) === '/' ? p : base + p; }
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  var all = window.REALISATIONS || [];
  document.querySelectorAll('[data-media-grid]').forEach(function (grid) {
    var secteur = grid.getAttribute('data-secteur');
    var max = parseInt(grid.getAttribute('data-max') || '9', 10);
    var items = all.filter(function (r) { return !secteur || r.secteur === secteur; });
    if (secteur && !items.length) items = all;            // sinon, montrer tout
    items = items.slice(0, max);

    if (!items.length) {
      var labels = ['Photo de chantier à venir', 'Vidéo de chantier à venir', 'Avant / après à venir'];
      var html = '';
      for (var i = 0; i < Math.min(max, 6); i++) {
        html += '<div class="media-item media-placeholder" data-type="' + (i % 3 === 1 ? 'video' : 'photo') + '">' +
          (i % 3 === 1 ? ICON_VIDEO : ICON_PHOTO) + '<span>' + labels[i % 3] + '</span></div>';
      }
      grid.innerHTML = html;
      return;
    }

    grid.innerHTML = items.map(function (r) {
      var img = r.type === 'video' ? (r.poster || '') : (r.thumb || r.src);
      var caption = '<span class="media-caption">' + esc(r.titre) + (r.ville ? '<small>' + esc(r.ville) + '</small>' : '') + '</span>';
      return '<button type="button" class="media-item" data-type="' + esc(r.type) + '" data-src="' + esc(url(r.src)) +
        '" data-titre="' + esc(r.titre + (r.ville ? ' — ' + r.ville : '')) + '" aria-label="' +
        (r.type === 'video' ? 'Voir la vidéo : ' : 'Agrandir la photo : ') + esc(r.titre) + '">' +
        (img ? '<img src="' + esc(url(img)) + '" alt="' + esc(r.titre + (r.ville ? ' à ' + r.ville : '') + ' — Brikma Construction') + '" loading="lazy">' : '') +
        (r.type === 'video' ? '<span class="play-badge">' + ICON_PLAY + '</span>' : '') + caption + '</button>';
    }).join('');
  });

  /* Filtres Tous / Photos / Vidéos */
  document.querySelectorAll('.filter-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = btn.getAttribute('data-filter');
      document.querySelectorAll('.filter-btn').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      document.querySelectorAll('[data-media-grid] .media-item').forEach(function (it) {
        it.hidden = f !== 'all' && it.getAttribute('data-type') !== f;
      });
    });
  });

  /* Visionneuse */
  var lightbox = document.getElementById('lightbox');
  var lbContent = lightbox && lightbox.querySelector('.lightbox-content');
  var lbClose = lightbox && lightbox.querySelector('.lightbox-close');
  var lastFocus = null;
  function openLightbox(type, src, titre) {
    lastFocus = document.activeElement;
    lbContent.innerHTML = (type === 'video'
      ? '<video src="' + esc(src) + '" controls autoplay playsinline></video>'
      : '<img src="' + esc(src) + '" alt="' + esc(titre) + '">') +
      '<div class="lightbox-caption">' + esc(titre) + '</div>';
    lightbox.classList.add('open');
    document.body.style.overflow = 'hidden';
    lbClose.focus();
  }
  function closeLightbox() {
    if (!lightbox || !lightbox.classList.contains('open')) return;
    lightbox.classList.remove('open');
    lbContent.innerHTML = '';
    document.body.style.overflow = '';
    if (lastFocus) lastFocus.focus();
  }
  if (lightbox) {
    document.addEventListener('click', function (e) {
      var it = e.target.closest('button.media-item');
      if (it) openLightbox(it.getAttribute('data-type'), it.getAttribute('data-src'), it.getAttribute('data-titre'));
    });
    lbClose.addEventListener('click', closeLightbox);
    lightbox.addEventListener('click', function (e) { if (e.target === lightbox) closeLightbox(); });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    closeLightbox();
    if (mobileNav && mobileNav.classList.contains('open')) setMenu(false);
  });

  /* --- Apparition au défilement ---------------------------- */
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    root.classList.add('js');
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('visible'); io.unobserve(en.target); } });
    }, { threshold: 0.08, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* --- Formulaire de soumission (Formspree) --------------- */
  var form = document.getElementById('contact-form');
  if (form) {
    var ok = form.querySelector('.form-msg.ok');
    var err = form.querySelector('.form-msg.err');
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      ok.classList.remove('show'); err.classList.remove('show');
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var btn = form.querySelector('button[type="submit"]');
      var label = btn.textContent;
      btn.disabled = true; btn.textContent = 'Envoi en cours…';
      fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } })
        .then(function (res) {
          if (!res.ok) throw new Error();
          ok.classList.add('show'); form.reset();
        })
        .catch(function () { err.classList.add('show'); })
        .then(function () { btn.disabled = false; btn.textContent = label; });
    });
  }

  /* --- Année du pied de page ------------------------------- */
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
