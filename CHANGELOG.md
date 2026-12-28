## 12 Aralık 2026 — Birleşik Güne Bir Söz kataloğu

- Kaynak/lisans sayfası v3 birleşik havuzunu gösteriyor: 1.340 kalite incelemesinden kalmış Vikisöz alıntısı + 1.000 kaynaklı eser alıntısı, toplam 2.340 ve 73 eser. v1 uyumluluk dosyası 1.340'a filtrelendi; eski havuzdan çıkarılan 1.348 kayıt artık bu uç noktada sunulmuyor. v2 önceki uygulamalar için korunuyor.
- Yerel `generate.py --publish` başarılı; commit `dbe7909` main’e gönderildi. Canlı HTTPS: v3 2.340 kayıt, v1 1.340 kayıt ve kaynak sayfası HTTP 200 döndürdü.

# Değişiklik günlüğü

## 28 Aralık 2026 — Tanıtım metinleri ve ekranlar

- Güne Bir Söz 1.1.8 (Türkçe ve İngilizce) ve Kuruşhane 1.0.6 (gelir, para ve borç, dövizli harcama, uygulama kilidi) özelliklerine göre metinler yenilendi.
- Ekranlar yayındaki sürümlerden, kurgusal verilerle yeniden çekildi. İkinci telefonlar artık İngilizce ekranı ve Hareketler'i gösteriyor; `gunebirsoz-kesfet.webp` ve `kurushane-odemeler.webp` kaldırıldı.

## 28 Aralık 2026 — Güne Bir Söz Google Play'de

- Ana sayfa kartı ve tanıtım sayfası "Google Play Türkiye’de yayında" diyor; ana düğme mağaza sayfasına gidiyor (`generate.py` → `PLAY`).

## 25 Aralık 2026 — Kuruşhane Google Play'de

- Ana sayfa kartı ve tanıtım sayfası "Google Play Türkiye’de yayında" diyor; ana düğme mağaza sayfasına gidiyor, sayfa içi bağlantı yanında duruyor. Yayındaki uygulamalar `generate.py` içindeki `PLAY` sözlüğünde.

## 22 Aralık 2026 — Site iyileştirmeleri

- Tablet genişliğinde açılış yazısı logodan ayrıldı, telefonlar büyüdü. Logoya "Çevirmek için sürükle" ipucu eklendi (ilk dokunuşta kaybolur).
- Gizlilik menüsü iki uygulamayı da listeliyor (ana sayfa ve 404). Alt bilgi, e-posta ve uygulama bağlantılarının dokunma alanı büyüdü.
- Sayfa simgesi 191 KB yerine 14 KB (`arthyra-icon-128.png`). Paylaşım görseli ve README yeni tasarıma göre yenilendi.

## 21 Aralık 2026 — 3D arayüz

- Ana sayfa yeniden tasarlandı: marka logosu sürüklenip döndürülebilen gerçek 3D bakır heykel (three.js 0.180.0, siteden sunulur); uygulamalar kendi renklerinde tam genişlik bölümlerde, ekran parçaları öne çıkan CSS 3D telefonlarla. Tanıtım sayfaları aynı telefonları kullanır.
- Ortak görünüm yenilendi: Figtree fontu (siteden), açık zemin, bakır kapanış bandı. Politika, kaynaklar ve 404 sayfaları yalnız görünüm değiştirdi, metinleri aynı.
- Ana sayfadaki Yunus Emre örnek alıntısı ve örnek harcama listesi yerini gerçek uygulama ekranlarına bıraktı.

## 12 Aralık 2026 — Güne Bir Söz editoryal kataloğu

- Kaynak/çeviri/kullanım incelemesi üretici koşullarını geçen 1.000 alıntı `docs/gunebirsoz/sozler-v2.json` dosyasına eklendi. Dört eserdeki 91 kayıt ek ülke/kullanım incelemesi beklediği için katalog dışında tutuldu.
- `generate.py --publish` ile Güne Bir Söz kaynaklar sayfası, v2 kataloğunun 73 eser kaydını, tarihî baskıları ve kullanım dayanaklarını gösteriyor. v1 kataloğu ve atıf bölümü korundu. Commit `a3e836b` main'e gönderildi; v2 JSON ve kaynak sayfası canlı HTTPS üzerinden sırasıyla `200 application/json` ve 200 döndü. Eski uygulama sürümleri v1 kullanmayı sürdürür; uygulama güncellemesi yapılmadı.

## 11 Aralık 2026

- Güne Bir Söz kaynaklar sayfası, editoryal katalog bulunduğunda eser, baskı ve kullanım dayanağını listeler. Gizlilik metni, bağlantı açıldığında tarayıcının ilgili kaynak sitesine bağlandığını açıklar. Yerel üretim doğrulandı. V2 kataloğu henüz yayımlanmadı.

