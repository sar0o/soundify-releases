# Yayılma — elle atılacak adımlar

Bu dosya, Soundify'ın aramalarda bulunabilmesi için **senin** yapman gerekenleri sırayla
listeliyor. Site dosyaları (`docs/`), README ve sürüm notu girişi hazır; aşağıdakiler dışarıya
dokunduğu için bilerek yapılmadı.

Sırayı bozma: 1–3 olmadan 4–6'nın anlamı yok.

---

## 1. GitHub Pages'i aç (5 dakika, en önemli adım)

1. <https://github.com/sar0o/soundify-releases/settings/pages>
2. **Source**: `Deploy from a branch`
3. **Branch**: `main`, klasör: **`/docs`** → **Save**
4. 1–2 dakika sonra site burada olur:
   - <https://sar0o.github.io/soundify-releases/> (İngilizce)
   - <https://sar0o.github.io/soundify-releases/tr/> (Türkçe)
5. Aynı ayarlar sayfasında **Enforce HTTPS** işaretli olsun.

Açıldıktan sonra kontrol et: iki sayfa da açılıyor mu, ekran görüntüleri geliyor mu,
`/sitemap.xml` ve `/robots.txt` açılıyor mu.

> Kendi alan adın olursa (ör. `soundify.app`) bu adresler değişir. O zaman `docs/` içindeki
> `index.html`, `tr/index.html`, `sitemap.xml` ve `robots.txt` dosyalarındaki
> `https://sar0o.github.io/soundify-releases/` adresini yenisiyle değiştirmek gerekir.
> Kendi alan adı aramada gerçekten daha güçlüdür; acelesi yok ama ileride düşün.

## 2. Depo açıklaması ve konular (topics)

Depo sayfasındaki açıklama, Google'ın GitHub depoları için gösterdiği metindir. Şu an açıklama
yok. Sağ üstteki ⚙ (About) ile gir, ya da tek komutla:

```bash
gh repo edit sar0o/soundify-releases --description "Soundify — a native desktop music player that plays Spotify and SoundCloud from one library and one queue. Rust + egui, no Electron. macOS & Windows." --homepage "https://sar0o.github.io/soundify-releases/"
```

```bash
gh repo edit sar0o/soundify-releases --add-topic spotify --add-topic soundcloud --add-topic music-player --add-topic rust --add-topic egui --add-topic desktop-app --add-topic macos --add-topic windows --add-topic spotify-client --add-topic soundcloud-client --add-topic music --add-topic audio-player
```

Homebrew tap'ına da aynı mantıkla:

```bash
gh repo edit sar0o/homebrew-soundify --description "Homebrew tap for Soundify — Spotify + SoundCloud in one native desktop music player (brew install --cask sar0o/soundify/soundify)" --homepage "https://sar0o.github.io/soundify-releases/"
```

### Ana depo (`sar0o/soundify`) — senin kararın

Kod deposu gizli olduğu için README'si aramada hiç çıkmıyor. Bu, bulunabilirlikteki en büyük
tek eksik: GitHub'da "spotify soundcloud client" aratan biri onu göremiyor, yıldızlayamıyor.
Herkese açmak aramada ciddi fark eder ama kodu açmak demektir — **buna ben karar veremem.**
Açmaya karar verirsen önce şunlara bak: depo geçmişinde anahtar/token kalmış mı, lisans ne
olacak. Açmazsan da sorun değil; site ve sürüm deposu işi büyük ölçüde görür.

## 3. Google ve Bing'e siteyi tanıt

**Google Search Console** — <https://search.google.com/search-console>

