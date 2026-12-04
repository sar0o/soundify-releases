#!/usr/bin/env python3
"""Tanıtım sayfasını iki dilde üretir: docs/index.html (EN) ve docs/tr/index.html (TR).

İskelet tek (aşağıdaki BODY), metinler TEXT sözlüğünde. <head> (SEO, OG, JSON-LD)
tools/site/head-<dil>.html'de. Değiştirdikten sonra: python3 tools/build_site.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Sitenin kök adresi. Alan adı alınınca yalnız burası (ve docs/CNAME) değişir.
BASE = "https://sar0o.github.io/soundify-releases/"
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
        "fine": "Free · macOS, Windows &amp; Linux",
        "c_h": "One library.<br>One queue.<br>Native.",
        "c_p": "Available for macOS, Windows and Linux",
        "c_note": "Free forever,<br>no ads",
        "w1_alt": "Soundify home screen: Dial mixes, recently played and the activity panel",
        "w2_alt": "Soundify playlists with Soundify, Spotify and SoundCloud filters",
        "w3_alt": "Soundify full player with album art and controls",
        "d_v1": "≈ 1 s", "d_v2": "≈ 230 MB",
        "d_h": "Native, not Electron",
        "d_p": "Written in Rust and drawn on the GPU. Soundify opens in a second and stays light while you game, code or browse.",
        "d_c1": "Opens in about a second. There is no browser engine to boot.",
        "d_c2": "About 230 MB of memory on a Mac while music plays, measured in Activity Monitor. No browser engine inside.",
        "e_h": "Everything stays on your computer",
        "e_p": "History, stats and settings live on your disk. Nothing leaves unless you turn it on.",
        "lg_saved": "saved locally", "lg_r1": "Listening history", "lg_u1": "plays", "lg_r2": "Lyrics", "lg_u2": "songs", "lg_r3": "Cover art", "lg_net": "Sent to the internet",
        "t1": "Listening history", "t2": "Statistics", "t3": "Lyrics", "t4": "Equalizer", "t5": "Themes",
        "g_h": "Two worlds of music",
        "g_p": "Spotify, SoundCloud and your own lossless files, side by side in one library.",
        "g_n1": "2", "g_l1": "services,<br>one queue",
        "g_n2": "1", "g_l2": "history for<br>both services",
        "th_k": "Themes", "th_h": "Make it look like yours",
        "th_p": "",
        "th_1": "Night", "th_2": "Day", "th_3": "Chill Vibes",
        "th_a1": "Soundify player in the Night theme", "th_a2": "Soundify player in the Day theme", "th_a3": "Soundify player in the Chill Vibes theme",
        "th_n1": "<b>Automatic</b> Follows your system.",
        "th_n2": "<b>Accent</b> Pick a colour or follow the cover.",
        "th_n3": "<b>Theme files</b> Edit, save, see it live.",
        "th_n4": "<b>Chill Vibes</b> Accent, buttons and corners, your call.",
        "m_k": "Features", "m_h": "See it play",
        "m_p": "",
        "s1_h": "Word-synced lyrics", "s1_p": "Timed lyrics from Spotify, LRCLIB, NetEase and Genius follow the song as it plays. If a line is late, tap along once and the timing is fixed for good.",
        "s1_alt": "Soundify lyrics view with the current line highlighted",
        "s2_h": "Your listening, counted", "s2_p": "Hours, streaks and a calendar of every day. Import your Spotify data and go back years.",
        "s2_alt": "Soundify statistics: total listening hours, plays and a listening calendar",
        "f1_h": "Spotify Connect", "f1_p": "Spotify on your phone can play through it.",
        "f2_h": "Lossless local files", "f2_p": "FLAC, ALAC, WAV and AIFF. Drop a folder on the window.",
        "f3_h": "Crossfade and track intros", "f3_p": "Smooth blends, even across services.",
        "f4_h": "Dial", "f4_p": "Mixes built from your own history.",
        "f5_h": "Equalizer and sleep timer", "f5_p": "Presets per device. Follows your headphones.",
        "f6_h": "Comments and credits", "f6_p": "SoundCloud comments and credits, next to the lyrics.",
        "f7_h": "Extensions", "f7_p": "Discord, Last.fm, desktop lyrics and an OBS card.",
        "f8_h": "Command palette", "f8_p": "Type anything, go there.",
        "f9_h": "Updates itself", "f9_p": "Signed, verified updates in the background.",
        "q_k": "FAQ", "q_h": "Questions, answered",
        "f_h": "Looking for one player<br>for all your music?",
        "foot_brew": "Install with Homebrew",
        "foot_copy": "Copy", "foot_copied": "Copied",
        "foot_rel": "All releases",
        "foot_note": "Soundify is not affiliated with Spotify or SoundCloud. Spotify playback needs your own Premium account.",
        "v1": "Hype mode",
        "v1_p": "Light that moves with the drums, bass and vocals.",
        "v2": "Lyrics",
        "v2_p": "Word by word, filling in as they are sung.",
        "v3": "Backdrops",
        "v3_p": "Fluid, colour mesh or the cover itself.",
        "v4": "Mini player",
        "v4_p": "A small window that stays on top.",
        "v_aria": "Live recordings of Soundify",
        "v_play": "Play",
        "v_alt": "Recording of Soundify",
    },
    "tr": {
        "out": "docs/tr/index.html", "root": "../", "home": "./", "dlpage": "indir/", "other": "../", "other_label": "EN", "other_name": "English",
        "skip": "İçeriğe geç",
        "nav_aria": "Ana menü",
        "n1": "Özellikler", "n2": "Temalar", "n3": "Gizlilik", "n4": "Kütüphane", "n5": "Sürümler",
        "github": "GitHub", "cta": "İndir",
        "h1": "<span lang=\"en\">Spotify + SoundCloud.</span> Tek oynatıcı.",
        "btn": "Soundify'ı indir",
        "fine": "Ücretsiz · macOS, Windows ve Linux",
        "c_h": "Tek kütüphane.<br>Tek kuyruk.<br>Yerel.",
        "c_p": "macOS, Windows ve Linux için",
        "c_note": "Hep ücretsiz,<br>reklamsız",
        "w1_alt": "Soundify ana sayfası: Kadran karışımları, son çalınanlar ve etkinlik paneli",
        "w2_alt": "Soundify, Spotify ve SoundCloud süzgeçli Soundify çalma listeleri",
        "w3_alt": "Soundify büyük oynatıcı: albüm kapağı ve kontroller",
        "d_v1": "≈ 1 sn", "d_v2": "≈ 230 MB",
        "d_h": "Electron değil, yerel",
        "d_p": "Rust ile yazıldı, arayüzü ekran kartında çiziliyor. Soundify bir saniyede açılıyor; oyun oynarken, kod yazarken hafif kalıyor.",
        "d_c1": "Yaklaşık bir saniyede açılıyor; açılacak bir tarayıcı motoru yok.",
        "d_c2": "Mac'te müzik çalarken yaklaşık 230 MB bellek (Etkinlik Monitörü). İçinde tarayıcı motoru yok.",
        "e_h": "Her şey senin bilgisayarında",
        "e_p": "Geçmiş, istatistik ve ayarlar kendi diskinde. Sen açmadıkça hiçbir şey dışarı çıkmaz.",
        "lg_saved": "yerelde kaydedildi", "lg_r1": "Dinleme geçmişi", "lg_u1": "dinleme", "lg_r2": "Sözler", "lg_u2": "şarkı", "lg_r3": "Kapaklar", "lg_net": "İnternete giden",
        "t1": "Dinleme geçmişi", "t2": "İstatistikler", "t3": "Sözler", "t4": "Ekolayzer", "t5": "Temalar",
        "g_h": "İki müzik dünyası",
        "g_p": "Spotify, SoundCloud ve kendi kayıpsız dosyaların tek kütüphanede yan yana.",
        "g_n1": "2", "g_l1": "servis,<br>tek kuyruk",
        "g_n2": "1", "g_l2": "geçmiş,<br>iki servis",
        "th_k": "Temalar", "th_h": "Senin zevkine göre",
        "th_p": "",
        "th_1": "Gece", "th_2": "Gündüz", "th_3": "Chill Vibes",
        "th_a1": "Gece temasında Soundify oynatıcısı", "th_a2": "Gündüz temasında Soundify oynatıcısı", "th_a3": "Chill Vibes temasında Soundify oynatıcısı",
        "th_n1": "<b>Otomatik</b> Sistemine uyar.",
        "th_n2": "<b>Vurgu</b> Bir renk seç ya da kapağı izle.",
        "th_n3": "<b>Tema dosyaları</b> Düzenle, kaydet, anında gör.",
        "th_n4": "<b>Chill Vibes</b> Vurgu, düğmeler, köşeler: senin seçimin.",
        "m_k": "Özellikler", "m_h": "Çalarken gör",
        "m_p": "",
        "s1_h": "Kelimesi kelimesine sözler", "s1_p": "Spotify, LRCLIB, NetEase ve Genius'tan zamanlı sözler şarkıyla birlikte akar. Bir satır geç kalıyorsa bir kez tempoya dokun, zamanlama kalıcı olarak düzelsin.",
        "s1_alt": "Soundify söz ekranı, o anki satır vurgulu",
        "s2_h": "Dinlediklerin, sayılarla", "s2_p": "Saatler, seriler ve dinlediğin her günün takvimi. Spotify verini içe aktar, yıllar öncesine git.",
        "s2_alt": "Soundify istatistikleri: toplam dinleme saati, dinleme sayısı ve dinleme takvimi",
        "f1_h": "Spotify Connect", "f1_p": "Telefondaki Spotify çalmayı ona aktarır.",
        "f2_h": "Kayıpsız yerel dosyalar", "f2_p": "FLAC, ALAC, WAV ve AIFF. Klasörü pencereye bırak.",
        "f3_h": "Geçiş ve parça girişleri", "f3_p": "Servisler arasında bile yumuşak geçiş.",
        "f4_h": "Kadran", "f4_p": "Kendi geçmişinden karışımlar.",
        "f5_h": "Ekolayzer ve uyku zamanlayıcısı", "f5_p": "Cihaza göre ayar, kulaklığını izler.",
        "f6_h": "Yorumlar ve künye", "f6_p": "SoundCloud yorumları ve künye, sözlerin yanında.",
        "f7_h": "Eklentiler", "f7_p": "Discord, Last.fm, masaüstü sözler ve OBS kartı.",
        "f8_h": "Komut paleti", "f8_p": "Ne istersen yaz, oraya git.",
        "f9_h": "Kendini günceller", "f9_p": "İmzalı, doğrulanmış güncellemeler arka planda.",
        "q_k": "SSS", "q_h": "Sık sorulanlar",
        "f_h": "Bütün müziğin için<br>tek oynatıcı mı arıyorsun?",
        "foot_brew": "Homebrew ile kur",
        "foot_copy": "Kopyala", "foot_copied": "Kopyalandı",
        "foot_rel": "Bütün sürümler",
        "foot_note": "Soundify'ın Spotify ya da SoundCloud ile bağı yoktur. Spotify çalmak için kendi Premium hesabın gerekir.",
        "v1": "Coşku modu",
        "v1_p": "Işık davula, basa ve vokale göre hareket eder.",
        "v2": "Sözler",
        "v2_p": "Kelime kelime, söylendikçe dolar.",
        "v3": "Zeminler",
        "v3_p": "Akışkan, renk ağı ya da kapağın kendisi.",
        "v4": "Mini oynatıcı",
        "v4_p": "Hep üstte duran küçük pencere.",
        "v_aria": "Soundify'dan canlı kayıtlar",
        "v_play": "Oynat",
        "v_alt": "Soundify kaydı",
    },
}

# Uygulama penceresi (gerçek ekran görüntüsü).
WIN = """<figure class="win [[cls]]"><picture><source type="image/webp" srcset="[[root]]ekran/site/[[lang]]-[[img]].webp"><img src="[[root]]ekran/site/[[lang]]-[[img]].jpg" width="2400" height="1397" alt="[[alt]]"[[lazy]]></picture></figure>"""


def pic(img, attrs):
    """Ekran görüntüsü: WebP (yaklaşık %40 küçük), desteklemeyen tarayıcıya JPG."""
    return (f'<picture><source type="image/webp" srcset="[[root]]ekran/site/[[lang]]-{img}.webp">'
            f'<img src="[[root]]ekran/site/[[lang]]-{img}.jpg" width="2400" height="1397" {attrs}></picture>')


def make_webp():
    """docs/ekran/site/*.jpg → .webp (yalnız eksik ya da eskiyse)."""
    from PIL import Image
    d = os.path.join(ROOT, "docs/ekran/site")
    for n in sorted(os.listdir(d)):
        if not n.endswith(".jpg"):
            continue
        src, dst = os.path.join(d, n), os.path.join(d, n[:-4] + ".webp")
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
            Image.open(src).save(dst, "WEBP", quality=80, method=6)
            print("webp:", n[:-4])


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
    "t2": '<svg viewBox="0.5 0.5 24 24"><path d="M5 19V11M10 19V6M15 19v-5M20 19V9"/></svg>',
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


# Sürüm notlarının etiket ikonları ([ikon] → çizgi ikon). Kaynak: soundify/assets/yenilikler/<dil>.md
NOTE_ICONS = {
    "istatistik": ICONS["t2"],
    "soz": ICONS["t3"],
    "ses": FEAT_ICONS[1],
    "telefon": FEAT_ICONS[0],
    "guncelle": FEAT_ICONS[8],
    "kilit": '<svg viewBox="0 0.5 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V8a3.5 3.5 0 0 1 7 0v2.5"/></svg>',
    "hiz": '<svg viewBox="0 0 24 24"><path d="M13.5 3 5.5 13.5h6l-1 7.5 8-10.5h-6z"/></svg>',
    "sihir": '<svg viewBox="1.25 0 24 24"><path d="M12 3.5l1.6 4.9 4.9 1.6-4.9 1.6L12 16.5l-1.6-4.9L5.5 10l4.9-1.6z"/><path d="M18.5 15.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/></svg>',
    "guvenlik": '<svg viewBox="0 0 24 24"><path d="M12 3.5l7 2.8v5.2c0 4.3-2.9 7.6-7 9-4.1-1.4-7-4.7-7-9V6.3z"/><path d="M9 12l2 2 4-4"/></svg>',
    "duzelt": '<svg viewBox="1.2 0.65 24 24"><path d="M14.5 5.5a4 4 0 0 0 4.9 4.9l-8.8 8.8a2.1 2.1 0 0 1-3-3l8.8-8.8a4 4 0 0 0-1.9-1.9z"/></svg>',
    "baslangic": '<svg viewBox="0 0 24 24"><path d="M12 3.5v7.6"/><path d="M7.3 7.1a7.5 7.5 0 1 0 9.4 0"/></svg>',
    "devam": '<svg viewBox="0 0 24 24"><path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v4h-4"/><path d="M10.4 9.3l4.6 2.7-4.6 2.7z"/></svg>',
    "sayfa": '<svg viewBox="0 0 24 24"><rect x="3.5" y="4.5" width="17" height="15" rx="3"/><path d="M3.5 9.5h17M8 14h8"/></svg>',
    "uyku": '<svg viewBox="0 0 24 24"><path d="M4 9.5h12v5.5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 11h1.6a2.6 2.6 0 0 1 0 5.2H16"/><path d="M7.4 4.4v2.3M11.4 4.1v2.6"/></svg>',
    "gorunum": ICONS["t5"],
    "ayar": FEAT_ICONS[3],
}
# SOUNDIFY_SRC: uygulama deposunun yolu (varsayılan: yandaki soundify/; ör. bir worktree).
NOTES_SRC = os.path.join(os.environ.get("SOUNDIFY_SRC") or os.path.join(os.path.dirname(ROOT), "soundify"), "assets", "yenilikler")


def load_notes(lang):
    """Uygulamanın "Yenilikler" dosyasını okur: [{"v": "0.5.5", "items": [{"i", "t", "d"}]}], en yenisi başta.
    Kaynak yoksa (başka bir makinede derleme) daha önce yazılmış docs/notes/<dil>.json kullanılır."""
    import json
    src = os.path.join(NOTES_SRC, f"{lang}.md")
    if not os.path.exists(src):
        with open(os.path.join(ROOT, f"docs/notes/{lang}.json")) as f:
            return json.load(f)["versions"]
    out, cur = [], None
    for line in open(src, encoding="utf-8"):
        line = line.strip()
        if line.startswith("## "):
            cur = {"v": line[3:].strip(), "items": []}
            out.append(cur)
        elif line.startswith("- ") and cur is not None:
            m = re.match(r"- \[(\w+)\]\s*(.*)", line)
            icon, rest = (m.group(1), m.group(2)) if m else ("", line[2:])
            title, sep, desc = rest.partition(": ")
            if not sep:
                title, desc = "", rest
            cur["items"].append({"i": icon if icon in NOTE_ICONS else "", "t": title.strip(), "d": desc.strip()})
    return out


def write_notes(lang, versions):
    import json
    path = os.path.join(ROOT, f"docs/notes/{lang}.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"icons": NOTE_ICONS, "versions": versions}, f, ensure_ascii=False, separators=(",", ":"))


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def notes_html(items):
    """Bir sürümün notları; download.js ve versions.js aynı biçimi üretir."""
    rows = []
    for it in items:
        ic = NOTE_ICONS.get(it["i"], "")
        head = f"<b>{esc(it['t'])}</b>" if it["t"] else ""
        desc = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(it["d"]))
        rows.append(f'<li><span class="rn-ic" aria-hidden="true">{ic}</span><div>{head}<p>{desc}</p></div></li>')
    return '<ul class="rn">' + "".join(rows) + "</ul>"


def released():
    """Bu depodaki sürüm etiketleri (yeniden eskiye): yayımlanmamış bir notun sürümü sayfada görünmesin."""
    import subprocess
    try:
        tags = subprocess.run(["git", "-C", ROOT, "tag", "-l", "v*"], capture_output=True, text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return []
    key = lambda t: tuple(int(x) if x.isdigit() else 0 for x in t[1:].split("."))
    return [t[1:] for t in sorted(tags, key=key, reverse=True)]


NOTES = {}
RELEASED = []


# Sık sorulanlar: sayfada açılır liste, <head>'de FAQPage. Cevaplar README'deki bilgilerle aynı.
FAQ = {
    "en": [
        ("Do I need Spotify Premium?", "For Spotify, yes: playback needs your own Premium account. SoundCloud works with a free account, your own files need no account at all, and you can use just one of the two."),
        ("Is Soundify free?", "Yes. There are no ads, no subscription and no account with us."),
        ("Does it play lossless audio?", "Your own FLAC, ALAC, WAV and AIFF files play untouched. Spotify streams top out at 320 kbps, because Spotify gives lossless only to its own apps."),
        ("Which systems does it run on?", "Apple Silicon Macs with macOS 12 or later, 64-bit Windows 10 and 11, and 64-bit Linux as an AppImage or a .deb package (Ubuntu 22.04, Debian 12, Fedora 36 or newer). There is no Intel Mac or phone version yet."),
        ("Why does my computer warn me the first time?", "The app is not signed with a paid Apple or Microsoft certificate. On macOS open System Settings → Privacy &amp; Security and press Open Anyway; on Windows choose More info → Run anyway. Installing with Homebrew skips the warning on macOS."),
        ("Does Soundify see my passwords?", "No. Spotify sign-in happens on Spotify's own page in your browser, and Soundify keeps only the key that comes back. Your history, statistics and settings stay on your computer."),
        ("Is it made by Spotify or SoundCloud?", "No. Soundify is an independent app for personal use. Music is streamed, never downloaded or stored."),
    ],
    "tr": [
        ("Spotify Premium gerekiyor mu?", "Spotify için evet: çalmak için kendi Premium hesabın gerekir. SoundCloud ücretsiz hesapla çalışır, kendi dosyaların için hesap bile gerekmez; ikisinden yalnız birini de kullanabilirsin."),
        ("Soundify ücretsiz mi?", "Evet. Reklam yok, abonelik yok, bize hesap açmak yok."),
        ("Kayıpsız ses çalıyor mu?", "Kendi FLAC, ALAC, WAV ve AIFF dosyaların dokunulmadan çalar. Spotify akışları en fazla 320 kbps'tir; Spotify kayıpsız sesi yalnız kendi uygulamalarına veriyor."),
        ("Hangi sistemlerde çalışır?", "macOS 12 ve üstü Apple Silicon Mac'lerde, 64 bit Windows 10 ile 11'de ve 64 bit Linux'ta AppImage ya da .deb paketi olarak (Ubuntu 22.04, Debian 12, Fedora 36 ya da daha yenisi). Intel Mac ve telefon sürümü henüz yok."),
        ("İlk açılışta bilgisayarım neden uyarıyor?", "Uygulama ücretli bir Apple ya da Microsoft sertifikasıyla imzalı değil. macOS'ta Sistem Ayarları → Gizlilik ve Güvenlik'i aç ve Yine de aç'a bas; Windows'ta Ek bilgi → Yine de çalıştır'ı seç. Homebrew ile kurarsan macOS'ta uyarı çıkmaz."),
        ("Soundify şifremi görüyor mu?", "Hayır. Spotify girişi tarayıcında Spotify'ın kendi sayfasında olur; Soundify yalnız dönen anahtarı saklar. Geçmişin, istatistiklerin ve ayarların kendi bilgisayarında kalır."),
        ("Spotify ya da SoundCloud'un uygulaması mı?", "Hayır. Soundify kişisel kullanım için bağımsız bir uygulama. Müzik akış olarak çalar; hiçbir zaman indirilmez ya da saklanmaz."),
    ],
}


def faq_html(lang):
    return "\n".join(f'    <details class="qa"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ[lang])


def unent(s):
    return s.replace("&amp;", "&")


def ld_script(graph):
    import json
    return ('<script type="application/ld+json">\n'
            + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
            + "\n</script>\n")


AUTHOR = {"@type": "Person", "@id": BASE + "#author", "name": "sar0o", "url": "https://github.com/sar0o"}


def app_ld(lang, app=None):
    """SoftwareApplication: ana sayfada head-<dil>.html'deki metinlerin üstüne sürüm, yazar ve ekran görüntüleri eklenir."""
    top = latest(lang)
    home = BASE if lang == "en" else BASE + "tr/"
    app = dict(app or {"@type": "SoftwareApplication", "name": "Soundify", "url": home,
                       "applicationCategory": "MultimediaApplication",
                       "operatingSystem": "macOS 12+ (Apple Silicon), Windows 10, Windows 11, Linux (x86-64)",
                       "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}})
    app["@id"] = BASE + "#app"
    app["softwareVersion"] = top["v"]
    app["releaseNotes"] = BASE + ("download/versions/" if lang == "en" else "tr/indir/surumler/")
    app["screenshot"] = [BASE + f"ekran/site/{lang}-{n}.jpg" for n in ("gece-home", "gece-now", "chill-home", "gece-lyrics")]
    app["author"] = AUTHOR
    app["downloadUrl"] = BASE + ("download/" if lang == "en" else "tr/indir/")
    app["softwareRequirements"] = "Spotify Premium for Spotify playback; a free SoundCloud account for SoundCloud" if lang == "en" else "Spotify çalmak için Spotify Premium; SoundCloud için ücretsiz SoundCloud hesabı"
    app["isAccessibleForFree"] = True
    return app


def page_ld(t, lang, versions=False):
    """İndirme ve sürümler sayfaları: uygulama + sayfa yolu (BreadcrumbList)."""
    home = BASE if lang == "en" else BASE + "tr/"
    dl = BASE + ("download/" if lang == "en" else "tr/indir/")
    crumbs = [("Soundify", home), (DL_TEXT[lang]["d_h"], dl)]
    if versions:
        crumbs.append((t["v_h"], t["url"]))
    bc = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]}
    return ld_script([app_ld(lang), bc])


def feats():
    return "\n".join(
        f'    <li class="rv" style="--k:{i % 3}">{ic}<h3>[[f{i + 1}_h]]</h3><p>[[f{i + 1}_p]]</p></li>'
        for i, ic in enumerate(FEAT_ICONS))


def th_imgs():
    rows = []
    for i, img in enumerate(("gece-now", "gunduz-now", "chill-now")):
        on = 'class="on" ' if i == 0 else ""
        rows.append(pic(img, on + 'data-th="%d" alt="[[th_a%d]]" loading="lazy" decoding="async"' % (i, i + 1)))
    return "\n      ".join(rows)


VIDS = [("sahne", 2400, 1396), ("sozler", 2400, 1396), ("zemin", 2400, 1396)]


def vitrin():
    """Canlı kayıtlar: sekmeler, tek sahne; görünürken oynar, bitince sıradakine geçer."""
    tabs = "".join(
        f'<button type="button" class="vt-tab" role="tab" aria-selected="{str(i == 0).lower()}" data-v="{i}"><span>[[v{i + 1}]]</span><i class="vt-bar"><i></i></i></button>'
        for i in range(4))
    vid = lambda name, w, h: (f'<video muted playsinline preload="none" width="{w}" height="{h}" poster="[[root]]vitrin/{name}.jpg" '
                              f'aria-label="[[v_alt]]"><source src="[[root]]vitrin/{name}.mp4" type="video/mp4"></video>')
    items = [f'<div class="vt-item{" on" if i == 0 else ""}" data-v="{i}" role="tabpanel">{vid(n, w, h)}</div>' for i, (n, w, h) in enumerate(VIDS)]
    items.append('<div class="vt-item vt-minis" data-v="3" role="tabpanel">'
                 f'<div class="vt-mini">{vid("mini", 1200, 440)}</div></div>')
    caps = "".join(f'<p class="vt-cap{" on" if i == 0 else ""}" data-v="{i}">[[v{i + 1}_p]]</p>' for i in range(4))
    return ('  <div class="vt rv" aria-label="[[v_aria]]">\n'
            f'    <div class="vt-tabs" role="tablist">{tabs}</div>\n'
            f'    <div class="vt-stage">{"".join(items)}</div>\n'
            f'    <div class="vt-caps" aria-live="polite">{caps}</div>\n'
            '  </div>')


def shot(img, alt):
    attrs = 'alt="[[' + alt + ']]" loading="lazy" decoding="async"'
    return '<figure class="shot">' + pic(img, attrs) + "</figure>"


BODY = """<body>
[[BOOT]]
<a class="skip" href="#main">[[skip]]</a>

<header class="nav" id="nav">
  <a class="logo" href="[[home]]" aria-label="Soundify">[[LOGO]]SOUNDIFY</a>
  <nav class="links" aria-label="[[nav_aria]]">
    <a href="[[home]]#more">[[n1]]</a><a href="[[home]]#themes">[[n2]]</a><a href="[[home]]#privacy">[[n3]]</a><a href="[[home]]#library">[[n4]]</a><a href="[[VERS]]">[[n5]]</a>
  </nav>
  <div class="nav-end">
    <div class="pal" role="group" aria-label="[[pal_aria]]"><button type="button" data-pal="lime" aria-pressed="true" aria-label="Lime" title="Lime"></button><button type="button" data-pal="soundify" aria-pressed="false" aria-label="Soundify" title="Soundify"></button></div>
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
        <div class="mini-art mem"><b class="big">[[d_v2]]</b><div class="mem-win"><svg viewBox="0 0 400 60" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="mg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" style="stop-color:var(--lime)" stop-opacity=".35"/><stop offset="1" style="stop-color:var(--lime)" stop-opacity="0"/></linearGradient></defs><path class="mem-area" d="[[MEM_AREA]]"/><path class="mem-line" d="[[MEM_LINE]]"/></svg></div></div>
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
[[VITRIN]]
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
      [[TH_IMGS]]
    </div>
    <ul class="th-notes"><li>[[th_n1]]</li><li>[[th_n2]]</li><li>[[th_n3]]</li><li>[[th_n4]]</li></ul>
  </div>
</section>

<section class="sec s-faq" id="faq">
  <header class="sec-head rv"><span class="eyebrow">[[q_k]]</span><h2>[[q_h]]</h2></header>
  <div class="faq rv">
[[FAQ]]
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
  <div class="foot-end"><nav class="foot-links"><a href="[[VERS]]">[[foot_rel]]</a><a href="[[GH]]">GitHub</a><a href="[[other]]" hreflang="[[other_lang]]">[[other_name]]</a></nav><div class="pal" role="group" aria-label="[[pal_aria]]"><button type="button" data-pal="lime" aria-pressed="true" aria-label="Lime" title="Lime"></button><button type="button" data-pal="soundify" aria-pressed="false" aria-label="Soundify" title="Soundify"></button></div></div>
  <p class="foot-note">[[foot_note]]</p>
</footer>

<script src="[[root]]motion.js" defer></script>
</body>
</html>
"""


HEAD_OPEN = r"""<script>(function(d){var c=d.classList,k='sfy-pal',p,w;c.replace('no-js','js');if(matchMedia('(prefers-reduced-motion: reduce)').matches)c.add('rm');setTimeout(function(){c.add('go')},2500);try{p=localStorage.getItem(k)}catch(e){}if(p==='soundify')d.dataset.palette=p;function sync(){var v=d.dataset.palette||'lime';[].forEach.call(document.querySelectorAll('[data-pal]'),function(b){b.setAttribute('aria-pressed',String(b.dataset.pal===v))})}document.addEventListener('DOMContentLoaded',sync);document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-pal]');if(!b)return;var v=w=b.dataset.pal;if((d.dataset.palette||'lime')===v)return;try{localStorage.setItem(k,v)}catch(x){}function go(){if(v==='soundify')d.dataset.palette=v;else delete d.dataset.palette;sync();d.dispatchEvent(new CustomEvent('sfy-pal'))}if(!document.startViewTransition||c.contains('rm')||document.hidden)return go();document.startViewTransition(go).ready.then(function(){d.animate({opacity:[0,1]},{duration:520,easing:'cubic-bezier(.4,0,.6,1)',pseudoElement:'::view-transition-new(root)'})},function(){if(w===v)go()})})})(document.documentElement)</script>"""

DL_TEXT = {
    "en": {
        "out": "docs/download/index.html", "root": "../", "home": "../", "dlpage": "./",
        "other": "../tr/indir/", "other_label": "TR", "other_name": "Türkçe", "lang": "en",
        "title": "Download Soundify for macOS, Windows and Linux",
        "desc": "Download the latest Soundify for macOS (Apple Silicon), Windows 10 and 11, or Linux (AppImage and .deb). Free and native: opens in about a second, no browser engine inside.",
        "url": BASE + "download/",
        "d_h": "Download Soundify",
        "d_sub": "Spotify and SoundCloud in one native player. Free, no account with us, no ads.",
        "d_ver": "Latest version", "d_ver_tpl": "Version {v} · {d}",
        "d_p_mac": "Download for macOS", "d_p_win": "Download for Windows", "d_p_linux": "Download for Linux", "d_p_other": "See downloads",
        "d_alt": "Other platform? <a href=\"#platforms\">All downloads</a> · <a href=\"[[VERS]]\">Older versions</a>",
        "d_mac_req": "macOS 12 or later · Apple Silicon (M1 and newer)",
        "d_win_req": "Windows 10 or 11 · 64-bit",
        "d_lin_req": "64-bit · Ubuntu 22.04, Debian 12, Fedora 36 or newer",
        "d_lin_rec": "The AppImage runs on any distribution without installing and updates itself.",
        "d_lin_btn": "AppImage (x86_64)",
        "d_deb_p": "On Debian, Ubuntu or Mint, the .deb package installs Soundify into your app menu.",
        "d_deb_btn": "Debian package (.deb)",
        "d_lin_steps": "<li><b>AppImage:</b> make it executable with <code>chmod +x Soundify-linux-x86_64.AppImage</code> (or Properties → Allow executing as program), then open it.</li><li><b>.deb:</b> install it with <code>sudo apt install ./soundify-linux-amd64.deb</code>.</li><li>Sign in to Spotify, SoundCloud or both. Either one is optional.</li>",
        "d_rec": "Recommended", "d_you": "This computer", "d_brew": "Install with Homebrew. It also skips the first-launch warning.",
        "d_or": "or download the app",
        "d_win_rec": "Install with the installer. It needs no admin rights, installs to your user folder, and brings later versions in by itself.",
        "d_mac_btn": "Soundify-macos.zip", "d_win_btn": "Windows installer (.exe)",
        "d_mac_steps": "<li>Open the zip and move <b>Soundify.app</b> to Applications.</li><li>The first launch is blocked because the app is not signed with an Apple Developer ID. Open <b>System Settings → Privacy &amp; Security</b> and press <b>Open Anyway</b> at the bottom.</li><li>Sign in to Spotify, SoundCloud or both. Either one is optional.</li>",
        "d_win_steps": "<li>Download and run the installer.</li><li>SmartScreen warns once because the installer is unsigned: <b>More info → Run anyway</b>.</li><li>Sign in to Spotify, SoundCloud or both. Either one is optional.</li>",
        "d_notes_h": "What's new", "d_notes_load": "Loading the release notes…",
        "d_notes_fail": "The release notes are on <a href=\"[[REL]]\">GitHub</a>.",
        "d_i1_h": "Updates itself", "d_i1_p": "Soundify checks for new versions and installs them for you. Every download is checked against its SHA-256 sum and an Ed25519 signature first.",
        "d_i2_h": "Check the file", "d_i2_p": "Each release ships a <code>SHA256SUMS.txt</code>. Compare with <code>shasum -a 256 &lt;file&gt;</code> on macOS, <code>sha256sum &lt;file&gt;</code> on Linux or <code>Get-FileHash &lt;file&gt;</code> in PowerShell.",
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
        "title": "Soundify'ı indir: macOS, Windows ve Linux",
        "desc": "Soundify'ın son sürümünü macOS (Apple Silicon), Windows 10 ve 11 ya da Linux (AppImage ve .deb) için indir. Ücretsiz ve yerel: yaklaşık bir saniyede açılır, içinde tarayıcı motoru yok.",
        "url": BASE + "tr/indir/",
        "d_h": "Soundify'ı indir",
        "d_sub": "Spotify ve SoundCloud tek yerel oynatıcıda. Ücretsiz, bize hesap açmak yok, reklam yok.",
        "d_ver": "Son sürüm", "d_ver_tpl": "Sürüm {v} · {d}",
        "d_p_mac": "macOS için indir", "d_p_win": "Windows için indir", "d_p_linux": "Linux için indir", "d_p_other": "İndirmelere bak",
        "d_alt": "Başka bir sistem mi? <a href=\"#platforms\">Bütün indirmeler</a> · <a href=\"[[VERS]]\">Eski sürümler</a>",
        "d_mac_req": "macOS 12 ya da üstü · Apple Silicon (M1 ve sonrası)",
        "d_win_req": "Windows 10 ya da 11 · 64 bit",
        "d_lin_req": "64 bit · Ubuntu 22.04, Debian 12, Fedora 36 ya da daha yenisi",
        "d_lin_rec": "AppImage kurulum istemez, her dağıtımda çalışır ve kendini günceller.",
        "d_lin_btn": "AppImage (x86_64)",
        "d_deb_p": "Debian, Ubuntu ya da Mint'te .deb paketi Soundify'ı uygulama menüsüne kurar.",
        "d_deb_btn": "Debian paketi (.deb)",
        "d_lin_steps": "<li><b>AppImage:</b> <code>chmod +x Soundify-linux-x86_64.AppImage</code> ile çalıştırılabilir yap (ya da Özellikler → Program olarak çalıştırmaya izin ver), sonra aç.</li><li><b>.deb:</b> <code>sudo apt install ./soundify-linux-amd64.deb</code> ile kur.</li><li>Spotify'a, SoundCloud'a ya da ikisine birden gir. İkisi de zorunlu değil.</li>",
        "d_rec": "Önerilen", "d_you": "Bu bilgisayar", "d_brew": "Homebrew ile kur; ilk açılış uyarısı da çıkmaz.",
        "d_or": "ya da uygulamayı indir",
        "d_win_rec": "Kurulum dosyasıyla kur. Yönetici izni istemez, Soundify'ı kullanıcı klasörüne kurar, sonraki sürümleri kendisi getirir.",
        "d_mac_btn": "Soundify-macos.zip", "d_win_btn": "Windows kurulumu (.exe)",
        "d_mac_steps": "<li>Zip'i aç, <b>Soundify.app</b>'i Uygulamalar'a taşı.</li><li>Uygulama Apple Developer ID ile imzalı olmadığı için ilk açılış durdurulur. <b>Sistem Ayarları → Gizlilik ve Güvenlik</b>'i aç, en alttaki <b>Yine de aç</b>'a bas.</li><li>Spotify'a, SoundCloud'a ya da ikisine birden gir. İkisi de zorunlu değil.</li>",
        "d_win_steps": "<li>Kurulumu indirip çalıştır.</li><li>Kurulum imzasız olduğu için SmartScreen bir kez uyarır: <b>Ek bilgi → Yine de çalıştır</b>.</li><li>Spotify'a, SoundCloud'a ya da ikisine birden gir. İkisi de zorunlu değil.</li>",
        "d_notes_h": "Yenilikler", "d_notes_load": "Sürüm notları yükleniyor…",
        "d_notes_fail": "Sürüm notları <a href=\"[[REL]]\">GitHub</a>'da.",
        "d_i1_h": "Kendini günceller", "d_i1_p": "Soundify yeni sürümü kendisi bulup kurar. Her indirme önce SHA-256 özetine ve Ed25519 imzasına karşı denetlenir.",
        "d_i2_h": "Dosyayı doğrula", "d_i2_p": "Her sürümde bir <code>SHA256SUMS.txt</code> var. macOS'ta <code>shasum -a 256 &lt;dosya&gt;</code>, Linux'ta <code>sha256sum &lt;dosya&gt;</code>, PowerShell'de <code>Get-FileHash &lt;dosya&gt;</code> ile karşılaştır.",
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
    "linux": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7.5 9.5l3 2.5-3 2.5M12.5 15h4"/></svg>',
}

DL_MAIN = """<main id="main" class="dl">
<section class="dl-hero">
  <div class="dl-glow" aria-hidden="true"></div>
  <div class="dl-mark">[[LOGO]]</div>
  <h1>[[d_h]]</h1>
  <p class="dl-sub">[[d_sub]]</p>
  <a class="pill pill-lg dl-primary" id="dl-primary" href="#platforms" data-mac="[[d_p_mac]]" data-win="[[d_p_win]]" data-linux="[[d_p_linux]]">[[d_p_other]]</a>
  <p class="dl-ver" id="dl-ver" data-tpl="[[d_ver_tpl]]">[[d_ver]]</p>
  <p class="dl-alt">[[d_alt]]</p>
</section>

<section class="dl-plats" id="platforms">
  <article class="plat" data-os="mac">
    <header class="plat-head"><span class="plat-ic">[[PI_mac]]</span><div><h2>macOS</h2><p>[[d_mac_req]]</p></div><span class="you">[[d_you]]</span></header>
    <div class="plat-get">
      <div class="plat-rec"><span class="tag">[[d_rec]]</span><p>[[d_brew]]</p>
        <div class="brew"><span class="brew-p" aria-hidden="true">$</span><code><span>brew install --cask</span> <span>sar0o/soundify/soundify</span></code><button type="button" class="copy" data-done="[[foot_copied]]">[[foot_copy]]</button></div>
      </div>
      <p class="plat-or">[[d_or]]</p>
      <a class="plat-btn" data-asset="mac" href="https://github.com/sar0o/soundify-releases/releases/latest/download/Soundify-macos.zip"><span>[[d_mac_btn]]</span><small data-size="mac"></small></a>
    </div>
    <ol class="steps">[[d_mac_steps]]</ol>
  </article>
  <article class="plat" data-os="win">
    <header class="plat-head"><span class="plat-ic">[[PI_win]]</span><div><h2>Windows</h2><p>[[d_win_req]]</p></div><span class="you">[[d_you]]</span></header>
    <div class="plat-get">
      <div class="plat-rec"><span class="tag">[[d_rec]]</span><p>[[d_win_rec]]</p>
        <a class="plat-btn plat-btn-main" data-asset="win" href="[[REL]]/latest"><span>[[d_win_btn]]</span><small data-size="win"></small></a>
      </div>
    </div>
    <ol class="steps">[[d_win_steps]]</ol>
  </article>
  <article class="plat plat-wide" data-os="linux">
    <header class="plat-head"><span class="plat-ic">[[PI_linux]]</span><div><h2>Linux</h2><p>[[d_lin_req]]</p></div><span class="you">[[d_you]]</span></header>
    <div class="plat-get plat-get-2">
      <div class="plat-rec"><span class="tag">[[d_rec]]</span><p>[[d_lin_rec]]</p>
        <a class="plat-btn plat-btn-main" data-asset="linux" href="https://github.com/sar0o/soundify-releases/releases/latest/download/Soundify-linux-x86_64.AppImage"><span>[[d_lin_btn]]</span><small data-size="linux"></small></a>
      </div>
      <div class="plat-rec plat-rec-alt"><p>[[d_deb_p]]</p>
        <a class="plat-btn" data-asset="deb" href="https://github.com/sar0o/soundify-releases/releases/latest/download/soundify-linux-amd64.deb"><span>[[d_deb_btn]]</span><small data-size="deb"></small></a>
      </div>
    </div>
    <ol class="steps steps-row">[[d_lin_steps]]</ol>
  </article>
</section>

<section class="dl-notes">
  <h2 id="notes-h">[[d_notes_h]] <span id="notes-v">· [[LATEST]]</span></h2>
  <div class="notes" id="notes" data-src="[[root]]notes/[[lang]].json" data-v="[[LATEST]]">[[NOTES_HTML]]</div>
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
        "desc": "Every Soundify release for macOS, Windows and Linux, with its date, downloads and release notes.",
        "url": BASE + "download/versions/",
        "v_h": "All versions",
        "v_sub": "Every Soundify release with its downloads and notes. The newest is at the top.",
        "v_back": "Latest version", "v_load": "Loading the releases…",
        "v_fail": "Couldn't load the list. Every release is also on <a href=\"[[REL]]\">GitHub</a>.",
        "v_latest": "Latest", "v_pre": "Pre-release", "v_notes": "Release notes", "v_nonotes": "No notes for this version.",
        "v_mac": "macOS", "v_win": "Windows", "v_linux": "Linux", "v_sums": "SHA256SUMS", "v_page": "On GitHub",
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
        "desc": "macOS, Windows ve Linux için bütün Soundify sürümleri; tarihleri, indirmeleri ve sürüm notlarıyla.",
        "url": BASE + "tr/indir/surumler/",
        "v_h": "Bütün sürümler",
        "v_sub": "Soundify'ın her sürümü, indirmeleri ve notlarıyla. En yenisi en üstte.",
        "v_back": "Son sürüm", "v_load": "Sürümler yükleniyor…",
        "v_fail": "Liste yüklenemedi. Bütün sürümler <a href=\"[[REL]]\">GitHub</a>'da da var.",
        "v_latest": "Son sürüm", "v_pre": "Ön sürüm", "v_notes": "Sürüm notları", "v_nonotes": "Bu sürümün notu yok.",
        "v_mac": "macOS", "v_win": "Windows", "v_linux": "Linux", "v_sums": "SHA256SUMS", "v_page": "GitHub'da",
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
  data-mac="[[v_mac]]" data-win="[[v_win]]" data-linux="[[v_linux]]" data-sums="[[v_sums]]" data-page="[[v_page]]" data-src="[[root]]notes/[[lang]].json">
[[VLIST]]
</section>
<template id="v-fail"><p class="muted vl-load">[[v_fail]]</p></template>
<p class="v-foot"><span>[[v_warn]]</span><a href="[[REL]]">[[v_gh]] →</a></p>
</main>
"""


def dl_head(t, alt_en=BASE + "download/", alt_tr=BASE + "tr/indir/", ld=""):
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
<meta property="og:locale" content="{'en_US' if t['lang'] == 'en' else 'tr_TR'}">
<meta property="og:locale:alternate" content="{'tr_TR' if t['lang'] == 'en' else 'en_US'}">
<meta property="og:url" content="{t['url']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{BASE}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Soundify — Spotify + SoundCloud">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t['title']}">
<meta name="twitter:description" content="{t['desc']}">
<meta name="twitter:image" content="{BASE}og.jpg">
<link rel="icon" href="{t['root']}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{t['root']}apple-touch-icon.png">
<link rel="manifest" href="{t['root']}site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Michroma&display=swap">
<link rel="stylesheet" href="{t['root']}style.css">
{ld}</head>
"""


def fill(text, t):
    # iki tur: metinlerin içinde de [[REL]] gibi yer tutucular var
    for _ in range(2):
        text = re.sub(r"\[\[(\w+)\]\]", lambda m: t[m.group(1)], text)
    return text


def latest(lang):
    """Sayfada gösterilecek en yeni sürümün notları: yayımlanmış en yeni etiket (yoksa notların ilki)."""
    by_v = {x["v"]: x for x in NOTES[lang]}
    for v in RELEASED:
        if v in by_v:
            return by_v[v]
    return NOTES[lang][0]


def common(t, lang):
    t.update(REL=REL, GH=GH, LOGO=LOGO, BOOT=HEAD_OPEN, lang=lang, other_lang="tr" if lang == "en" else "en",
             pal_aria="Colour palette" if lang == "en" else "Renk paleti")
    t["VERS"] = t["home"] + ("download/versions/" if lang == "en" else "indir/surumler/")
    t["DL"] = t["dlpage"]


def render_dl(lang):
    t = dict(DL_TEXT[lang])
    common(t, lang)
    t["PI_mac"], t["PI_win"], t["PI_linux"] = PLAT_ICONS["mac"], PLAT_ICONS["win"], PLAT_ICONS["linux"]
    top = latest(lang)
    t["LATEST"], t["NOTES_HTML"] = top["v"], notes_html(top["items"])
    nav = BODY[BODY.index('<a class="skip"'):BODY.index('</header>') + len('</header>')]
    foot = BODY[BODY.index('<footer class="foot">'):BODY.index('</footer>') + len('</footer>')]
    body = ('<body class="page-dl">\n[[BOOT]]\n' + nav.replace('<a class="pill pill-sm" href="[[DL]]">', '<a class="pill pill-sm" href="#platforms">')
            + "\n\n" + DL_MAIN + "\n" + foot + '\n\n<script src="[[root]]download.js" defer></script>\n</body>\n</html>\n')
    write_page(t["out"], dl_head(t, ld=page_ld(t, lang)) + fill(body, t))


def vlist(t, lang):
    """Betiksiz liste: bu depoda etiketi olan sürümler, sayfanın dilindeki notlarıyla. versions.js açılınca
    GitHub'daki listeyle (indirmeler, tarihler) değiştirir."""
    by_v = {x["v"]: x for x in NOTES[lang]}
    cards = []
    for n, v in enumerate(x for x in RELEASED if x in by_v):
        tag = f'<span class="v-tag">{t["v_latest"]}</span>' if n == 0 else ""
        cards.append(
            f'<article class="ver{" ver-latest" if n == 0 else ""}" id="v{v}"><header class="v-head"><h2>{v}</h2>{tag}</header>'
            f'<div class="v-dls"><a class="v-gh" href="{REL}/tag/v{v}">{t["v_page"]} ↗</a></div>'
            f'<details class="v-notes"{" open" if n == 0 else ""}><summary>{t["v_notes"]}</summary>'
            f'<div class="notes">{notes_html(by_v[v]["items"])}</div></details></article>')
    return "\n".join(cards) or f'<p class="muted vl-load">{t["v_load"]}</p>'


def render_versions(lang):
    t = dict(VER_TEXT[lang])
    common(t, lang)
    t["VLIST"] = vlist(t, lang)
    nav = BODY[BODY.index('<a class="skip"'):BODY.index('</header>') + len('</header>')]
    foot = BODY[BODY.index('<footer class="foot">'):BODY.index('</footer>') + len('</footer>')]
    body = ('<body class="page-dl">\n[[BOOT]]\n' + nav + "\n\n" + VER_MAIN + "\n" + foot
            + '\n\n<script src="[[root]]versions.js" defer></script>\n</body>\n</html>\n')
    write_page(t["out"], dl_head(t, BASE + "download/versions/", BASE + "tr/indir/surumler/", ld=page_ld(t, lang, versions=True)) + fill(body, t))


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
            .replace("[[FAQ]]", faq_html(lang))
            .replace("[[TH_IMGS]]", th_imgs())
            .replace("[[VITRIN]]", vitrin())
            .replace("[[SHOT_STATS]]", shot("gece-stats", "s2_alt"))
            .replace("[[MEM_LINE]]", line).replace("[[MEM_AREA]]", area))
    body = fill(body, t)
    head = open(os.path.join(ROOT, f"tools/site/head-{lang}.html")).read().replace("{ROOT}", t["root"]).replace("{BASE}", BASE)
    # head-<dil>.html'deki uygulama kaydı zenginleştirilir; site, yayıncı ve SSS eklenir.
    import json
    m = re.search(r'<script type="application/ld\+json">\s*(.*?)\s*</script>\n', head, re.S)
    app = app_ld(lang, json.loads(m.group(1))["@graph"][0])
    site = {"@type": "WebSite", "@id": BASE + "#site", "url": BASE, "name": "Soundify", "inLanguage": ["en", "tr"], "publisher": AUTHOR}
    faq = {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": unent(a)}} for q, a in FAQ[lang]]}
    head = head[:m.start()] + ld_script([app, site, faq]) + head[m.end():]
    write_page(t["out"], head + body)


CHANGED = {}


def asset_tag(name):
    """Dosyanın içerik özeti: değişince adres de değişir, tarayıcı eski kopyayı kullanmaz."""
    import hashlib
    with open(os.path.join(ROOT, "docs", name), "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def write_page(rel, html):
    """Sayfayı yazar; içerik değiştiyse site haritasındaki tarihi bugüne çeker."""
    for name in ("style.css", "motion.js", "download.js", "versions.js"):
        html = html.replace(f'{name}"', f'{name}?v={asset_tag(name)}"')
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    CHANGED[rel] = old != html
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("yazıldı:", rel)


# (yol, EN adresi, TR adresi): her sayfa çifti site haritasında birbirine hreflang ile bağlanır.
PAGES = [("", "tr/"), ("download/", "tr/indir/"), ("download/versions/", "tr/indir/surumler/")]
OUT = {"": "docs/index.html", "tr/": "docs/tr/index.html", "download/": "docs/download/index.html",
       "tr/indir/": "docs/tr/indir/index.html", "download/versions/": "docs/download/versions/index.html",
       "tr/indir/surumler/": "docs/tr/indir/surumler/index.html"}


def write_sitemap():
    import datetime
    path = os.path.join(ROOT, "docs/sitemap.xml")
    old = open(path).read() if os.path.exists(path) else ""
    today = datetime.date.today().isoformat()
    rows = []
    for en, tr in PAGES:
        for u in (en, tr):
            m = re.search(r"<loc>" + re.escape(BASE + u) + r"</loc>\s*<lastmod>([\d-]+)</lastmod>", old)
            mod = m.group(1) if m and not CHANGED.get(OUT[u], True) else today
            rows.append(f"""  <url>
    <loc>{BASE + u}</loc>
    <lastmod>{mod}</lastmod>
    <xhtml:link rel="alternate" hreflang="en" href="{BASE + en}"/>
    <xhtml:link rel="alternate" hreflang="tr" href="{BASE + tr}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{BASE + en}"/>
  </url>""")
    with open(path, "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
                '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "docs/robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n")
    print("yazıldı: docs/sitemap.xml, docs/robots.txt")


def write_manifest():
    import json
    m = {"name": "Soundify", "short_name": "Soundify", "description": "Spotify and SoundCloud in one desktop app.",
         "start_url": "./", "scope": "./", "display": "browser", "background_color": "#0b0c0a", "theme_color": "#0b0c0a",
         "icons": [{"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
                   {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"}]}
    with open(os.path.join(ROOT, "docs/site.webmanifest"), "w") as f:
        json.dump(m, f, indent=1)
        f.write("\n")


if __name__ == "__main__":
    make_webp()
    RELEASED[:] = released()
    for lang in TEXT:
        NOTES[lang] = load_notes(lang)
        write_notes(lang, NOTES[lang])
    for lang in TEXT:
        render(lang)
        render_dl(lang)
        render_versions(lang)
    write_sitemap()
    write_manifest()
