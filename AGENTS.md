# Arthyra Studio — geliştirici ve gizlilik sitesi

GitHub Pages için buildless HTML/CSS/JS sitesi. Yayıncı Arthyra Studio; ana sayfa Güne Bir Söz ve Kuruşhane'yi tanıtır (Osmanlı Seferi kartı 10 Aralık 2026'da kaldırıldı). Kart içerikleri `generate.py` içinde; `docs/index.html`'i elle düzenleme. CSS bağlantısı `?v=` içerik özeti taşır (`CSS_VERSION`); `site.css`'i değiştirince `generate.py`'yi yeniden çalıştır, yoksa sayfalar eski özeti gösterir. Mobil uygulama kaynakları bu depoya kopyalanmaz.

- `site.json`: genel site adresi, kullanıcı tarafından seçilecek herkese açık destek e-postası, politika tarihi.
- `generate.py`: ana sayfa, uygulama tanıtımları, TR/EN gizlilik HTML'leri, `404.html`, `sitemap.xml` ve `robots.txt` üretir. Canonical, hreflang ve Open Graph adresleri `site.json` `base_url`'den gelir; sayfa içi bağlantılar göreli (404 hariç: her yolda sunulduğu için kökten mutlak).
- `docs/gunebirsoz/` ve `docs/kurushane/`: ana sayfadan bağlı tanıtım sayfaları. `write_product` içerik ve yerleşimi üretir, `docs/assets/product.css` yalnız bu sayfalarda kullanılır. WebP ekran görüntüleri uygulamaların Play mağaza görsellerinden alınır. Kuruşhane ekranlarında örnek veri kullanılır.
- **3D arayüz (21 Aralık 2026):** dış CDN yok; three.js ve Figtree fontu siteden sunulur (gizlilik metni izleme olmadığını söyler, dışarıya istek ekleme).
  - `docs/assets/3d/scene.js`: ana sayfadaki bakır logo (WebGL). Şekli `logo-path.js`'ten gelir; onu `tools/trace_logo.py` marka logosundan üretir. `three.*.min.js` three 0.180.0, değiştirilmeden kopyalandı.
  - `docs/assets/3d/logo-poster.webp`: WebGL kapalıyken, veri tasarrufunda ve yüklenirken görünen sabit görsel. Malzeme/ışık/`REST` açısı değişirse sahneyi `still: true` ile saydam 1000×1000 yeniden yakala.
  - `docs/assets/site.js`: sahneyi görselleri beklemeden, dosyaları paralel indirerek açar, telefonları kaydırma/fareyle döndürür. `prefers-reduced-motion` durumunda hareket yok.
  - Telefonlar CSS 3D: `generate.py` `device()`; öne çıkan ekran parçalarının piksel koordinatları `LIFTS` içinde. Ekran görüntüsü değişirse koordinatları da güncelle.
- `docs/assets/og-image.jpg`: 1200×630 paylaşım önizlemesi (3D logo + ad; `scene.js` `still: true` ile yakalandı). Sayfalarda küçük simge `arthyra-icon-128.png`; 512 px `arthyra-icon.png` eski bağlantılar için durur.
- Google Play'de herkese açık uygulamalar `generate.py` → `PLAY` sözlüğündedir (25 Aralık 2026). Uygulama eklenince durum yazısı ve "Google Play’den indir" düğmesi iki sayfada da değişir; listede olmayan "kapalı testte" görünür.
- `docs/`: GitHub Pages yayın kökü; CSS ve yerel marka görselleri burada.
- `docs/kurushane/gizlilik/`: Kuruşhane'nin Türkçe gizlilik politikası. `generate.py` üretir ve site haritasına ekler. Kuruşhane'nin Android otomatik yedeklemesi kapalıdır; bu sayfanın veri akışını Kuruşhane'nin güncel mobil kaynaklarıyla doğrula.
- `docs/gunebirsoz/sozler-v3.json`: güncel birleşik havuz (1.340 korunmuş Vikisöz kaydı + 1.000 eser alıntısı). Yeni uygulama sürümü bu dosyayı indirir; elle düzenleme. `../gunluk-alinti/scripts/build-editorial-catalog.mjs` ardından `build-current-pool.mjs` üretir.
- `docs/gunebirsoz/sozler-v1.json`: eski uygulama sürümleri için yalnız kalite süzgecinden kalan 1.340 Vikisöz kaydı (CC BY-SA 4.0). Çıkarılmış 1.348 kayıt burada yok. `sozler-v2.json` önceki eser-bağlantılı sürümler için 1.000 yeni eser alıntısını taşımaya devam eder.
- `docs/gunebirsoz/kaynaklar/`: "Kaynaklar ve lisans" sayfası. `generate.py`, birleşik v3 için Vikisöz sayfa sürümlerini, eser adlarını, tarihî baskıları, bağlantıları ve kullanım dayanaklarını listeler. Eski uygulamalar için v1 atfı sayfada korunur.
- Ana sayfa `WebSite` yapılandırılmış verisi ve Güne Bir Söz'ün iki gizlilik sayfasına ve kaynaklarına bağlantı içerir. Site haritası canonical URL'leri listeler. Politika tarihi diğer sayfalara uygulanmadığı için site haritasında `lastmod` kullanılmaz.
- `docs/CNAME`: özel alan adı `arthyrastudio.info`. Silme; üretici dokunmaz. DNS Squarespace'te (GitHub Pages A/AAAA, `www` CNAME, `_github-pages-challenge-onrart` doğrulama TXT); Google Workspace MX/SPF/DKIM/DMARC kayıtlarına dokunma.
- `GUNCEL_DURUM.md`: güncel durum ve sonraki adım. 22 Aralık 2026'dan beri yalnız yerelde (`.gitignore`); depo public olduğu için commit etme, `docs/` içine koyma. Git yedeği yoktur, silme.
- Bu depoda commit e-postası GitHub noreply adresidir (yerel `git config user.email`). Yeni klonda yeniden ayarla.

Komutlar: `python generate.py` yerel taslak üretir; `python generate.py --publish` iletişim e-postası eksikse durur. `python -m http.server 8787 --bind 127.0.0.1 --directory docs` yerel önizleme.

Gizlilik metni gerçek uygulama koduyla tutarlı tutulmalı. Yeni analitik/reklam, veri aktarımı, hesap veya hizmet eklenirse metni güncelle. Cihaz yedeklemesini yokmuş gibi anlatma: uygulamada Android allowBackup=true. İletişim adresini kullanıcı seçmeden yayınlama. GitHub Pages hedefi `onrart/arthyra-studio`, dal main, kaynak /docs. Diğer projelerin özel kaynakları ve imza dosyaları bu depoya dahil edilmez.
