# Arthyra Studio — geliştirici ve gizlilik sitesi

GitHub Pages için buildless HTML/CSS sitesi. Yayıncı Arthyra Studio; ana sayfa Güne Bir Söz ve Kuruşhane'yi tanıtır (Osmanlı Seferi kartı 10 Aralık 2026'da kaldırıldı). Kart içerikleri `generate.py` içinde; `docs/index.html`'i elle düzenleme. CSS bağlantısı `?v=` içerik özeti taşır (`CSS_VERSION`); `site.css`'i değiştirince `generate.py`'yi yeniden çalıştır, yoksa sayfalar eski özeti gösterir. Mobil uygulama kaynakları bu depoya kopyalanmaz.

- `site.json`: genel site adresi, kullanıcı tarafından seçilecek herkese açık destek e-postası, politika tarihi.
- `generate.py`: ana sayfa, uygulama tanıtımları, TR/EN gizlilik HTML'leri, `404.html`, `sitemap.xml` ve `robots.txt` üretir. Canonical, hreflang ve Open Graph adresleri `site.json` `base_url`'den gelir; sayfa içi bağlantılar göreli (404 hariç: her yolda sunulduğu için kökten mutlak).
- `docs/gunebirsoz/` ve `docs/kurushane/`: ana sayfadan bağlı tanıtım sayfaları. `write_product` içerik ve yerleşimi üretir, `docs/assets/product.css` yalnız bu sayfalarda kullanılır. WebP ekran görüntüleri uygulamaların Play mağaza görsellerinden alınır. Kuruşhane ekranlarında örnek veri kullanılır.
- `docs/assets/og-image.jpg`: 1200×630 paylaşım önizlemesi; `../marka/arthyra-studio/google-play-ust-bilgi-4096x2304.jpg`'den kırpıldı.
- `docs/`: GitHub Pages yayın kökü; CSS ve yerel marka görselleri burada.
- `docs/kurushane/gizlilik/`: Kuruşhane'nin Türkçe gizlilik politikası. `generate.py` üretir ve site haritasına ekler. Kuruşhane'nin Android otomatik yedeklemesi kapalıdır; bu sayfanın veri akışını Kuruşhane'nin güncel mobil kaynaklarıyla doğrula.
- `docs/gunebirsoz/sozler-v3.json`: güncel birleşik havuz (1.340 korunmuş Vikisöz kaydı + 1.000 eser alıntısı). Yeni uygulama sürümü bu dosyayı indirir; elle düzenleme. `../gunluk-alinti/scripts/build-editorial-catalog.mjs` ardından `build-current-pool.mjs` üretir.
- `docs/gunebirsoz/sozler-v1.json`: eski uygulama sürümleri için yalnız kalite süzgecinden kalan 1.340 Vikisöz kaydı (CC BY-SA 4.0). Çıkarılmış 1.348 kayıt burada yok. `sozler-v2.json` önceki eser-bağlantılı sürümler için 1.000 yeni eser alıntısını taşımaya devam eder.
- `docs/gunebirsoz/kaynaklar/`: "Kaynaklar ve lisans" sayfası. `generate.py`, birleşik v3 için Vikisöz sayfa sürümlerini, eser adlarını, tarihî baskıları, bağlantıları ve kullanım dayanaklarını listeler. Eski uygulamalar için v1 atfı sayfada korunur.
- Ana sayfa `WebSite` yapılandırılmış verisi ve Güne Bir Söz'ün iki gizlilik sayfasına ve kaynaklarına bağlantı içerir. Site haritası canonical URL'leri listeler. Politika tarihi diğer sayfalara uygulanmadığı için site haritasında `lastmod` kullanılmaz.
- `docs/CNAME`: özel alan adı `arthyrastudio.info`. Silme; üretici dokunmaz. DNS Squarespace'te (GitHub Pages A/AAAA, `www` CNAME, `_github-pages-challenge-onrart` doğrulama TXT); Google Workspace MX/SPF/DKIM/DMARC kayıtlarına dokunma.
- `GUNCEL_DURUM.md`: güncel durum ve sonraki adım. `docs/` içine koyma; orası herkese açık yayın köküdür.

Komutlar: `python generate.py` yerel taslak üretir; `python generate.py --publish` iletişim e-postası eksikse durur. `python -m http.server 8787 --bind 127.0.0.1 --directory docs` yerel önizleme.

Gizlilik metni gerçek uygulama koduyla tutarlı tutulmalı. Yeni analitik/reklam, veri aktarımı, hesap veya hizmet eklenirse metni güncelle. Cihaz yedeklemesini yokmuş gibi anlatma: uygulamada Android allowBackup=true. İletişim adresini kullanıcı seçmeden yayınlama. GitHub Pages hedefi `onrart/arthyra-studio`, dal main, kaynak /docs. Diğer projelerin özel kaynakları ve imza dosyaları bu depoya dahil edilmez.
