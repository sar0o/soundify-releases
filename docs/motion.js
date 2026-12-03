/* Sahne hareketi. Her .scene için kaydırma ilerlemesi (u: 0 = sahne aşağıdan girmeye başladı,
   1 = sabitleme bitti) hesaplanır ve CSS değişkenlerine yazılır; görünüm CSS'te.
   Betik çalışmazsa sayfa `no-js` sınıfıyla her şeyi açık gösterir. */
(function () {
  'use strict';
  var root = document.documentElement;
  var reduce = root.classList.contains('rm');
  var narrow = matchMedia('(max-width: 760px)');

  /* Açılış: yazı tipleri hazır olunca (en çok 1,2 sn beklenir) iki kare sonra başlar. */
  (function () {
    var started = false;
    function go() {
      if (started) return;
      started = true;
      var add = function () { root.classList.add('go'); };
      requestAnimationFrame(function () { requestAnimationFrame(add); });
      setTimeout(add, 150); // arka planda açılan sekmede kare gelmez
    }
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(go, go);
    setTimeout(go, 1200);
  })();

  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function ss(a, b, v) { var t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }

  /* ---------- Dairesel spektrum (Native sahnesi) ----------
     Gerçek ses yok; birkaç sinüsün toplamı + ~118 BPM'lik vuruş zarfı. Yansımalı (sol = sağ),
     böylece bir müzik görselleştiricisi gibi dengeli durur. */
  function Spectrum(cv) {
    this.cv = cv;
    this.ctx = cv.getContext('2d');
    this.visible = false;
    this.w = 0;
    this.t = 0;
  }
  Spectrum.prototype.size = function () {
    var r = this.cv.getBoundingClientRect();
    var dpr = Math.min(devicePixelRatio || 1, 2);
    var w = Math.round(r.width * dpr);
    if (w && w !== this.w) { this.w = w; this.cv.width = w; this.cv.height = Math.round(r.height * dpr); }
  };
  // Renkler sayfanın paletinden (--acc-rgb, --hi-rgb); palet değişince yeniden okunur.
  var PAL = {};
  function readPal() {
    var cs = getComputedStyle(document.documentElement);
    var rgb = function (k, d) { var v = cs.getPropertyValue(k).split(',').map(Number); return v.length === 3 && !v.some(isNaN) ? v : d; };
    PAL.a = rgb('--acc-rgb', [141, 198, 63]);
    PAL.h = rgb('--hi-rgb', [200, 242, 122]);
    var soundify = document.documentElement.dataset.palette === 'soundify';
    PAL.d0 = soundify ? '#11112a' : '#151d0e';
    PAL.d1 = soundify ? '#07070d' : '#080a07';
  }
  readPal();
  document.documentElement.addEventListener('sfy-pal', readPal);
  function rgba(c, a) { return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; }

  Spectrum.prototype.draw = function (dt) {
    this.size();
    var ctx = this.ctx, W = this.cv.width, H = this.cv.height;
    if (!W) return;
    if (!reduce) this.t += dt;
    var t = this.t, R = Math.min(W, H) / 2, cx = W / 2, cy = H / 2;
    var beat = Math.pow(1 - ((t * 118 / 60) % 1), 4);   // her vuruşta sıçrayıp sönen zarf
    var r0 = R * .46, N = 96;
    ctx.clearRect(0, 0, W, H);

    var halo = ctx.createRadialGradient(cx, cy, r0 * .9, cx, cy, R);
    halo.addColorStop(0, rgba(PAL.a, (.10 + .10 * beat).toFixed(3)));
    halo.addColorStop(1, rgba(PAL.a, 0));
    ctx.fillStyle = halo;
    ctx.fillRect(0, 0, W, H);

    ctx.lineCap = 'round';
    ctx.lineWidth = Math.max(1.5, 2 * Math.PI * r0 / N * .42);
    for (var i = 0; i < N; i++) {
      var j = i < N / 2 ? i : N - i;          // yansıma
      var f = j / (N / 2);                     // 0 = tepe (bas), 1 = dip (tiz)
      var n = .55 * Math.sin(j * .42 + t * 2.3) + .3 * Math.sin(j * .17 - t * 1.4) + .15 * Math.sin(j * .9 + t * 4.1);
      var k = clamp((.5 + .5 * n) * (1 - .3 * f) + beat * .35 * (1 - .5 * f), 0, 1);
      var len = R * (.05 + .34 * k * k);
      var ang = i / N * Math.PI * 2 - Math.PI / 2;
      var c = Math.cos(ang), s = Math.sin(ang), r1 = r0 + R * .03;
      var A = PAL.a, B = PAL.h;
      ctx.strokeStyle = rgba([A[0] + (B[0] - A[0]) * k | 0, A[1] + (B[1] - A[1]) * k | 0, A[2] + (B[2] - A[2]) * k | 0], (.35 + .65 * k).toFixed(3));
      ctx.beginPath();
      ctx.moveTo(cx + c * r1, cy + s * r1);
      ctx.lineTo(cx + c * (r1 + len), cy + s * (r1 + len));
      ctx.stroke();
    }

    // İç disk: koyu cam, ince vurgu çerçevesi, vuruşla nefes alan merkez.
    var disc = ctx.createRadialGradient(cx, cy - r0 * .3, r0 * .1, cx, cy, r0);
    disc.addColorStop(0, PAL.d0);
    disc.addColorStop(1, PAL.d1);
    ctx.fillStyle = disc;
    ctx.beginPath(); ctx.arc(cx, cy, r0, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = rgba(PAL.h, .45);
    ctx.lineWidth = Math.max(1, R * .006);
    ctx.stroke();
    var core = ctx.createRadialGradient(cx, cy, 0, cx, cy, r0 * .55);
    core.addColorStop(0, rgba(PAL.h, (.22 + .3 * beat).toFixed(3)));
    core.addColorStop(1, rgba(PAL.h, 0));
    ctx.fillStyle = core;
    ctx.beginPath(); ctx.arc(cx, cy, r0 * .55, 0, Math.PI * 2); ctx.fill();
  };

  var specs = [].map.call(document.querySelectorAll('canvas.spectrum'), function (cv) { return new Spectrum(cv); });
  if ('IntersectionObserver' in window) {
    var sio = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        specs.forEach(function (sp) { if (sp.cv === e.target) sp.visible = e.isIntersecting; });
        if (e.isIntersecting && window.__wakeSpec) window.__wakeSpec();
      });
    }, { rootMargin: '100px' });
    specs.forEach(function (sp) { sio.observe(sp.cv); });
  } else {
    specs.forEach(function (sp) { sp.visible = true; });
  }
  specs.forEach(function (sp) { sp.t = 1.3; sp.draw(0); });

  /* ---------- Gizlilik: yerel disk penceresi ----------
     Görünürken her ~1,7 sn'de bir "dinleme" yazılır: üstteki parça değişir, bir satırın sayacı artar
     ve satır kısa süre yanar. Alttaki "internete giden" hep 0 B kalır. Tuval yok, yalnız birkaç metin. */
  var TRACKS = ['Right Now · Playboi Carti', 'Disguise · Young Thug', 'Ice · Gunna', 'Closing Arguments · Young Thug', 'Certified · Future', 'Ball My Love · Lil Baby'];
  function fmt(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); }
  document.querySelectorAll('.ledger').forEach(function (lg) {
    if (reduce) return;
    var log = lg.querySelector('.lg-log'), track = lg.querySelector('.lg-track');
    var rows = lg.querySelectorAll('.lg-rows li'), k = 0, timer = 0;
    function tick() {
      k++;
      track.textContent = TRACKS[k % TRACKS.length];
      log.classList.remove('swap'); void log.offsetWidth; log.classList.add('swap');
      // her dinleme geçmişe yazılır; ara sıra söz ve kapak da eklenir
      var hit = [rows[0]];
      if (k % 3 === 0) hit.push(rows[1]);
      if (k % 2 === 1) hit.push(rows[2]);
      hit.forEach(function (li) {
        var b = li.querySelector('.lg-n');
        if (b.dataset.mb) {
          var v = (parseFloat(b.dataset.mb) + .1 + Math.random() * .3).toFixed(1);
          b.dataset.mb = v; b.textContent = v + ' MB';
        } else {
          var n = parseInt(b.dataset.n, 10) + 1;
          b.dataset.n = n; b.textContent = fmt(n) + ' ' + b.dataset.unit;
        }
        li.classList.add('hit');
        setTimeout(function () { li.classList.remove('hit'); }, 120);
      });
    }
    function run(on) {
      if (on && !timer) timer = setInterval(tick, 1700);
      else if (!on && timer) { clearInterval(timer); timer = 0; }
    }
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { run(es[0].isIntersecting); }).observe(lg);
    else run(true);
  });

  /* ---------- Kahraman: imlece göre hafif derinlik ---------- */
  var heroEl = document.querySelector('.hero');
  if (heroEl && !reduce && matchMedia('(pointer: fine)').matches) {
    var tx = 0, ty = 0, mx = 0, my = 0, running = false;
    var ease = function () {
      mx += (tx - mx) * .08; my += (ty - my) * .08;
      heroEl.style.setProperty('--mx', mx.toFixed(4));
      heroEl.style.setProperty('--my', my.toFixed(4));
      if (Math.abs(tx - mx) > .001 || Math.abs(ty - my) > .001) requestAnimationFrame(ease); else running = false;
    };
    addEventListener('pointermove', function (e) {
      if (scrollY > innerHeight) return;
      tx = e.clientX / innerWidth * 2 - 1;
      ty = e.clientY / innerHeight * 2 - 1;
      if (!running) { running = true; requestAnimationFrame(ease); }
    }, { passive: true });
  }

  /* ---------- Sayaçlar ---------- */
  function countUp(el) {
    if (el.dataset.done) return;
    el.dataset.done = '1';
    var to = parseInt(el.dataset.to, 10) || 0, t0 = performance.now();
    var step = function (t) {
      var k = clamp((t - t0) / 900, 0, 1);
      el.textContent = Math.round(to * (1 - Math.pow(1 - k, 3)));
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  /* ---------- Kaydırma ---------- */
  var nav = document.getElementById('nav');
  var hero = document.querySelector('.hero');
  var scenes = [].map.call(document.querySelectorAll('.scene'), function (el) {
    return { el: el, kind: (el.className.match(/s-(\w+)/) || [])[1] };
  });

  // Değer değişmediyse yazma: her yazım o sahnenin stilini yeniden hesaplatır.
  function set(el, k, v) {
    var str = v.toFixed(3), c = el._v || (el._v = {});
    if (c[k] !== str) { c[k] = str; el.style.setProperty(k, str); }
  }

  function update() {
    var vh = innerHeight, y = scrollY;
    // Önce hepsini ölç, sonra yaz (ölçüm/yazım karışınca tarayıcı her sahnede düzeni yeniden hesaplar).
    var rects = scenes.map(function (s) { return s.el.getBoundingClientRect(); });
    var hs = scenes.map(function (s) { return s.h || (s.h = s.el.offsetHeight); });
    if (hero && y < vh * 1.6) {
      set(hero, '--hy', reduce ? 0 : Math.min(y, vh * 1.5));
      set(nav, '--hp', clamp(y / vh, 0, 1));
    } else if (hero) {
      set(hero, '--hy', reduce ? 0 : vh * 1.5);
      set(nav, '--hp', 1);
    }
    if (hero) {
      var hoff = y > vh * 1.4;
      if (hero._off !== hoff) { hero._off = hoff; hero.classList.toggle('off', hoff); }
    }
    var flat = reduce || narrow.matches;
    scenes.forEach(function (s, i) {
      var r = rects[i];
      var off = r.bottom < -vh * .25 || r.top > vh * 1.25;
      if (s.off !== off) { s.off = off; s.el.classList.toggle('off', off); }
      if (off && s.seen) return;
      s.seen = true;
      var u, a, a2, z;
      if (flat) {
        // Sabitleme yok: sahne ekrana girince bir kez açılır.
        u = ss(vh, vh * .45, r.top);
        a = a2 = reduce ? 1 : u;
        z = 1;
      } else {
        u = clamp((vh - r.top) / hs[i], 0, 1);
        a = ss(.24, .5, u);
        a2 = ss(.36, .62, u);
        z = 1 - ss(.84, .985, u);
      }
      if (s.kind === 'card') {
        if (!flat) { a = ss(.04, .42, u); a2 = ss(.2, .5, u); }
        z = 1;
      } else if (s.kind === 'eclipse') {
        set(s.el, '--e1', flat ? a : ss(.26, .46, u));
        set(s.el, '--e2', flat ? a : ss(.36, .58, u));
        if (!flat) { a = ss(.22, .4, u); a2 = ss(.46, .7, u); }
      } else if (s.kind === 'globe') {
        var c1 = flat ? a : ss(.4, .55, u), c2 = flat ? a : ss(.5, .66, u);
        set(s.el, '--c1', c1);
        set(s.el, '--c2', c2);
        s.el.querySelectorAll('.count').forEach(function (n, i) { if ((i ? c2 : c1) > .5) countUp(n); });
      } else if (s.kind === 'final') {
        if (!flat) { a = ss(.12, .42, u); a2 = ss(.2, .55, u); }
        z = 1;
      }
      set(s.el, '--a', a);
      set(s.el, '--a2', a2);
      set(s.el, '--z', z);
    });
  }

  var queued = false;
  function onScroll() {
    if (queued) return;
    queued = true;
    requestAnimationFrame(function () { queued = false; update(); });
  }
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', function () { scenes.forEach(function (s) { s.h = 0; }); onScroll(); });
  narrow.addEventListener && narrow.addEventListener('change', onScroll);
  update();

  /* ---------- Spektrum döngüsü (yalnız görünürken; görünmüyorsa döngü uyur) ---------- */
  if (specs.length && !reduce) {
    var last = 0, live = false;
    var loop = function (t) {
      var dt = last ? Math.min(.05, (t - last) / 1000) : 0;
      last = t;
      var any = false;
      specs.forEach(function (sp) { if (sp.visible) { any = true; sp.draw(dt); } });
      if (any) requestAnimationFrame(loop); else { live = false; last = 0; }
    };
    window.__wakeSpec = function () { if (!live) { live = true; requestAnimationFrame(loop); } };
    window.__wakeSpec();
  }

  /* ---------- Akan bölümler: görünür olunca bir kez açılır ---------- */
  var rv = document.querySelectorAll('.rv');
  if (window.IntersectionObserver && !reduce) {
    var rio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); rio.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    rv.forEach(function (el) { rio.observe(el); });
  } else {
    rv.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- Temalar: sekmeler; görünürken kendiliğinden döner, tıklanınca durur ---------- */
  var th = document.querySelector('.th');
  if (th) {
    var tabs = th.querySelectorAll('.th-tab'), imgs = th.querySelectorAll('.th-stage img');
    var cur = 0, timer = 0, manual = false;
    var show = function (n) {
      cur = n;
      tabs.forEach(function (b, i) { b.setAttribute('aria-pressed', i === n ? 'true' : 'false'); });
      imgs.forEach(function (im, i) { im.classList.toggle('on', i === n); });
    };
    var stop = function () { clearInterval(timer); timer = 0; };
    tabs.forEach(function (b, i) { b.addEventListener('click', function () { manual = true; stop(); show(i); }); });
    if (window.IntersectionObserver && !reduce) {
      new IntersectionObserver(function (es) {
        var vis = es[es.length - 1].isIntersecting;
        if (vis && !manual && !timer) timer = setInterval(function () { show((cur + 1) % tabs.length); }, 4200);
        if (!vis) stop();
      }, { threshold: .35 }).observe(th.querySelector('.th-stage'));
    }
  }

  /* ---------- Canlı vitrin: görünürken oynar, kayıt bitince sıradaki sekmeye geçer ---------- */
  var vt = document.querySelector('.vt');
  if (vt) {
    var vtabs = vt.querySelectorAll('.vt-tab'), vitems = vt.querySelectorAll('.vt-item'), vcaps = vt.querySelectorAll('.vt-cap');
    var vcur = 0, vvis = false, vraf = 0;
    var vids = function (n) { return vitems[n].querySelectorAll('video'); };
    var lead = function (n) { var v = vids(n); return v[v.length > 1 ? 1 : 0]; };
    var pause = function (n) { vids(n).forEach(function (v) { v.pause(); }); };
    var play = function (n) {
      if (reduce || !vvis) return;
      vids(n).forEach(function (v) { if (v.preload === 'none') v.preload = 'auto'; v.currentTime = 0; var p = v.play(); if (p) p.catch(function () {}); });
    };
    var tick = function () {
      var v = lead(vcur), bar = vtabs[vcur].querySelector('.vt-bar i');
      if (v && v.duration) bar.style.setProperty('--p', Math.min(1, v.currentTime / v.duration));
      vraf = vvis ? requestAnimationFrame(tick) : 0;
    };
    var vshow = function (n) {
      if (n === vcur && vitems[n].classList.contains('on')) return play(n);
      pause(vcur);
      vtabs[vcur].querySelector('.vt-bar i').style.setProperty('--p', 0);
      vcur = n;
      vtabs.forEach(function (b, i) { b.setAttribute('aria-selected', i === n ? 'true' : 'false'); });
      vitems.forEach(function (el, i) { el.classList.toggle('on', i === n); });
      vcaps.forEach(function (el, i) { el.classList.toggle('on', i === n); });
      play(n);
    };
    vtabs.forEach(function (b, i) { b.addEventListener('click', function () { vshow(i); }); });
    vitems.forEach(function (el, i) {
      var v = vids(i), last = v[v.length > 1 ? 1 : 0];
      v.forEach(function (x) { if (x !== last) x.loop = true; });
      last.addEventListener('ended', function () { if (i === vcur) vshow((i + 1) % vitems.length); });
    });
    if (reduce) {
      // Azaltılmış hareket: kendiliğinden oynamaz; sahneye tıklayınca oynar.
      vt.querySelector('.vt-stage').addEventListener('click', function () { vids(vcur).forEach(function (v) { v.preload = 'auto'; v.play(); }); });
    } else if (window.IntersectionObserver) {
      new IntersectionObserver(function (es) {
        var was = vvis;
        vvis = es[es.length - 1].isIntersecting;
        if (vvis && !was) { play(vcur); if (!vraf) vraf = requestAnimationFrame(tick); }
        if (!vvis) pause(vcur);
      }, { threshold: .3 }).observe(vt.querySelector('.vt-stage'));
    }
  }

  /* ---------- Homebrew komutunu kopyala ---------- */
  document.querySelectorAll('.copy').forEach(function (b) {
    var label = b.textContent;
    b.addEventListener('click', function () {
      var code = b.parentNode.querySelector('code').textContent;
      (navigator.clipboard ? navigator.clipboard.writeText(code) : Promise.reject()).then(function () {
        b.textContent = b.dataset.done;
        b.classList.add('done');
        setTimeout(function () { b.textContent = label; b.classList.remove('done'); }, 1600);
      }, function () {});
    });
  });
})();
