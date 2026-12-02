#!/usr/bin/env python3
"""Tanıtım sayfasını iki dilde üretir: docs/index.html (EN) ve docs/tr/index.html (TR).

İskelet tek (aşağıdaki BODY), metinler TEXT sözlüğünde. <head> (SEO, OG, JSON-LD)
tools/site/head-<dil>.html'de. Değiştirdikten sonra: python3 tools/build_site.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DL = "https://github.com/sar0o/soundify-releases/releases/latest"
REL = "https://github.com/sar0o/soundify-releases/releases"
GH = "https://github.com/sar0o/soundify-releases"

TEXT = {
    "en": {
        "out": "docs/index.html", "root": "", "home": "./", "dlpage": "download/", "other": "tr/", "other_label": "TR", "other_name": "Türkçe",
        "skip": "Skip to content",
        "nav_aria": "Main",
        "n1": "Features", "n2": "Themes", "n3": "Privacy", "n4": "Library", "n5": "Changelog",
        "github": "GitHub", "cta": "Download",
        "h1": "Spotify + SoundCloud. One player.",
        "btn": "Download Soundify",
        "fine": "Free · macOS &amp; Windows",
        "c_h": "One library.<br>One queue.<br>Native.",
        "c_p": "Available for macOS and Windows",
        "c_note": "Free forever,<br>no ads",
        "w1_alt": "Soundify home screen: Dial mixes, recently played and the activity panel",
        "w2_alt": "Soundify playlists with Soundify, Spotify and SoundCloud filters",
        "w3_alt": "Soundify full player with album art and controls",
        "d_v1": "≈ 1 s", "d_v2": "≈ 35 MB",
        "d_h": "Native, not Electron",
        "d_p": "Written in Rust and drawn on the GPU. Soundify opens in a second and stays light while you game, code or browse.",
        "d_c1": "Opens in about a second. There is no browser engine to boot.",
        "d_c2": "About 30–40 MB of memory on Windows while music plays.",
        "e_h": "Everything stays on your computer",
        "e_p": "Your listening history, statistics and settings live on your own disk. Nothing is sent anywhere unless you turn it on.",
        "lg_saved": "saved locally", "lg_r1": "Listening history", "lg_u1": "plays", "lg_r2": "Lyrics", "lg_u2": "songs", "lg_r3": "Cover art", "lg_net": "Sent to the internet",
        "t1": "Listening history", "t2": "Statistics", "t3": "Lyrics", "t4": "Equalizer", "t5": "Themes",
        "g_h": "Two worlds of music",
        "g_p": "Spotify, SoundCloud and your own lossless files, side by side in one library.",
        "g_n1": "2", "g_l1": "services,<br>one queue",
        "g_n2": "1", "g_l2": "history for<br>both services",
        "th_k": "Themes", "th_h": "Make it look like yours",
        "th_p": "Three built-in themes, an accent colour of your choice, and theme files you can edit yourself.",
        "th_1": "Night", "th_2": "Day", "th_3": "Chill Vibes",
        "th_a1": "Soundify player in the Night theme", "th_a2": "Soundify player in the Day theme", "th_a3": "Soundify player in the Chill Vibes theme",
        "th_n1": "<b>Automatic</b> Night when your system is dark, Day when it is light.",
        "th_n2": "<b>Accent colour</b> From the theme, a colour you pick, or the cover of the song that is playing.",
        "th_n3": "<b>Your own themes</b> Copy a theme, change the colours in the file, and Soundify applies it as soon as you save.",
        "m_k": "Features", "m_h": "And everything else",
        "m_p": "The parts you notice after a week of using it.",
        "s1_h": "Word-synced lyrics", "s1_p": "Timed lyrics from Spotify, LRCLIB, NetEase and Genius follow the song as it plays. If a line is late, tap along once and the timing is fixed for good.",
        "s1_alt": "Soundify lyrics view with the current line highlighted",
        "s2_h": "Your listening, counted", "s2_p": "Hours, plays, streaks and a calendar of every day you listened. Import your Spotify data download and your stats go back years.",
        "s2_alt": "Soundify statistics: total listening hours, plays and a listening calendar",
        "f1_h": "Spotify Connect", "f1_p": "Soundify shows up as a device. Spotify on your phone can hand playback to it and control it.",
        "f2_h": "Lossless local files", "f2_p": "FLAC, ALAC, WAV and AIFF play untouched, with their tags and cover art.",
        "f3_h": "Crossfade and track intros", "f3_p": "Songs blend into each other, even across services. Mark a long intro once and that track always starts after it.",
        "f4_h": "Dial", "f4_p": "Mixes from your own history: what you played this time of year, what you found in a given year, what you never stopped playing.",
        "f5_h": "Equalizer and sleep timer", "f5_p": "Presets per output device. Sound follows your headphones, Bluetooth and AirPlay speakers as they connect.",
        "f6_h": "Comments and credits", "f6_p": "SoundCloud comments and the song's credits sit in the player, next to the lyrics.",
        "f7_h": "Extensions", "f7_p": "Discord status, Last.fm scrobbling, a desktop lyrics window and a transparent now-playing card for OBS.",
        "f8_h": "Command palette", "f8_p": "Type an action, page, list or setting and go there. Every shortcut can be changed, and there is a mini player.",
        "f9_h": "Updates itself", "f9_p": "New versions install on their own, after each download is checked against its SHA-256 sum and Ed25519 signature.",
        "f_h": "Looking for one player<br>for all your music?",
        "foot_brew": "Install with Homebrew",
        "foot_copy": "Copy", "foot_copied": "Copied",
        "foot_rel": "All releases",
        "foot_note": "Soundify is not affiliated with Spotify or SoundCloud. Spotify playback needs your own Premium account.",
    },
    "tr": {
        "out": "docs/tr/index.html", "root": "../", "home": "./", "dlpage": "indir/", "other": "../", "other_label": "EN", "other_name": "English",
        "skip": "İçeriğe geç",
        "nav_aria": "Ana menü",
        "n1": "Özellikler", "n2": "Temalar", "n3": "Gizlilik", "n4": "Kütüphane", "n5": "Sürümler",
        "github": "GitHub", "cta": "İndir",
        "h1": "<span lang=\"en\">Spotify + SoundCloud.</span> Tek oynatıcı.",
        "btn": "Soundify'ı indir",
        "fine": "Ücretsiz · macOS ve Windows",
        "c_h": "Tek kütüphane.<br>Tek kuyruk.<br>Yerel.",
        "c_p": "macOS ve Windows için",
        "c_note": "Hep ücretsiz,<br>reklamsız",
        "w1_alt": "Soundify ana sayfası: Kadran karışımları, son çalınanlar ve etkinlik paneli",
        "w2_alt": "Soundify, Spotify ve SoundCloud süzgeçli Soundify çalma listeleri",
        "w3_alt": "Soundify büyük oynatıcı: albüm kapağı ve kontroller",
        "d_v1": "≈ 1 sn", "d_v2": "≈ 35 MB",
        "d_h": "Electron değil, yerel",
        "d_p": "Rust ile yazıldı, arayüzü ekran kartında çiziliyor. Soundify bir saniyede açılıyor; oyun oynarken, kod yazarken hafif kalıyor.",
        "d_c1": "Yaklaşık bir saniyede açılıyor; açılacak bir tarayıcı motoru yok.",
        "d_c2": "Windows'ta müzik çalarken 30–40 MB bellek.",
        "e_h": "Her şey senin bilgisayarında",
        "e_p": "Dinleme geçmişin, istatistiklerin ve ayarların kendi diskinde duruyor. Sen açmadıkça hiçbir yere bir şey gönderilmiyor.",
        "lg_saved": "yerelde kaydedildi", "lg_r1": "Dinleme geçmişi", "lg_u1": "dinleme", "lg_r2": "Sözler", "lg_u2": "şarkı", "lg_r3": "Kapaklar", "lg_net": "İnternete giden",
        "t1": "Dinleme geçmişi", "t2": "İstatistikler", "t3": "Sözler", "t4": "Ekolayzer", "t5": "Temalar",
        "g_h": "İki müzik dünyası",
        "g_p": "Spotify, SoundCloud ve kendi kayıpsız dosyaların tek kütüphanede yan yana.",
        "g_n1": "2", "g_l1": "servis,<br>tek kuyruk",
        "g_n2": "1", "g_l2": "geçmiş,<br>iki servis",
        "th_k": "Temalar", "th_h": "Senin zevkine göre",
        "th_p": "Üç hazır tema, istediğin vurgu rengi ve kendin düzenleyebildiğin tema dosyaları.",
        "th_1": "Gece", "th_2": "Gündüz", "th_3": "Chill Vibes",
        "th_a1": "Gece temasında Soundify oynatıcısı", "th_a2": "Gündüz temasında Soundify oynatıcısı", "th_a3": "Chill Vibes temasında Soundify oynatıcısı",
        "th_n1": "<b>Otomatik</b> Sistem koyuysa Gece, açıksa Gündüz.",
        "th_n2": "<b>Vurgu rengi</b> Temanın rengi, senin seçtiğin bir renk ya da çalan şarkının kapağı.",
        "th_n3": "<b>Kendi temaların</b> Bir temayı kopyala, dosyadaki renkleri değiştir; kaydettiğin anda Soundify uygular.",
        "m_k": "Özellikler", "m_h": "Gerisi de var",
        "m_p": "Bir hafta kullandıktan sonra fark ettiğin şeyler.",
        "s1_h": "Kelimesi kelimesine sözler", "s1_p": "Spotify, LRCLIB, NetEase ve Genius'tan zamanlı sözler şarkıyla birlikte akar. Bir satır geç kalıyorsa bir kez tempoya dokun, zamanlama kalıcı olarak düzelsin.",
        "s1_alt": "Soundify söz ekranı, o anki satır vurgulu",
        "s2_h": "Dinlediklerin, sayılarla", "s2_p": "Saatler, dinlemeler, seriler ve dinlediğin her günün takvimi. Spotify veri indirmeni içe aktar, istatistiklerin yıllar öncesine uzansın.",
        "s2_alt": "Soundify istatistikleri: toplam dinleme saati, dinleme sayısı ve dinleme takvimi",
        "f1_h": "Spotify Connect", "f1_p": "Soundify bir cihaz olarak görünür. Telefonundaki Spotify çalmayı ona aktarabilir, oradan yönetebilir.",
        "f2_h": "Kayıpsız yerel dosyalar", "f2_p": "FLAC, ALAC, WAV ve AIFF dokunulmadan çalar; etiketleri ve kapaklarıyla.",
        "f3_h": "Geçiş ve parça girişleri", "f3_p": "Şarkılar birbirine yumuşakça geçer, servisler arasında bile. Uzun bir girişi bir kez işaretle, o parça hep oradan başlasın.",
        "f4_h": "Kadran", "f4_p": "Kendi geçmişinden karışımlar: yılın bu zamanı dinlediklerin, bir yıl içinde keşfettiklerin, hiç bırakmadıkların.",
        "f5_h": "Ekolayzer ve uyku zamanlayıcısı", "f5_p": "Her ses çıkışı için ayrı ayar. Kulaklık, Bluetooth ya da AirPlay bağlanınca ses kendiliğinden oraya geçer.",
        "f6_h": "Yorumlar ve künye", "f6_p": "SoundCloud yorumları ve şarkının künyesi oynatıcıda, sözlerin hemen yanında.",
        "f7_h": "Eklentiler", "f7_p": "Discord durumu, Last.fm scrobble, masaüstü söz penceresi ve OBS için saydam bir şimdi çalıyor kartı.",
        "f8_h": "Komut paleti", "f8_p": "Bir eylem, sayfa, liste ya da ayar yaz ve oraya git. Bütün kısayollar değiştirilebilir; bir de mini oynatıcı var.",
        "f9_h": "Kendini günceller", "f9_p": "Yeni sürüm kendiliğinden kurulur; her indirme önce SHA-256 özetine ve Ed25519 imzasına karşı denetlenir.",
        "f_h": "Bütün müziğin için<br>tek oynatıcı mı arıyorsun?",
        "foot_brew": "Homebrew ile kur",
        "foot_copy": "Kopyala", "foot_copied": "Kopyalandı",
        "foot_rel": "Bütün sürümler",
        "foot_note": "Soundify'ın Spotify ya da SoundCloud ile bağı yoktur. Spotify çalmak için kendi Premium hesabın gerekir.",
    },
}

# Uygulama penceresi (gerçek ekran görüntüsü).
WIN = """<figure class="win [[cls]]"><img src="[[root]]ekran/site/[[lang]]-[[img]].jpg" width="1600" height="933" alt="[[alt]]"[[lazy]]></figure>"""


def win(cls, img, alt):
    lazy = ' loading="lazy" decoding="async"'
    return WIN.replace("[[cls]]", cls).replace("[[img]]", img).replace("[[alt]]", "[[" + alt + "]]").replace("[[lazy]]", lazy)


def mem_path():
    """Bellek çizgisi: düz seyreden, iki kez tekrarlanan dalga (yatay kayarak kesintisiz döner)."""
    import math
    pts = []
    for i in range(0, 81):
        k = (i % 40) / 40 * 2 * math.pi
        y = 30 + 3.2 * math.sin(k * 3) + 1.6 * math.sin(k * 7 + 1) + 1.1 * math.sin(k * 13 + 2)
        pts.append(f"{i * 5},{y:.1f}")
    line = "M" + " L".join(pts)
    return line, line + " L400,60 L0,60 Z"


# Soundify işareti (C + üç ses yayı), yeşil hali. Kaynak: soundify/design/logo/soundify-mark.svg
LOGO = ('<svg class="mark" viewBox="96 118 318 276" aria-hidden="true">'
        '<path class="m-c" d="M216.69,141.24 A115.02,115.02 0 0 0 216.69,370.76 L216.69,324.57 A69.01,69.01 0 0 1 216.69,187.43 Z"/>'
        '<path class="m-1" d="M233.60,202.08 A54.69,54.69 0 0 1 233.60,309.92 Z"/>'
        '<path class="m-2" d="M294.81,163.33 A116.32,116.32 0 0 1 294.81,348.67 Z"/>'
        '<path class="m-3" d="M356.44,136.59 A177.95,177.95 0 0 1 356.44,375.41 Z"/></svg>')

ICONS = {
    "t1": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>',
    "t2": '<svg viewBox="0 0 24 24"><path d="M5 19V11M10 19V6M15 19v-5M20 19V9"/></svg>',
    "t3": '<svg viewBox="0 0 24 24"><rect x="3.5" y="4.5" width="17" height="15" rx="3.5"/><path d="M7.5 9.5h9M7.5 14.5h5.5"/></svg>',
    "t4": '<svg viewBox="0 0 24 24"><path d="M6 4v16M12 4v16M18 4v16"/><circle cx="6" cy="14" r="2"/><circle cx="12" cy="8" r="2"/><circle cx="18" cy="15" r="2"/></svg>',
    "t5": '<svg viewBox="0 0 24 24"><path d="M12 3.5a8.5 8.5 0 1 0 0 17c1.2 0 1.8-.9 1.4-2-.5-1.3.3-2.5 1.7-2.5H17a3.5 3.5 0 0 0 3.5-3.5c0-5-3.8-9-8.5-9Z"/><circle cx="7.8" cy="11.2" r="1.1"/><circle cx="10.6" cy="7.4" r="1.1"/><circle cx="15.2" cy="8" r="1.1"/></svg>',
}

# Özellik kartlarının çizgi ikonları (24'lük kutu).
FEAT_ICONS = [
    '<svg viewBox="0 0 24 24"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/><path d="M2.5 9a6 6 0 0 1 0 6M20.5 8a8 8 0 0 1 0 8"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M3 12h2l2-6 3 12 3-9 2 5 2-2h4"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M3 17c4 0 5-10 9-10s5 10 9 10"/><path d="M3 7c4 0 5 10 9 10s5-10 9-10" opacity=".45"/></svg>',
    '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="2"/><path d="M12 3.5v3M20.5 12h-3"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M6 4v16M12 4v16M18 4v16"/><circle cx="6" cy="14" r="2"/><circle cx="12" cy="8" r="2"/><circle cx="18" cy="15" r="2"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M4 5.5h16v10H9l-5 4z"/><path d="M8 9.5h8M8 12.5h5"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/></svg>',
    '<svg viewBox="0 0 24 24"><rect x="3" y="4.5" width="18" height="15" rx="3"/><path d="M7 10l3 2.5L7 15M12 15h5"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v4h-4"/><path d="M12 8.5v4l2.5 1.5"/></svg>',
]


def feats():
    return "\n".join(
        f'    <li class="rv" style="--k:{i % 3}">{ic}<h3>[[f{i + 1}_h]]</h3><p>[[f{i + 1}_p]]</p></li>'
        for i, ic in enumerate(FEAT_ICONS))


def shot(img, alt):
    return (f'<figure class="shot"><img src="[[root]]ekran/site/[[lang]]-{img}.jpg" width="1600" height="933" '
            f'alt="[[{alt}]]" loading="lazy" decoding="async"></figure>')


BODY = """<body>
<script>document.documentElement.classList.replace('no-js','js');if(matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('rm');setTimeout(function(){document.documentElement.classList.add('go')},2500)</script>
<a class="skip" href="#main">[[skip]]</a>

<header class="nav" id="nav">
  <a class="logo" href="[[home]]" aria-label="Soundify">[[LOGO]]SOUNDIFY</a>
  <nav class="links" aria-label="[[nav_aria]]">
    <a href="[[home]]#more">[[n1]]</a><a href="[[home]]#themes">[[n2]]</a><a href="[[home]]#privacy">[[n3]]</a><a href="[[home]]#library">[[n4]]</a><a href="[[VERS]]">[[n5]]</a>
  </nav>
  <div class="nav-end">
    <a class="lang" href="[[other]]" hreflang="[[other_lang]]" aria-label="[[other_name]]">[[other_label]]</a>
    <a class="login" href="[[GH]]">[[github]]</a>
    <a class="pill pill-sm" href="[[DL]]">[[cta]]</a>
  </div>
</header>

<main id="main">

<section class="hero" id="top">
  <div class="hero-sky">
    <div class="ring">
      <div class="ring-in"><div class="ring-fill"></div><div class="ring-line"></div></div>
    </div>
    <div class="birth" aria-hidden="true">[[LOGO]]</div>
    <div class="mega" aria-hidden="true">
      <span style="--i:3;--dx:-20;--p:0">S</span><span style="--i:2;--dx:-6;--p:1">O</span><span style="--i:1;--dx:-3;--p:2">U</span><span style="--i:0;--dx:0;--p:3">N</span><span style="--i:0;--dx:0;--p:4">D</span><span style="--i:1;--dx:3;--p:5">I</span><span style="--i:2;--dx:6;--p:6">F</span><span style="--i:3;--dx:20;--p:7">Y</span>
    </div>
  </div>
  <div class="hero-copy">
    <h1 class="tagline">[[h1]]</h1>
    <a class="pill pill-lg" href="[[DL]]">[[btn]]</a>
    <p class="fine">[[fine]]</p>
  </div>
</section>

<section class="scene s-card" id="features">
  <div class="stage">
    <div class="card">
      <div class="floor"><div class="floor-grid"></div></div>
      <div class="card-copy">
        <h2>[[c_h]]</h2>
        <p>[[c_p]]</p>
        <div class="card-cta"><a class="pill pill-lg" href="[[DL]]">[[btn]]</a><span class="note">[[c_note]]</span></div>
      </div>
      [[WIN_CARD]]
    </div>
  </div>
</section>

<section class="scene s-data" id="native">
  <div class="stage">
    <div class="viz"><canvas class="spectrum" aria-hidden="true"></canvas></div>
    <div class="s-text">
      <h2>[[d_h]]</h2>
      <p>[[d_p]]</p>
    </div>
    <div class="duo">
      <figure class="mini">
        <div class="mini-art launch"><b class="big">[[d_v1]]</b><div class="bar"><i></i></div><div class="ticks"><span>0</span><span>0.5</span><span>1</span></div></div>
        <figcaption>[[d_c1]]</figcaption>
      </figure>
      <figure class="mini mini-b">
        <div class="mini-art mem"><b class="big">[[d_v2]]</b><div class="mem-win"><svg viewBox="0 0 400 60" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="mg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#8dc63f" stop-opacity=".35"/><stop offset="1" stop-color="#8dc63f" stop-opacity="0"/></linearGradient></defs><path class="mem-area" d="[[MEM_AREA]]"/><path class="mem-line" d="[[MEM_LINE]]"/></svg></div></div>
        <figcaption>[[d_c2]]</figcaption>
      </figure>
    </div>
  </div>
</section>

<section class="scene s-eclipse" id="privacy">
  <div class="stage">
    <div class="ledger" aria-hidden="true">
      <div class="lg-bar"><i></i><i></i><i></i><span>~/Library/Application Support/soundify</span></div>
      <div class="lg-log"><span class="lg-arrow">↳</span><span class="lg-track">Right Now · Playboi Carti</span><span class="lg-saved">[[lg_saved]]</span></div>
      <ul class="lg-rows">
        <li data-row="0"><span class="lg-name">[[lg_r1]]</span><span class="lg-file">soundify.db</span><b class="lg-n" data-n="12840" data-unit="[[lg_u1]]">12 840 [[lg_u1]]</b></li>
        <li data-row="1"><span class="lg-name">[[lg_r2]]</span><span class="lg-file">soundify.db</span><b class="lg-n" data-n="3902" data-unit="[[lg_u2]]">3 902 [[lg_u2]]</b></li>
        <li data-row="2"><span class="lg-name">[[lg_r3]]</span><span class="lg-file">Caches/soundify/img</span><b class="lg-n" data-mb="48.2">48.2 MB</b></li>
      </ul>
      <div class="lg-net"><span class="lg-dot"></span><span>[[lg_net]]</span><i class="lg-flat"></i><b>0 B</b></div>
    </div>
    <div class="s-text">
      <h2>[[e_h]]</h2>
      <p>[[e_p]]</p>
    </div>
    <ul class="tiles">
      <li style="--k:0">[[ICON_t1]]<span>[[t1]]</span></li>
      <li style="--k:1">[[ICON_t2]]<span>[[t2]]</span></li>
      <li style="--k:2">[[ICON_t3]]<span>[[t3]]</span></li>
      <li style="--k:3">[[ICON_t4]]<span>[[t4]]</span></li>
      <li style="--k:4">[[ICON_t5]]<span>[[t5]]</span></li>
    </ul>
  </div>
</section>

<section class="scene s-globe" id="library">
  <div class="stage">
    <div class="lib-wrap">
      [[WIN_LIB]]
      <div class="callout co-l"><b class="count" data-to="[[g_n1]]">[[g_n1]]</b><span>[[g_l1]]</span><i class="co-line"></i><i class="co-dot"></i></div>
      <div class="callout co-r"><b class="count" data-to="[[g_n2]]">[[g_n2]]</b><span>[[g_l2]]</span><i class="co-line"></i><i class="co-dot"></i></div>
    </div>
    <div class="s-text">
      <h2>[[g_h]]</h2>
      <p>[[g_p]]</p>
    </div>
  </div>
</section>

<section class="sec s-more" id="more">
  <header class="sec-head rv"><span class="eyebrow">[[m_k]]</span><h2>[[m_h]]</h2><p>[[m_p]]</p></header>
  <div class="show rv">
    <div class="show-txt"><h3>[[s1_h]]</h3><p>[[s1_p]]</p></div>
    [[SHOT_LYRICS]]
  </div>
  <div class="show show-rev rv">
    <div class="show-txt"><h3>[[s2_h]]</h3><p>[[s2_p]]</p></div>
    [[SHOT_STATS]]
  </div>
  <ul class="feats">
[[FEATS]]
  </ul>
</section>

<section class="sec s-themes" id="themes">
  <header class="sec-head rv"><span class="eyebrow">[[th_k]]</span><h2>[[th_h]]</h2><p>[[th_p]]</p></header>
  <div class="th rv">
    <div class="th-tabs" role="group" aria-label="[[th_k]]">
      <button type="button" class="th-tab" data-th="0" aria-pressed="true"><i class="sw sw-0"></i>[[th_1]]</button>
      <button type="button" class="th-tab" data-th="1" aria-pressed="false"><i class="sw sw-1"></i>[[th_2]]</button>
      <button type="button" class="th-tab" data-th="2" aria-pressed="false"><i class="sw sw-2"></i>[[th_3]]</button>
    </div>
    <div class="th-stage">
      <img class="on" data-th="0" src="[[root]]ekran/site/[[lang]]-gece-now.jpg" width="1600" height="933" alt="[[th_a1]]" loading="lazy" decoding="async">
      <img data-th="1" src="[[root]]ekran/site/[[lang]]-gunduz-now.jpg" width="1600" height="933" alt="[[th_a2]]" loading="lazy" decoding="async">
      <img data-th="2" src="[[root]]ekran/site/[[lang]]-chill-now.jpg" width="1600" height="933" alt="[[th_a3]]" loading="lazy" decoding="async">
    </div>
    <ul class="th-notes"><li>[[th_n1]]</li><li>[[th_n2]]</li><li>[[th_n3]]</li></ul>
  </div>
</section>

<section class="scene s-final" id="download">
  <div class="stage">
    <div class="floor floor-wide"><div class="floor-grid"></div></div>
    <div class="final-copy">
      <h2>[[f_h]]</h2>
      <a class="pill pill-lg" href="[[DL]]">[[btn]]</a>
    </div>
    [[WIN_FINAL]]
  </div>
</section>

</main>

<footer class="foot">
  <a class="logo" href="[[home]]">[[LOGO]]SOUNDIFY</a>
  <div class="brew-wrap"><span class="brew-cap">[[foot_brew]]</span><div class="brew"><span class="brew-p" aria-hidden="true">$</span><code><span>brew install --cask</span> <span>sar0o/soundify/soundify</span></code><button type="button" class="copy" data-done="[[foot_copied]]">[[foot_copy]]</button></div></div>
  <nav class="foot-links"><a href="[[VERS]]">[[foot_rel]]</a><a href="[[GH]]">GitHub</a><a href="[[other]]" hreflang="[[other_lang]]">[[other_name]]</a></nav>
  <p class="foot-note">[[foot_note]]</p>
</footer>

<script src="[[root]]motion.js" defer></script>
</body>
</html>
"""


HEAD_OPEN = """<script>document.documentElement.classList.replace('no-js','js');if(matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('rm');setTimeout(function(){document.documentElement.classList.add('go')},2500)</script>"""

DL_TEXT = {
    "en": {
        "out": "docs/download/index.html", "root": "../", "home": "../", "dlpage": "./",
        "other": "../tr/indir/", "other_label": "TR", "other_name": "Türkçe", "lang": "en",
        "title": "Download Soundify for macOS and Windows",
        "desc": "Download the latest Soundify for macOS (Apple Silicon) or Windows 10 and 11. Free, native, about 30–40 MB of memory on Windows.",
        "url": "https://sar0o.github.io/soundify-releases/download/",
        "d_h": "Download Soundify",
        "d_sub": "Spotify and SoundCloud in one native player. Free, no account with us, no ads.",
        "d_ver": "Latest version", "d_ver_tpl": "Version {v} · {d}",
        "d_p_mac": "Download for macOS", "d_p_win": "Download for Windows", "d_p_other": "See downloads",
        "d_alt": "Other platform? <a href=\"#platforms\">All downloads</a> · <a href=\"[[VERS]]\">Older versions</a>",
        "d_mac_req": "macOS 12 or later · Apple Silicon (M1 and newer)",
        "d_win_req": "Windows 10 or 11 · 64-bit",
        "d_rec": "Recommended", "d_you": "This computer", "d_brew": "Install with Homebrew. It also skips the first-launch warning.",
        "d_or": "or download the app",
        "d_mac_btn": "Soundify-macos.zip", "d_win_btn": "Windows installer (.exe)",
        "d_mac_steps": "<li>Open the zip and move <b>Soundify.app</b> to Applications.</li><li>The first launch is blocked because the app is not signed with an Apple Developer ID. Open <b>System Settings → Privacy &amp; Security</b> and press <b>Open Anyway</b> at the bottom.</li><li>Sign in to Spotify, SoundCloud or both. Either one is optional.</li>",
        "d_win_steps": "<li>Run the installer. It installs to your user folder and needs no admin rights.</li><li>SmartScreen warns once because the installer is unsigned: <b>More info → Run anyway</b>.</li><li>Sign in to Spotify, SoundCloud or both. Either one is optional.</li>",
        "d_notes_h": "What's new", "d_notes_load": "Loading the release notes…",
        "d_notes_fail": "The release notes are on <a href=\"[[REL]]\">GitHub</a>.",
        "d_i1_h": "Updates itself", "d_i1_p": "Soundify checks for new versions and installs them for you. Every download is checked against its SHA-256 sum and an Ed25519 signature first.",
        "d_i2_h": "Check the file", "d_i2_p": "Each release ships a <code>SHA256SUMS.txt</code>. Compare with <code>shasum -a 256 &lt;file&gt;</code> on macOS or <code>Get-FileHash &lt;file&gt;</code> in PowerShell.",
        "d_i3_h": "What you need", "d_i3_p": "Spotify playback needs your own Premium account. SoundCloud works with a free one. Your passwords never reach Soundify.",
        "d_sums": "SHA256SUMS.txt",
        "foot_brew": "Install with Homebrew", "foot_copy": "Copy", "foot_copied": "Copied", "foot_rel": "All releases",
        "foot_note": "Soundify is not affiliated with Spotify or SoundCloud. Spotify playback needs your own Premium account.",
        "skip": "Skip to content", "nav_aria": "Main",
        "n1": "Features", "n2": "Themes", "n3": "Privacy", "n4": "Library", "n5": "Changelog", "github": "GitHub", "cta": "Download",
    },
    "tr": {
        "out": "docs/tr/indir/index.html", "root": "../../", "home": "../", "dlpage": "./",
        "other": "../../download/", "other_label": "EN", "other_name": "English", "lang": "tr",
        "title": "Soundify'ı indir: macOS ve Windows",
        "desc": "Soundify'ın son sürümünü macOS (Apple Silicon) ya da Windows 10 ve 11 için indir. Ücretsiz, yerel; Windows'ta 30–40 MB bellek.",
        "url": "https://sar0o.github.io/soundify-releases/tr/indir/",
        "d_h": "Soundify'ı indir",
        "d_sub": "Spotify ve SoundCloud tek yerel oynatıcıda. Ücretsiz, bize hesap açmak yok, reklam yok.",
        "d_ver": "Son sürüm", "d_ver_tpl": "Sürüm {v} · {d}",
        "d_p_mac": "macOS için indir", "d_p_win": "Windows için indir", "d_p_other": "İndirmelere bak",
        "d_alt": "Başka bir sistem mi? <a href=\"#platforms\">Bütün indirmeler</a> · <a href=\"[[VERS]]\">Eski sürümler</a>",
        "d_mac_req": "macOS 12 ya da üstü · Apple Silicon (M1 ve sonrası)",
        "d_win_req": "Windows 10 ya da 11 · 64 bit",
        "d_rec": "Önerilen", "d_you": "Bu bilgisayar", "d_brew": "Homebrew ile kur; ilk açılış uyarısı da çıkmaz.",
        "d_or": "ya da uygulamayı indir",
        "d_mac_btn": "Soundify-macos.zip", "d_win_btn": "Windows kurulumu (.exe)",
        "d_mac_steps": "<li>Zip'i aç, <b>Soundify.app</b>'i Uygulamalar'a taşı.</li><li>Uygulama Apple Developer ID ile imzalı olmadığı için ilk açılış durdurulur. <b>Sistem Ayarları → Gizlilik ve Güvenlik</b>'i aç, en alttaki <b>Yine de aç</b>'a bas.</li><li>Spotify'a, SoundCloud'a ya da ikisine birden gir. İkisi de zorunlu değil.</li>",
        "d_win_steps": "<li>Kurulumu çalıştır. Kullanıcı klasörüne kurar, yönetici izni istemez.</li><li>Kurulum imzasız olduğu için SmartScreen bir kez uyarır: <b>Ek bilgi → Yine de çalıştır</b>.</li><li>Spotify'a, SoundCloud'a ya da ikisine birden gir. İkisi de zorunlu değil.</li>",
        "d_notes_h": "Yenilikler", "d_notes_load": "Sürüm notları yükleniyor…",
        "d_notes_fail": "Sürüm notları <a href=\"[[REL]]\">GitHub</a>'da.",
        "d_i1_h": "Kendini günceller", "d_i1_p": "Soundify yeni sürümü kendisi bulup kurar. Her indirme önce SHA-256 özetine ve Ed25519 imzasına karşı denetlenir.",
        "d_i2_h": "Dosyayı doğrula", "d_i2_p": "Her sürümde bir <code>SHA256SUMS.txt</code> var. macOS'ta <code>shasum -a 256 &lt;dosya&gt;</code>, PowerShell'de <code>Get-FileHash &lt;dosya&gt;</code> ile karşılaştır.",
        "d_i3_h": "Ne gerekir", "d_i3_p": "Spotify çalmak için kendi Premium hesabın gerekir. SoundCloud ücretsiz hesapla çalışır. Şifrelerin Soundify'a hiç gelmez.",
        "d_sums": "SHA256SUMS.txt",
        "foot_brew": "Homebrew ile kur", "foot_copy": "Kopyala", "foot_copied": "Kopyalandı", "foot_rel": "Bütün sürümler",
        "foot_note": "Soundify'ın Spotify ya da SoundCloud ile bağı yoktur. Spotify çalmak için kendi Premium hesabın gerekir.",
        "skip": "İçeriğe geç", "nav_aria": "Ana menü",
        "n1": "Özellikler", "n2": "Temalar", "n3": "Gizlilik", "n4": "Kütüphane", "n5": "Sürümler", "github": "GitHub", "cta": "İndir",
    },
}

PLAT_ICONS = {
    "mac": '<svg viewBox="0 0 24 24"><rect x="4" y="5" width="16" height="11" rx="1.8"/><path d="M2.5 19h19"/></svg>',
    "win": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="12.5" rx="1.8"/><path d="M9 20h6M12 16.5V20"/></svg>',
}

DL_MAIN = """<main id="main" class="dl">
<section class="dl-hero">
  <div class="dl-glow" aria-hidden="true"></div>
  <div class="dl-mark">[[LOGO]]</div>
  <h1>[[d_h]]</h1>
  <p class="dl-sub">[[d_sub]]</p>
  <a class="pill pill-lg dl-primary" id="dl-primary" href="#platforms" data-mac="[[d_p_mac]]" data-win="[[d_p_win]]">[[d_p_other]]</a>
  <p class="dl-ver" id="dl-ver" data-tpl="[[d_ver_tpl]]">[[d_ver]]</p>
  <p class="dl-alt">[[d_alt]]</p>
</section>

<section class="dl-plats" id="platforms">
  <article class="plat" data-os="mac">
    <header class="plat-head"><span class="plat-ic">[[PI_mac]]</span><div><h2>macOS</h2><p>[[d_mac_req]]</p></div><span class="you">[[d_you]]</span></header>
    <div class="plat-rec"><span class="tag">[[d_rec]]</span><p>[[d_brew]]</p>
      <div class="brew"><span class="brew-p" aria-hidden="true">$</span><code><span>brew install --cask</span> <span>sar0o/soundify/soundify</span></code><button type="button" class="copy" data-done="[[foot_copied]]">[[foot_copy]]</button></div>
    </div>
    <p class="plat-or">[[d_or]]</p>
    <a class="plat-btn" data-asset="mac" href="https://github.com/sar0o/soundify-releases/releases/latest/download/Soundify-macos.zip"><span>[[d_mac_btn]]</span><small data-size="mac"></small></a>
    <ol class="steps">[[d_mac_steps]]</ol>
  </article>
  <article class="plat" data-os="win">
    <header class="plat-head"><span class="plat-ic">[[PI_win]]</span><div><h2>Windows</h2><p>[[d_win_req]]</p></div><span class="you">[[d_you]]</span></header>
    <a class="plat-btn plat-btn-main" data-asset="win" href="[[REL]]/latest"><span>[[d_win_btn]]</span><small data-size="win"></small></a>
    <ol class="steps">[[d_win_steps]]</ol>
  </article>
</section>

<section class="dl-notes">
  <h2 id="notes-h">[[d_notes_h]]</h2>
  <div class="notes" id="notes"><p class="muted">[[d_notes_load]]</p></div>
  <template id="notes-fail"><p class="muted">[[d_notes_fail]]</p></template>
</section>

<section class="dl-info">
  <div><h3>[[d_i1_h]]</h3><p>[[d_i1_p]]</p></div>
  <div><h3>[[d_i2_h]]</h3><p>[[d_i2_p]]</p><a class="sums" data-asset="sums" href="[[REL]]/latest">[[d_sums]] →</a></div>
  <div><h3>[[d_i3_h]]</h3><p>[[d_i3_p]]</p></div>
</section>
</main>
"""


VER_TEXT = {
    "en": {
        "out": "docs/download/versions/index.html", "root": "../../", "home": "../../", "dlpage": "../",
        "other": "../../tr/indir/surumler/", "other_label": "TR", "other_name": "Türkçe", "lang": "en",
        "title": "All Soundify versions: download older releases",
        "desc": "Every Soundify release for macOS and Windows, with its date, downloads and release notes.",
        "url": "https://sar0o.github.io/soundify-releases/download/versions/",
        "v_h": "All versions",
        "v_sub": "Every Soundify release with its downloads and notes. The newest is at the top.",
        "v_back": "Latest version", "v_load": "Loading the releases…",
        "v_fail": "Couldn't load the list. Every release is also on <a href=\"[[REL]]\">GitHub</a>.",
        "v_latest": "Latest", "v_pre": "Pre-release", "v_notes": "Release notes", "v_nonotes": "No notes for this version.",
        "v_mac": "macOS", "v_win": "Windows", "v_sums": "SHA256SUMS", "v_page": "On GitHub",
        "v_gh": "All releases on GitHub",
        "v_warn": "Older versions don't get fixes. The newest one is recommended.",
        "foot_brew": "Install with Homebrew", "foot_copy": "Copy", "foot_copied": "Copied", "foot_rel": "All releases",
        "foot_note": "Soundify is not affiliated with Spotify or SoundCloud. Spotify playback needs your own Premium account.",
        "skip": "Skip to content", "nav_aria": "Main",
        "n1": "Features", "n2": "Themes", "n3": "Privacy", "n4": "Library", "n5": "Changelog", "github": "GitHub", "cta": "Download",
    },
    "tr": {
        "out": "docs/tr/indir/surumler/index.html", "root": "../../../", "home": "../../", "dlpage": "../",
        "other": "../../../download/versions/", "other_label": "EN", "other_name": "English", "lang": "tr",
        "title": "Bütün Soundify sürümleri: eski sürümleri indir",
        "desc": "macOS ve Windows için bütün Soundify sürümleri; tarihleri, indirmeleri ve sürüm notlarıyla.",
        "url": "https://sar0o.github.io/soundify-releases/tr/indir/surumler/",
        "v_h": "Bütün sürümler",
        "v_sub": "Soundify'ın her sürümü, indirmeleri ve notlarıyla. En yenisi en üstte.",
        "v_back": "Son sürüm", "v_load": "Sürümler yükleniyor…",
        "v_fail": "Liste yüklenemedi. Bütün sürümler <a href=\"[[REL]]\">GitHub</a>'da da var.",
        "v_latest": "Son sürüm", "v_pre": "Ön sürüm", "v_notes": "Sürüm notları", "v_nonotes": "Bu sürümün notu yok.",
        "v_mac": "macOS", "v_win": "Windows", "v_sums": "SHA256SUMS", "v_page": "GitHub'da",
        "v_gh": "GitHub'daki bütün sürümler",
        "v_warn": "Eski sürümler düzeltme almaz; en yenisi önerilir.",
        "foot_brew": "Homebrew ile kur", "foot_copy": "Kopyala", "foot_copied": "Kopyalandı", "foot_rel": "Bütün sürümler",
        "foot_note": "Soundify'ın Spotify ya da SoundCloud ile bağı yoktur. Spotify çalmak için kendi Premium hesabın gerekir.",
        "skip": "İçeriğe geç", "nav_aria": "Ana menü",
        "n1": "Özellikler", "n2": "Temalar", "n3": "Gizlilik", "n4": "Kütüphane", "n5": "Sürümler", "github": "GitHub", "cta": "İndir",
    },
}

VER_MAIN = """<main id="main" class="dl vers">
<section class="dl-hero vers-hero">
  <div class="dl-glow" aria-hidden="true"></div>
  <h1>[[v_h]]</h1>
  <p class="dl-sub">[[v_sub]]</p>
  <p class="dl-alt"><a href="[[dlpage]]">← [[v_back]]</a></p>
</section>
<section class="vlist" id="vlist" aria-live="polite" data-latest="[[v_latest]]" data-pre="[[v_pre]]" data-notes="[[v_notes]]" data-nonotes="[[v_nonotes]]"
  data-mac="[[v_mac]]" data-win="[[v_win]]" data-sums="[[v_sums]]" data-page="[[v_page]]">
  <p class="muted vl-load">[[v_load]]</p>
</section>
<template id="v-fail"><p class="muted vl-load">[[v_fail]]</p></template>
<p class="v-foot"><span>[[v_warn]]</span><a href="[[REL]]">[[v_gh]] →</a></p>
</main>
"""


def dl_head(t, alt_en="https://sar0o.github.io/soundify-releases/download/",
            alt_tr="https://sar0o.github.io/soundify-releases/tr/indir/"):
    return f"""<!doctype html>
<html lang="{t['lang']}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{t['url']}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="tr" href="{alt_tr}">
<link rel="alternate" hreflang="x-default" href="{alt_en}">
<meta name="theme-color" content="#0B0C0A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Soundify">
<meta property="og:url" content="{t['url']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="https://sar0o.github.io/soundify-releases/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{t['root']}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Michroma&display=swap">
<link rel="stylesheet" href="{t['root']}style.css">
</head>
"""


def fill(text, t):
    # iki tur: metinlerin içinde de [[REL]] gibi yer tutucular var
    for _ in range(2):
        text = re.sub(r"\[\[(\w+)\]\]", lambda m: t[m.group(1)], text)
    return text


def common(t, lang):
    t.update(REL=REL, GH=GH, LOGO=LOGO, lang=lang, other_lang="tr" if lang == "en" else "en")
    t["VERS"] = t["home"] + ("download/versions/" if lang == "en" else "indir/surumler/")
    t["DL"] = t["dlpage"]


def render_dl(lang):
    t = dict(DL_TEXT[lang])
    common(t, lang)
    t["PI_mac"], t["PI_win"] = PLAT_ICONS["mac"], PLAT_ICONS["win"]
    nav = BODY[BODY.index('<a class="skip"'):BODY.index('</header>') + len('</header>')]
    foot = BODY[BODY.index('<footer class="foot">'):BODY.index('</footer>') + len('</footer>')]
    body = ('<body class="page-dl">\n' + HEAD_OPEN + "\n" + nav.replace('<a class="pill pill-sm" href="[[DL]]">', '<a class="pill pill-sm" href="#platforms">')
            + "\n\n" + DL_MAIN + "\n" + foot + '\n\n<script src="[[root]]download.js" defer></script>\n</body>\n</html>\n')
    path = os.path.join(ROOT, t["out"])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(dl_head(t) + fill(body, t))
    print("yazıldı:", t["out"])


def render_versions(lang):
    t = dict(VER_TEXT[lang])
    common(t, lang)
    nav = BODY[BODY.index('<a class="skip"'):BODY.index('</header>') + len('</header>')]
    foot = BODY[BODY.index('<footer class="foot">'):BODY.index('</footer>') + len('</footer>')]
    body = ('<body class="page-dl">\n' + HEAD_OPEN + "\n" + nav + "\n\n" + VER_MAIN + "\n" + foot
            + '\n\n<script src="[[root]]versions.js" defer></script>\n</body>\n</html>\n')
    path = os.path.join(ROOT, t["out"])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    base = "https://sar0o.github.io/soundify-releases/"
    with open(path, "w") as f:
        f.write(dl_head(t, base + "download/versions/", base + "tr/indir/surumler/") + fill(body, t))
    print("yazıldı:", t["out"])


def render(lang):
    t = dict(TEXT[lang])
    common(t, lang)
    for k, v in ICONS.items():
        t["ICON_" + k] = v
    line, area = mem_path()
    body = (BODY.replace("[[WIN_CARD]]", win("win-card", "gece-home", "w1_alt"))
            .replace("[[WIN_LIB]]", win("win-lib", "gece-library", "w2_alt"))
            .replace("[[WIN_FINAL]]", win("win-final", "gece-now", "w3_alt"))
            .replace("[[FEATS]]", feats())
            .replace("[[SHOT_LYRICS]]", shot("gece-lyrics", "s1_alt"))
            .replace("[[SHOT_STATS]]", shot("gece-stats", "s2_alt"))
            .replace("[[MEM_LINE]]", line).replace("[[MEM_AREA]]", area))
    body = fill(body, t)
    head = open(os.path.join(ROOT, f"tools/site/head-{lang}.html")).read().replace("{ROOT}", t["root"])
    path = os.path.join(ROOT, t["out"])
    with open(path, "w") as f:
        f.write(head + body)
    print("yazıldı:", t["out"])


if __name__ == "__main__":
    for lang in TEXT:
        render(lang)
        render_dl(lang)
        render_versions(lang)