## 10 Aralık 2026

- Güne Bir Söz (`/gunebirsoz/`) ve Kuruşhane (`/kurushane/`) için özellikleri, uygulamadan ekran görüntülerini, destek ve gizlilik bağlantılarını içeren ayrı sayfalar eklendi. Ana sayfa iki ürüne doğrudan bağlanıyor, site haritası yedi canonical URL içeriyor.
- Ana sayfada Osmanlı Seferi kartı kaldırıldı, yerine Kuruşhane kartı geldi (simge `docs/assets/kurushane-icon.png` 144 px, `../harcama-takibi/design/icon/kurushane-icon-512.png`'den; örnek verili aylık özet kartı `.ledger-sample`). Meta açıklama, bölüm başlığı ("Uygulamalarımız") ve iki uygulamanın durum satırı ("Google Play'de kapalı testte") güncellendi.
- Alt bilgiye ve 404 sayfasına Kuruşhane gizlilik bağlantısı eklendi. Uygulama kartındaki ikincil bağlantılar arasında boşluk yoktu ("Privacy policyKaynaklar…"); `.app .actions` ile düzeltildi. Kullanılmayan `.game` CSS'i silindi.
- Doğrulama: `python generate.py`, yerel önizlemede masaüstü ve 375 px görünüm, konsol hatası yok. `1015dde` ile yayımlandı, canlıda doğrulandı.
- CSS bağlantısı içerik özetiyle sürümlenir (`site.css?v=<sha256[:10]>`, `generate.py/CSS_VERSION`). GitHub Pages CSS'i 10 dk önbellekliyor; yayından hemen sonra tarayıcıda eski stil (bitişik bağlantılar) görüldü.

## 9 Aralık 2026

- `generate.py`, Kuruşhane'nin Türkçe gizlilik politikasını üretir. URL site haritasına eklendi.

## 5 Aralık 2026

- 18 Kasım'da hazırlanan site adı yapılandırılmış verisi, içerik bağlantıları ve sadeleştirilmiş site haritası GitHub Pages'e yayımlandı; canlı HTTP 200, JSON-LD ve XML doğrulandı.
- Search Console site haritası yeniden gönderimi kabul etti. Gönderimden hemen sonra rapor eski okunamama durumunu koruyor; başarılı işlenme henüz doğrulanmadı.

## 18 Kasım 2026

- Ana sayfaya Arthyra Studio site adı için `WebSite` yapılandırılmış verisi ve Güne Bir Söz'ün iki dilde gizlilik politikası ile kaynaklarına doğrudan bağlantılar eklendi.
- Site haritasındaki ortak `lastmod` kaldırıldı. Dört canonical URL korunuyor.

## 9 Kasım 2026

- Söz kataloğu dünya yazarlarıyla genişledi: 346 yazar, 2.688 söz (önce 141 / 1.910). Kaynaklar sayfası yeniden üretildi.

## 4 Kasım 2026

- "Kaynaklar ve lisans" sayfası (`/gunebirsoz/kaynaklar/`) eklendi: katalogdaki 141 yazarın Vikisöz sayfa sürümü ve katkıda bulunanlar bağlantıları, CC BY-SA 4.0 ve derleme açıklaması.
- `docs/gunebirsoz/sozler-v1.json` söz kataloğu yayımlandı (141 yazar, 1.910 söz); gizlilik politikası 1.1.2'nin kataloğu bu siteden indirdiğini ve cihazdaki sıra bilgisini anlatacak şekilde güncellendi.
- Canonical/hreflang/Open Graph etiketleri, `og-image.jpg`, `sitemap.xml`, `robots.txt` Sitemap satırı ve markalı `404.html` eklendi; görünen içerik değişmedi.
- Play Console gizlilik politikası URL'si yeni adrese çevrildi (Google incelemesine gönderildi).
- Özel alan adı `arthyrastudio.info` bağlandı (`docs/CNAME`, Squarespace DNS, GitHub alan adı doğrulaması); `site.json` `base_url` güncellendi.
- `GUNCEL_DURUM.md` herkese açık `docs/` kökünden proje köküne taşındı (önceden `/GUNCEL_DURUM.md` olarak yayındaydı).
- İlk yayın: Arthyra Studio ana sayfası, Güne Bir Söz TR/EN gizlilik politikaları, iletişim destek@arthyrastudio.info.

## 10 Kasım 2026

- Ana sayfaya Osmanlı Seferi tanıtımı eklendi ve proje bölümü iki ürünü kapsayacak şekilde güncellendi.
