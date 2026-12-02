/* İndirme sayfası. Sayfa betiksiz de çalışır (bağlantılar GitHub'ın "son sürüm" adreslerine gider);
   betik ziyaretçinin sistemini seçer ve son sürümün sürüm numarasını, tarihini, dosya boyutlarını
   ve notlarını GitHub'dan okur. */
(function () {
  'use strict';
  var API = 'https://api.github.com/repos/sar0o/soundify-releases/releases/latest';
  var lang = document.documentElement.lang === 'tr' ? 'tr' : 'en';
  document.documentElement.classList.add('go'); // menünün açılışı bu sayfada beklemesin

  /* ---------- Sistem ---------- */
  var ua = navigator.userAgent, plat = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || '';
  var os = /iPhone|iPad|Android/i.test(ua) ? '' : /mac/i.test(plat) || /Macintosh/.test(ua) ? 'mac' : /win/i.test(plat) || /Windows/.test(ua) ? 'win' : '';
  var primary = document.getElementById('dl-primary');
  if (os) {
    var card = document.querySelector('.plat[data-os="' + os + '"]');
    if (card) card.classList.add('is-you');
    primary.textContent = primary.dataset[os];
    var a = document.querySelector('[data-asset="' + os + '"]');
    if (a) primary.href = a.href;
  }

  /* ---------- Son sürüm ---------- */
  function mb(n) { return (n / 1048576).toFixed(n > 104857600 ? 0 : 1) + ' MB'; }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function inline(s) {
    return esc(s)
      .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
      .replace(/`([^`]+)`/g, '<code>$1</code>')
      .replace(/\[([^\]]+)\]\((https:\/\/[^)\s]+)\)/g, '<a href="$2">$1</a>');
  }
  // Sürüm notları için küçük Markdown: başlıklar, madde listeleri, paragraflar.
  function md(src) {
    var out = [], list = false;
    src.replace(/\r/g, '').split('\n').forEach(function (line) {
      var m;
      if ((m = line.match(/^\s*[-*]\s+(.*)/))) {
        if (!list) { out.push('<ul>'); list = true; }
        out.push('<li>' + inline(m[1]) + '</li>');
        return;
      }
      if (list) { out.push('</ul>'); list = false; }
      if ((m = line.match(/^#{1,4}\s+(.*)/))) out.push('<h3>' + inline(m[1]) + '</h3>');
      else if (line.trim()) out.push('<p>' + inline(line.trim()) + '</p>');
    });
    if (list) out.push('</ul>');
    return out.join('');
  }

  function apply(rel) {
    var v = (rel.tag_name || '').replace(/^v/, '');
    var ver = document.getElementById('dl-ver');
    if (v) {
      var d = rel.published_at ? new Date(rel.published_at) : null;
      var ds = d ? d.toLocaleDateString(lang === 'tr' ? 'tr-TR' : 'en-US', { day: 'numeric', month: 'long', year: 'numeric' }) : '';
      ver.textContent = ver.dataset.tpl.replace('{v}', v).replace('{d}', ds);
      var h = document.getElementById('notes-h');
      h.textContent = h.textContent + ' · ' + v;
    }
    var assets = rel.assets || [];
    var pick = {
      mac: assets.filter(function (x) { return x.name === 'Soundify-macos.zip'; })[0],
      win: assets.filter(function (x) { return /^Soundify-Kurulum-.*\.exe$/i.test(x.name); })[0],
      sums: assets.filter(function (x) { return x.name === 'SHA256SUMS.txt'; })[0]
    };
    Object.keys(pick).forEach(function (k) {
      var x = pick[k];
      if (!x) return;
      document.querySelectorAll('[data-asset="' + k + '"]').forEach(function (a) { a.href = x.browser_download_url; });
      var sz = document.querySelector('[data-size="' + k + '"]');
      if (sz) sz.textContent = mb(x.size);
      if (k === os) primary.href = x.browser_download_url;
    });
    if (rel.body) document.getElementById('notes').innerHTML = md(rel.body);
    else fail();
  }

  function fail() {
    var notes = document.getElementById('notes'), tpl = document.getElementById('notes-fail');
    notes.replaceChildren(tpl.content.cloneNode(true));
  }

  var cached = null;
  try { cached = JSON.parse(sessionStorage.getItem('sfy-rel') || 'null'); } catch (e) { cached = null; }
  if (cached && Date.now() - cached.at < 10 * 60 * 1000) {
    apply(cached.rel);
  } else if (window.fetch) {
    var ctl = window.AbortController ? new AbortController() : null;
    if (ctl) setTimeout(function () { ctl.abort(); }, 8000);
    fetch(API, { headers: { Accept: 'application/vnd.github+json' }, signal: ctl ? ctl.signal : undefined })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (rel) {
        apply(rel);
        try { sessionStorage.setItem('sfy-rel', JSON.stringify({ at: Date.now(), rel: { tag_name: rel.tag_name, published_at: rel.published_at, body: rel.body, assets: (rel.assets || []).map(function (a) { return { name: a.name, size: a.size, browser_download_url: a.browser_download_url }; }) } })); } catch (e) { /* özel pencere */ }
      })
      .catch(fail);
  } else {
    fail();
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
