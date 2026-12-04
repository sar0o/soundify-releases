/* Bütün sürümler sayfası. GitHub'dan sürüm listesini okur; her sürüm için tarih, indirmeler ve
   açılır notlar. Betik çalışmazsa ya da GitHub'a ulaşılamazsa sayfa GitHub'daki listeye yönlendirir. */
(function () {
  'use strict';
  var API = 'https://api.github.com/repos/sar0o/soundify-releases/releases?per_page=100';
  var root = document.documentElement;
  var lang = root.lang === 'tr' ? 'tr' : 'en';
  root.classList.add('go'); // menünün açılışı bu sayfada beklemesin
  var box = document.getElementById('vlist');
  var L = box.dataset;

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function inline(s) {
    return esc(s)
      .replace(/\*\*(.+?)\*\*/g, '<b>$1</b>')
      .replace(/`([^`]+)`/g, '<code>$1</code>')
      .replace(/\[([^\]]+)\]\((https:\/\/[^)\s"]+)\)/g, '<a href="$2">$1</a>');
  }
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
      if (/^\s*(-{3,}|\*{3,})\s*$/.test(line)) out.push('<hr>');
      else if ((m = line.match(/^#{1,4}\s+(.*)/))) out.push('<h3>' + inline(m[1]) + '</h3>');
      else if (line.trim()) out.push('<p>' + inline(line.trim()) + '</p>');
    });
    if (list) out.push('</ul>');
    return out.join('');
  }
  // Sürüm notları sayfanın dilinde (docs/notes/<dil>.json); GitHub'daki metin yalnız yedek.
  var NOTES = null;
  function notesHtml(items, icons) {
    return '<ul class="rn">' + items.map(function (it) {
      var d = esc(it.d).replace(/`([^`]+)`/g, '<code>$1</code>');
      return '<li><span class="rn-ic" aria-hidden="true">' + (icons[it.i] || '') + '</span><div>' + (it.t ? '<b>' + esc(it.t) + '</b>' : '') + '<p>' + d + '</p></div></li>';
    }).join('') + '</ul>';
  }
  function mb(n) { return n < 1048576 ? Math.max(1, Math.round(n / 1024)) + ' KB' : (n / 1048576).toFixed(n > 104857600 ? 0 : 1) + ' MB'; }
  function date(iso) {
    if (!iso) return '';
    return new Date(iso).toLocaleDateString(lang === 'tr' ? 'tr-TR' : 'en-US', { day: 'numeric', month: 'long', year: 'numeric' });
  }
  // Yalnız GitHub'ın kendi indirme adresleri bağlantı olur.
  function safe(u) { return /^https:\/\/github\.com\/sar0o\/soundify-releases\//.test(u || '') ? u : ''; }

  function pick(assets) {
    var find = function (re) { return assets.filter(function (x) { return re.test(x.name); })[0]; };
    return [
      ['mac', L.mac, find(/^Soundify-macos.*\.zip$/i)],
      ['win', L.win, find(/^Soundify-Kurulum-.*\.exe$/i) || find(/\.exe$/i)],
      ['linux', L.linux, find(/^Soundify-linux-.*\.AppImage$/i)],
      ['sums', L.sums, find(/^SHA256SUMS\.txt$/i)]
    ].filter(function (r) { return r[2] && safe(r[2].browser_download_url); });
  }

  function card(rel, latest) {
    var v = esc((rel.tag_name || rel.name || '').replace(/^v/, ''));
    var tags = (latest ? '<span class="v-tag">' + esc(L.latest) + '</span>' : '') +
      (rel.prerelease ? '<span class="v-tag v-tag-pre">' + esc(L.pre) + '</span>' : '');
    var dl = pick(rel.assets || []).map(function (r) {
      var a = r[2];
      return '<a class="v-dl v-' + r[0] + '" href="' + esc(safe(a.browser_download_url)) + '"><span>' + esc(r[1]) + '</span><small>' + mb(a.size) + '</small></a>';
    }).join('');
    var page = safe(rel.html_url);
    if (page) dl += '<a class="v-gh" href="' + esc(page) + '">' + esc(L.page) + ' ↗</a>';
    var hit = NOTES && NOTES.versions.filter(function (x) { return x.v === v; })[0];
    var notes = hit ? notesHtml(hit.items, NOTES.icons) : rel.body ? md(rel.body) : '<p class="muted">' + esc(L.nonotes) + '</p>';
    return '<article class="ver' + (latest ? ' ver-latest' : '') + '" id="v' + v + '">' +
      '<header class="v-head"><h2>' + v + '</h2>' + tags + '<time datetime="' + esc(rel.published_at || '') + '">' + esc(date(rel.published_at)) + '</time></header>' +
      '<div class="v-dls">' + dl + '</div>' +
      '<details class="v-notes"' + (latest ? ' open' : '') + '><summary>' + esc(L.notes) + '</summary><div class="notes">' + notes + '</div></details>' +
      '</article>';
  }

  function show(rels) {
    rels = rels.filter(function (r) { return !r.draft; });
    if (!rels.length) return fail();
    var first = true;
    box.innerHTML = rels.map(function (r) {
      var latest = first && !r.prerelease;
      if (latest) first = false;
      return card(r, latest);
    }).join('');
    if (location.hash) { var t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }
  }
  // GitHub'a ulaşılamazsa derlemede yazılmış liste kalır; o da yoksa GitHub'a yönlendirilir.
  function fail() {
    if (box.querySelector('.ver')) return;
    box.replaceChildren(document.getElementById('v-fail').content.cloneNode(true));
  }

  var cached = null;
  try { cached = JSON.parse(sessionStorage.getItem('sfy-rels') || 'null'); } catch (e) { cached = null; }
  var notesReady = window.fetch
    ? fetch(L.src).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(function (j) { NOTES = j; }, function () {})
    : { then: function (f) { f(); } };
  if (cached && Date.now() - cached.at < 10 * 60 * 1000) {
    notesReady.then(function () { show(cached.rels); });
  } else if (window.fetch) {
    var ctl = window.AbortController ? new AbortController() : null;
    if (ctl) setTimeout(function () { ctl.abort(); }, 8000);
    fetch(API, { headers: { Accept: 'application/vnd.github+json' }, signal: ctl ? ctl.signal : undefined })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (list) {
        var rels = list.map(function (r) {
          return { tag_name: r.tag_name, name: r.name, published_at: r.published_at, body: r.body, html_url: r.html_url, draft: r.draft, prerelease: r.prerelease,
            assets: (r.assets || []).map(function (a) { return { name: a.name, size: a.size, browser_download_url: a.browser_download_url }; }) };
        });
        notesReady.then(function () { show(rels); });
        try { sessionStorage.setItem('sfy-rels', JSON.stringify({ at: Date.now(), rels: rels })); } catch (e) { /* özel pencere */ }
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