1. **URL prefix** türünde mülk ekle: `https://sar0o.github.io/soundify-releases/`
2. Doğrulama: `github.io` alt klasörü olduğu için **HTML dosyası** yöntemi işe yarar —
   Google'ın verdiği `google*.html` dosyasını `docs/` içine koyup push et, sonra Doğrula.
   (HTML etiketi yöntemi de olur: verdiği `<meta name="google-site-verification" ...>`
   satırını `docs/index.html` içindeki `<head>`'e ekle.)
3. **Sitemaps** → `sitemap.xml` yaz → Gönder.
4. **URL Inspection** ile iki sayfayı da tek tek "Request indexing" yap.

**Bing Webmaster Tools** — <https://www.bing.com/webmasters>. Google Search Console'dan içe
aktarma seçeneği var, 2 dakika sürer. (ChatGPT arama sonuçları Bing'den besleniyor, bu yüzden
boşa değil.)

## 4. Paylaşım önizlemesini doğrula

Siteyi bir yere atmadan önce kartın düzgün çıktığını gör:

- <https://cards-dev.twitter.com/validator> (X/Twitter)
- Discord'da kendine bir mesajda linki at, kart çıkıyor mu bak.
- <https://developers.facebook.com/tools/debug/>

Beklenen görüntü: koyu zemin, "Soundify", yeşilden turuncuya "Spotify + SoundCloud in one app".

## 5. Dizinlere ekle

Bunlar "duyuru" değil, kalıcı liste kayıtları — aramada uzun ömürlü oldukları için en çok
getirisi olan adım. Hesap açman gerekiyor.

| Yer | Ne yapılır |
|---|---|
| **AlternativeTo** — <https://alternativeto.net> | Yeni uygulama ekle. "Alternative to" olarak **Spotify**, **SoundCloud**, **MellowPlayer**, **Psst**, **Nuclear** seç. Kategori: Audio & Music → Music Player. Ekran görüntülerini yükle. |
| **Product Hunt** — <https://producthunt.com> | Tek seferlik lansman. Salı–Perşembe, Türkiye saatiyle sabah 10:00'dan önce (PT 00:01) yayınlanır. Aşağıda metin var. |
| **Awesome listeleri** | `awesome-rust` (Applications → Audio), `awesome-macos-apps`, `awesome-windows`, `awesome-selfhosted` değil. Her birine küçük bir PR: tek satır, alfabetik yere. |
| **Slant / Softpedia / MacUpdate** | İsteğe bağlı, düşük öncelik. |

## 6. Duyur (hazır metinler)

Hepsini aynı gün atma; biri iyi giderse ötekini ertele. Her yerde kuralı oku — r/rust ve
Hacker News kendi işini tanıtmaya izin verir, ama reklam diliyle yazarsan silerler.

### Hacker News — Show HN

Başlık (80 karakter sınırı var):

> Show HN: Soundify – a native desktop player that merges Spotify and SoundCloud

İlk yorum olarak:

> I kept two apps open all day: Spotify for everything released properly, SoundCloud for
> remixes, DJ sets and fan uploads that never make it anywhere else. Nothing played them in one
> place, so I wrote Soundify.
>
> It's Rust + egui — no Electron, no embedded browser. Both services end up in one library and
> one queue, so a Spotify track and a SoundCloud upload play back to back with crossfade in
> between, and your own FLAC files sit in the same window. It also registers as a Spotify
> Connect device, does word-synced lyrics from several sources, keeps listening statistics, and
> has an equalizer and a theme file you can edit.
>
> Honest limits: Spotify only gives lossless to its own apps, so streams top out at 320 kbps;
> there's no Canvas; macOS is Apple Silicon only and there's no Linux build yet. Spotify
> playback needs your own Premium account. Both services disallow unofficial clients, so this is
> a personal-use tool — it never downloads or stores audio.
>
> Builds for macOS and Windows: https://sar0o.github.io/soundify-releases/

### r/rust

Başlık:

> Soundify: a native Spotify + SoundCloud desktop player in Rust and egui (~200 MB RAM)

Gövde: yukarıdaki HN metni, sonuna teknik bir paragraf ekle — librespot ile Spotify oturumu,
SoundCloud api-v2 üzerinden HLS/AAC, ikisinin ortak ses hattı (crossfade + EQ), SQLite'ta geçmiş,
egui ile GPU'da çizilen arayüz. r/rust teknik ayrıntıyı sever, pazarlama cümlesini sevmez.

### r/soundcloud, r/truespotify, r/spotify

Başlık:

> I made a desktop app that plays Spotify and SoundCloud in the same queue

Kısa tut: ne olduğu, ekran görüntüsü, link, "ücretsiz, Premium kendi hesabın" notu.
**Uyarı:** r/spotify resmi olmayan istemcilere sert; önce kurallarını oku, silinirse ısrar etme.
r/soundcloud ve r/truespotify daha rahat.

### r/macapps, r/windowsapps, r/software

Başlık:

> Soundify — Spotify and SoundCloud in one native app (free, macOS & Windows)

### Product Hunt

- **Tagline (60 karakter):** `Spotify and SoundCloud in one native desktop player`
- **Description:** HN metninin ilk iki paragrafı.
- Ekran görüntüleri: `docs/ekran/` içindeki dördü. İlk görsel `ana-sayfa.png` olsun.

### X / Twitter

> Two music apps open all day got old, so I built one.
>
> Soundify plays Spotify and SoundCloud from the same queue — a Spotify track, then a SoundCloud
> remix, crossfaded. Native Rust, no Electron, ~200 MB.
>
> Free for macOS and Windows 👇
> https://sar0o.github.io/soundify-releases/

---

## Bugün neredeyiz, ne zaman ne bekleyelim

**Ölçüm (1 Aralık 2026, siteden önce):** hedef aramaların hiçbirinde Soundify yok — "spotify and
soundcloud in one app", "soundcloud spotify combined player", "spotify soundcloud desktop client",
"tek uygulamada spotify ve soundcloud". Çıkanlar: MellowPlayer (web sarmalayıcı), Harmony (2016,
bırakılmış), Moosync (SoundCloud yok), Auryo/Soundnode (yalnız SoundCloud), Psst ve Spotifast
(yalnız Spotify, Rust/egui). Soundify'ın adı arandığında da çıkmıyor; Google için şu an var
olmayan bir şey, çünkü indekslenebilir tek sayfası bile yoktu.

**İyi haber:** alan gerçekten boş. "İki servisi tek kuyrukta çalan native masaüstü uygulaması"
tarifine uyan bakımlı bir proje yok. Rakip az ve eski olduğu için üst sıralara çıkmak
olağanüstü bir SEO işi gerektirmiyor — sadece ortada bir sayfanın olması gerekiyor.

**Dürüst takvim** (1–3. adımlar yapıldıktan sonra):

| Ne zaman | Ne beklemeli |
|---|---|
| 2–7 gün | Site Google'a girer. Kendi adıyla ("Soundify spotify soundcloud") aratınca çıkar. |
| 2–6 hafta | Uzun kuyruklu aramalarda görünmeye başlar: "spotify and soundcloud in one app", "play spotify and soundcloud together". İlk sayfa olmayabilir. |
| 2–4 ay | Dizin kayıtları (AlternativeTo) ve varsa bir HN/Reddit paylaşımının bıraktığı bağlantılar oturur; hedef aramalarda ilk sayfa gerçekçi hale gelir. |
| 6 ay+ | "spotify soundcloud desktop client" gibi daha rekabetli terimler, ancak gerçek kullanıcı ve bağlantı birikirse. |

**Beklememesi gerekenler:** "spotify desktop" ya da "music player" gibi genel terimlerde hiçbir
zaman çıkmayacak — orada Spotify'ın kendisiyle yarışılmıyor. Bir de isim sorunu: "Soundify"
adını kullanan başka ürünler var, bu yüzden tek başına "soundify" aramasında üste çıkmak zor.
Bunun çaresi SEO değil, hep "Soundify Spotify SoundCloud" diye birlikte anılmak — yukarıdaki
bütün metinler bilerek öyle yazıldı.

**Takip:** Search Console'da ayda bir "Performance" sekmesine bak. Hangi aramalarla geldiklerini
orada görürsün; gerçek ziyaretçinin yazdığı kelimeler, bizim tahminimizden daha değerli — sayfanın
başlıklarını zamanla onlara göre düzeltmek en verimli iş olur.

**Yapılmayacaklar:** sahte yıldız, sahte yorum, anahtar kelime doldurma, gizli metin, aynı metni
onlarca yere kopyalayıp yapıştırma. Hepsi kısa vadede bile işe yaramıyor, uzun vadede cezalı.
