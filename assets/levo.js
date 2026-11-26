/* Levo Hotel — small progressive enhancements. The site works without JS. */
(function () {
  var doc = document.documentElement;
  var body = document.body;

  /* Header: border on scroll */
  var header = document.querySelector('.site-header');
  function onScroll() { if (header) header.classList.toggle('is-scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Mobile menu */
  var toggle = document.querySelector('.menu-toggle');
  if (toggle) {
    toggle.addEventListener('click', function () {
      var open = body.classList.toggle('menu-open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && body.classList.contains('menu-open')) {
        body.classList.remove('menu-open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.focus();
      }
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () {
        body.classList.remove('menu-open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  /* Reveal on scroll */
  var reveals = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && reveals.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add('is-in'); });
  }

  /* Carousels (rooms) */
  document.querySelectorAll('.carousel').forEach(function (c) {
    var track = c.querySelector('.carousel-track');
    var slides = track ? track.children : [];
    var count = c.querySelector('.carousel-count');
    if (!track || slides.length < 2) {
      c.querySelectorAll('.carousel-btn').forEach(function (b) { b.hidden = true; });
      if (count) count.hidden = true;
      return;
    }
    function idx() { return Math.round(track.scrollLeft / track.clientWidth); }
    function update() { if (count) count.textContent = (idx() + 1) + ' / ' + slides.length; }
    function go(d) {
      var n = (idx() + d + slides.length) % slides.length;
      track.scrollTo({ left: n * track.clientWidth, behavior: 'smooth' });
    }
    c.querySelector('.prev').addEventListener('click', function () { go(-1); });
    c.querySelector('.next').addEventListener('click', function () { go(1); });
    track.addEventListener('scroll', function () { window.requestAnimationFrame(update); }, { passive: true });
    update();
  });

  /* Lite YouTube embeds: load the player only when clicked */
  document.querySelectorAll('.yt[data-id]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = document.createElement('iframe');
      f.src = 'https://www.youtube-nocookie.com/embed/' + btn.dataset.id + '?autoplay=1&rel=0';
      f.title = btn.getAttribute('aria-label') || 'Levo Hotel video';
      f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
      f.allowFullscreen = true;
      btn.replaceWith(f);
    });
  });

  /* Lightbox for photo grids */
  var groups = document.querySelectorAll('[data-lightbox]');
  if (groups.length && typeof HTMLDialogElement === 'function') {
    var dlg = document.createElement('dialog');
    dlg.className = 'lightbox';
    dlg.setAttribute('aria-label', 'Photo viewer');
    dlg.innerHTML = '<img alt=""><button class="lb-close" type="button">Close ✕</button>' +
      '<button class="lb-prev" type="button" aria-label="Previous photo">‹</button>' +
      '<button class="lb-next" type="button" aria-label="Next photo">›</button>';
    body.appendChild(dlg);
    var img = dlg.querySelector('img');
    var list = [], cur = 0;
    function show(i) {
      cur = (i + list.length) % list.length;
      img.src = list[cur].href;
      img.alt = list[cur].querySelector('img').alt;
    }
    groups.forEach(function (g) {
      var links = Array.prototype.slice.call(g.querySelectorAll('a'));
      links.forEach(function (a, i) {
        a.addEventListener('click', function (e) {
          e.preventDefault();
          list = links; show(i); dlg.showModal();
        });
      });
    });
    dlg.querySelector('.lb-close').addEventListener('click', function () { dlg.close(); });
    dlg.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
    dlg.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') show(cur - 1);
      if (e.key === 'ArrowRight') show(cur + 1);
    });
  }

  doc.classList.add('js-ready');
})();
