/* CASAVISION — site behaviour. No libraries. */
(function () {
  var doc = document.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if ('IntersectionObserver' in window && !reduce) doc.classList.add('js');

  function $(s, c) { return (c || document).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

  /* ---------- preloader: the wordmark comes out of a haze, then fades ---------- */
  var pre = $('.preloader');
  var ready = false, onReady = [];
  function whenReady(fn) { if (ready) fn(); else onReady.push(fn); }
  function finish() {
    if (ready) return; ready = true;
    doc.classList.add('ready');
    if (pre) {
      pre.classList.add('is-leaving', 'is-fading');
      setTimeout(function () { pre.classList.add('is-done'); pre.hidden = true; }, 1200);
    }
    onReady.forEach(function (fn) { fn(); });
  }
  if (pre && !reduce) {
    var t0 = performance.now();
    var done = function () { setTimeout(finish, Math.max(0, 1400 - (performance.now() - t0))); };
    if (document.readyState === 'complete') done(); else window.addEventListener('load', done);
  } else { if (pre) pre.hidden = true; finish(); }
  setTimeout(finish, 3000); // never keep the page covered

  /* ---------- fit the footer wordmark to the width ---------- */
  function fit() {
    $$('[data-fit]').forEach(function (el) {
      var box = el.parentElement.getBoundingClientRect().width * (parseFloat(el.getAttribute('data-fit')) || 1);
      el.style.fontSize = '100px';
      var rg = document.createRange(); rg.selectNodeContents(el);
      var w = rg.getBoundingClientRect().width;
      el.style.fontSize = (w ? 100 * box / w : 100).toFixed(2) + 'px';
    });
  }
  fit();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fit);
  window.addEventListener('resize', fit);

  /* ---------- light reveal: 16px + fade, once; starts before the block reaches the screen ---------- */
  if (doc.classList.contains('js')) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px 15% 0px', threshold: 0 });
    $$('[data-r]').forEach(function (el) {
      if (el.closest('.hero')) whenReady(function () { el.classList.add('in'); });
      else io.observe(el);
    });
    // anything already above the screen (anchor jump, restored scroll) shows at once
    var sweep = function () { $$('[data-r]:not(.in)').forEach(function (el) { if (el.getBoundingClientRect().top < window.innerHeight * 1.15) el.classList.add('in'); }); };
    window.addEventListener('scroll', sweep, { passive: true });
    window.addEventListener('hashchange', sweep);
    setTimeout(sweep, 50);
  }

  /* ---------- header: tone + background after the first screen ---------- */
  var hdr = $('.hdr');
  function headerState() {
    if (!hdr) return;
    var y = hdr.getBoundingClientRect().height / 2;
    var light = false;
    $$('[data-tone]').some(function (s) {
      var r = s.getBoundingClientRect();
      if (r.top <= y && r.bottom > y) { light = s.getAttribute('data-tone') === 'light'; return true; }
      return false;
    });
    hdr.classList.toggle('is-light', light);
    var heroEl = $('.hero, .cs-hero');
    var limit = heroEl ? heroEl.offsetHeight - hdr.offsetHeight : 40;
    hdr.classList.toggle('is-solid', window.scrollY > limit);
  }
  window.addEventListener('scroll', headerState, { passive: true });
  window.addEventListener('resize', headerState);
  headerState();

  /* ---------- menu ---------- */
  var menu = $('#menu');
  var opener = null;
  function openMenu() {
    if (!menu) return;
    opener = document.activeElement;
    menu.classList.add('is-open'); menu.setAttribute('aria-hidden', 'false');
    document.body.classList.add('is-locked');
    $$('[data-menu-open]').forEach(function (b) { b.setAttribute('aria-expanded', 'true'); });
    setTimeout(function () { var f = $('.mn-link', menu); if (f) f.focus({ preventScroll: true }); }, 400);
  }
  function closeMenu() {
    if (!menu) return;
    menu.classList.remove('is-open'); menu.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('is-locked');
    $$('[data-menu-open]').forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
    if (opener && opener.focus) opener.focus({ preventScroll: true });
  }
  $$('[data-menu-open]').forEach(function (b) { b.addEventListener('click', openMenu); });
  $$('[data-menu-close]').forEach(function (b) { b.addEventListener('click', closeMenu); });
  if (menu) {
    $$('a', menu).forEach(function (a) { a.addEventListener('click', closeMenu); });
    var nav = $('.menu-nav', menu);
    var imgs = $$('.menu-preview img', menu);
    var cap = $('.menu-preview figcaption', menu);
    $$('.mn-item', menu).forEach(function (it, i) {
      function on() {
        nav.classList.add('mn-nav-dim');
        $$('.mn-item', menu).forEach(function (o) { o.classList.toggle('is-hover', o === it); });
        imgs.forEach(function (im, j) { im.classList.toggle('is-on', j === i); });
        if (cap) cap.textContent = it.getAttribute('data-cap') || '';
      }
      it.addEventListener('mouseenter', on);
      it.addEventListener('focusin', on);
    });
    if (nav) nav.addEventListener('mouseleave', function () { nav.classList.remove('mn-nav-dim'); });
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && menu && menu.classList.contains('is-open')) closeMenu(); });

  /* ---------- form ---------- */
  var form = $('#brief');
  if (form) {
    var typeSel = $('#f-type', form);
    $$('[data-type]').forEach(function (a) {
      a.addEventListener('click', function () { if (typeSel) typeSel.value = a.getAttribute('data-type'); });
    });
    var doneBox = $('.f-done');
    var err = $('.f-err', form);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.reportValidity && !form.reportValidity()) return;
      var data = new FormData(form);
      if (data.get('botcheck')) return;
      var lines = ['Name: ' + data.get('name'), 'Project type: ' + data.get('project_type'), 'City: ' + (data.get('city') || ''),
        'Budget: ' + (data.get('budget') || ''), 'Email or WhatsApp: ' + data.get('contact'), '', data.get('message') || ''];
      var thanks = function () { form.hidden = true; if (doneBox) { doneBox.hidden = false; doneBox.scrollIntoView({ block: 'center', behavior: reduce ? 'auto' : 'smooth' }); } };
      var key = window.CV_FORM_KEY;
      if (!key) {
        // no form service connected yet: open a ready email instead
        window.location.href = 'mailto:' + form.getAttribute('data-email') + '?subject=' + encodeURIComponent('New project — ' + data.get('name')) + '&body=' + encodeURIComponent(lines.join('\n'));
        thanks();
        return;
      }
      var btn = $('button[type="submit"]', form);
      if (btn) btn.disabled = true;
      if (err) err.hidden = true;
      fetch('https://api.web3forms.com/submit', {
        method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ access_key: key, subject: 'New project — ' + data.get('name'), from_name: 'CASAVISION website',
          name: data.get('name'), project_type: data.get('project_type'), city: data.get('city'), budget: data.get('budget'),
          contact: data.get('contact'), message: data.get('message') })
      }).then(function (r) { return r.json(); }).then(function (j) {
        if (j && j.success) thanks(); else throw new Error('send');
      }).catch(function () { if (err) err.hidden = false; if (btn) btn.disabled = false; });
    });
  }

  /* ---------- background videos: keep them playing ---------- */
  var vids = $$('video[autoplay]');
  vids.forEach(function (v) {
    v.muted = true; v.defaultMuted = true; v.playsInline = true;
    v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('webkit-playsinline', '');
    v._vis = !!v.closest('.hero');
    v._try = function () {
      if (!v._vis || document.hidden || !v.paused) return;
      if (v.preload === 'none') v.preload = 'auto';
      var pr = v.play(); if (pr && pr.catch) pr.catch(function () {});
    };
    ['loadedmetadata', 'loadeddata', 'canplay', 'canplaythrough', 'stalled', 'suspend'].forEach(function (ev) { v.addEventListener(ev, v._try); });
    v.addEventListener('error', function () { if (!v._reloaded) { v._reloaded = true; v.load(); } });
    v._try();
  });
  if ('IntersectionObserver' in window) {
    var vio = new IntersectionObserver(function (en) {
      en.forEach(function (x) { var v = x.target; v._vis = x.isIntersecting; if (v._vis) v._try(); else v.pause(); });
    }, { rootMargin: '300px 0px' });
    vids.forEach(function (v) { vio.observe(v); });
  } else vids.forEach(function (v) { v._vis = true; v._try(); });
  var kick = function () { vids.forEach(function (v) { v._try(); }); };
  document.addEventListener('visibilitychange', kick);
  window.addEventListener('pageshow', kick);
  window.addEventListener('focus', kick);
  ['touchstart', 'pointerdown', 'scroll', 'keydown'].forEach(function (ev) { window.addEventListener(ev, kick, { passive: true }); });
  setInterval(kick, 1500);

  /* ---------- how we work: a square bounces along the lines ---------- */
  var steps = $('.steps');
  if (steps && !reduce && 'IntersectionObserver' in window) {
    var items = $$('.step', steps);
    var cube = document.createElement('span'); cube.className = 'step-cube'; cube.setAttribute('aria-hidden', 'true');
    steps.appendChild(cube);
    var pts = [], visible = false, start = null, SEG = 2600, HOPS = 3;
    var measure = function () {
      pts = items.map(function (it) { return [it.offsetLeft, it.offsetTop - 12, it.offsetWidth]; });
      var last = pts[pts.length - 1];
      pts.push([last[0] + last[2] - 12, last[1], 0]);
      for (var k = 0; k < items.length; k++) pts[k][3] = pts[k][2] - 12;
    };
    var loop = function (now) {
      if (!visible) { start = null; return; }
      if (start === null) start = now;
      var total = SEG * items.length;
      var t = ((now - start) % (total + 600));
      var fade = t > total ? 1 - (t - total) / 600 : Math.min(1, t / 400);
      t = Math.min(t, total - 1);
      var seg = Math.floor(t / SEG), u = (t % SEG) / SEG;
      var A = pts[seg], B = pts[seg + 1];
      var hopI = Math.min(HOPS - 1, Math.floor(u * HOPS)), ph = u * HOPS - hopI;
      var lineLen = A[3], gapEnd = B[0] - A[0];
      var from = lineLen * hopI / HOPS;
      var to = hopI === HOPS - 1 ? gapEnd : lineLen * (hopI + 1) / HOPS;
      var e = ph < .5 ? 2 * ph * ph : 1 - Math.pow(-2 * ph + 2, 2) / 2;
      var x = A[0] + from + (to - from) * e, y = A[1] + (B[1] - A[1]) * (hopI === HOPS - 1 ? e : 0);
      var arc = Math.sin(Math.PI * ph);
      var h = 26 * Math.pow(arc, 0.85);
      items.forEach(function (it, i) {
        var f = i < seg ? 1 : i > seg ? 0 : clamp((x - A[0] + 12) / A[2], 0, 1);
        it.style.setProperty('--fill-p', f.toFixed(3));
        it.classList.toggle('is-on', i <= seg); it.classList.toggle('is-now', i === seg);
      });
      var squash = Math.pow(1 - arc, 6);
      cube.style.opacity = fade.toFixed(3);
      cube.style.transform = 'translate(' + x.toFixed(1) + 'px,' + (y - h).toFixed(1) + 'px) rotate(' + (arc * 45).toFixed(1) + 'deg) scale(' + (1 + 0.35 * squash).toFixed(3) + ',' + (1 - 0.3 * squash).toFixed(3) + ')';
      requestAnimationFrame(loop);
    };
    measure();
    window.addEventListener('resize', measure);
    new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        var was = visible; visible = x.isIntersecting;
        if (visible && !was) { measure(); requestAnimationFrame(loop); }
      });
    }, { threshold: 0.2 }).observe(steps);
  }

  /* ---------- year ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
