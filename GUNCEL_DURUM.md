## Site iyileştirmeleri ve depo görünürlüğü — 22 Aralık 2026

- Kapsam CHANGELOG'da. Yerelde 768, 375 ve 1366 px'te gözle; menü, sürükleme ipucu ve 404 tarayıcıda denendi, konsol temiz.
- Depo geçmişi bilinen anahtar/parola kalıplarıyla tarandı, eşleşme yok. Depoyu private yapmadan önce başka yayın yolu kur: ücretsiz GitHub planında Pages yayını otomatik kalkar; Güne Bir Söz kataloğu ve Play gizlilik URL'leri bu siteye bağlı.

## 3D arayüz — 21 Aralık 2026 (yayında)

- Kapsam CHANGELOG'da, dosya haritası AGENTS.md'de. Onur onayıyla `e7e173b` main'e gönderildi; canlıda 7 sayfa ve 3D dosyaları HTTP 200, olmayan yol 404, tüm istekler yalnız arthyrastudio.info'ya, 3D sahne tarayıcıda açıldı. İlk açılış yavaş kaldığı için (17 sn) dosyalar paralel indirilecek şekilde `site.js` ayrıca güncellendi.
- Doğrulama (yerel, 127.0.0.1:8787): 8 HTML'de etiket dengesi, tek h1/main, benzersiz kimlik ve yerel bağlantılar betikle; masaüstü 1366 px'te ana sayfa, Kuruşhane ve gizlilik, 375 px'te ana sayfa ve Güne Bir Söz gözle, bu iki sayfada yatay taşma yok, konsol temiz. Headless Edge ile WebGL kapalı ve hareket azaltılmış durum ile 404.
- Sınır: gerçek telefonda performans ve dokunma, Safari/Firefox denenmedi.

## Güne Bir Söz birleşik kataloğu — 12 Aralık 2026 (siteye gönderildi)

- Kanonik `docs/gunebirsoz/sozler-v3.json`: 2.340 kayıt (1.340 korunmuş Vikisöz + 1.000 kaynaklı eser alıntısı), 73 eser. `sozler-v1.json` 1.340 eski kayıtla, `sozler-v2.json` 1.000 eser alıntısıyla önceki uygulama sürümleri için tutulur. Kalite incelemesinde çıkarılan 1.348 Vikisöz kimliği v1/v3'e alınmadı; 91 bekleyen aday da dışarıda.
- `python generate.py --publish` yerel kaynak/lisans sayfasını v3'ten üretti. Commit `dbe7909` main’e gönderildi. Canlı HTTPS: v3 2.340 kayıt (1.340 Vikisöz + 1.000 eser), v1 1.340 kayıt; kaynak sayfası HTTP 200. Play uygulaması v3'ü destekleyen güncel sürüm gerektiriyor; Play'e derleme/yükleme yapılmadı.

# Güncel durum

4 Kasım 2026 — Yayında. Public depo: https://github.com/onrart/arthyra-studio ; GitHub Pages main:/docs, özel alan adı `arthyrastudio.info` (`docs/CNAME`).

## Güne Bir Söz v2 kataloğu yayında — 12 Aralık 2026

- `docs/gunebirsoz/sozler-v2.json`: 1.000 alıntı, 73 eser. Kullanım incelemesi bekleyen 91 kayıt kataloğa eklenmedi. Kaynak/lisans sayfasında eser baskıları, kaynak ve kanıt bağlantıları ile kullanım dayanakları listelenir; Vikisöz v1 kataloğu ve atfı korunmuştur.
- Commit `a3e836b247a69836145061bcd7923978df6bc1c7` main'e gönderildi. HTTPS kontrolü: v2 JSON `200 application/json` ve 1.000 kayıt; kaynak sayfası 200 ve 73 eser atfı; Güne Bir Söz gizlilik sayfası 200.
- Sınır: Bu katalog web sitesinde yayımdadır. v2 desteği içeren uygulama sürümü Play'e gönderilmedi; eski sürümler v1'i kullanır. 1.000 kayıt için yapılan kaynak/çeviri/kullanım taraması hukuki görüş ya da tüm ülkelerde dağıtım garantisi değildir.

- Ana sayfa: https://arthyrastudio.info/
- Türkçe gizlilik: https://arthyrastudio.info/gunebirsoz/gizlilik/
- English privacy: https://arthyrastudio.info/gunebirsoz/privacy/
- Eski `https://onrart.github.io/arthyra-studio/...` adresleri GitHub tarafından yeni alan adına yönlendirilir (GitHub Pages davranışı; yönlendirme ayrıca test edilmedi).
- Kullanıcının onayladığı iletişim adresi: destek@arthyrastudio.info.

## Güne Bir Söz editoryal katalog hazırlığı — 11 Aralık 2026

- `docs/gunebirsoz/sozler-v2.json` içinde 1.000 editoryal alıntı ve 73 eser kaydı üretildi. `generate.py/editorial_sources` eserlerin baskı bilgilerini, kaynak ve kanıt bağlantılarını, lisans/kullanım dayanağını kaynaklar sayfasında gösteriyor. Yerel üretim ve statik kayıt kontrolleri geçti. Yayın commit/push ve canlı HTTPS doğrulaması aşağıdaki en güncel kayıtta izlenir. Uyumlu uygulama sürümü Play'e ayrıca gönderilmedi; eski uygulamalar v1 kataloğunu kullanmayı sürdürür.

## Alan adı bağlantısı (4 Kasım 2026)

- Squarespace DNS (kayıtlar Squarespace panelinde okunarak doğrulandı):
  - Squarespace varsayılan kayıt grubu (park sayfası A/CNAME/HTTPS) kullanıcı tarafından silindi.
  - Eklenenler: 4 A (`185.199.108-111.153`), 4 AAAA (`2606:50c0:8000-8003::153`), `www` CNAME `onrart.github.io`, `_github-pages-challenge-onrart` TXT, `_dmarc` TXT `v=DMARC1; p=none; rua=mailto:destek@arthyrastudio.info`.
  - Google Workspace MX/SPF/DKIM kayıtlarına dokunulmadı. Değişiklik öncesi kayıt dökümü oturum geçici klasöründe tutuldu, depoya alınmadı.
- GitHub hesap ayarlarında `arthyrastudio.info` "Verified" (Pages verified domain; alan adı ele geçirme koruması).
- Depo Settings → Pages: "DNS check successful", sertifika verildi, "Enforce HTTPS" açık (sayfa yenilenerek doğrulandı); GitHub "Your site is live at https://arthyrastudio.info/" gösteriyor.
- `https://onrart.github.io/arthyra-studio/gunebirsoz/gizlilik/` → `https://arthyrastudio.info/gunebirsoz/gizlilik/` yönlendirmesi tarayıcıda görüldü.
- Canlı doğrulama (curl, 4 Kasım 2026): `arthyrastudio.info` 185.199.x.153'e çözülüyor; `/`, `/gunebirsoz/gizlilik/`, `/gunebirsoz/privacy/` HTTPS 200 ve doğru başlıklar; gizlilik sayfasında `mailto:destek@arthyrastudio.info`; `http://` → 301; eski `/GUNCEL_DURUM.md` 404.
- Sınır: O anda `www.arthyrastudio.info` hâlâ önbellekteki Squarespace adresine (198.185.159.144) gidiyordu. Uygulama içi tarayıcı paneli de kendi önbelleğiyle park sayfasını ("Yakında") gösteriyordu. Eski kayıtların TTL'si 1–4 saat.
- Google Play Console → Uygulama içeriği → Gizlilik politikası URL'si `https://arthyrastudio.info/gunebirsoz/gizlilik/` olarak kaydedildi (önceki: github.io adresi). Kullanıcı onayıyla 4 Kasım 2026'da incelemeye gönderildi; yayın özetinde "İncelenmekte olan değişiklikler" altında, önce otomatik hızlı kontroller (≤14 dk). Yönetilen yayınlama kapalı, onaylanınca kendiliğinden yürürlüğe girer.

## Teknik SEO (4 Kasım 2026)

- Üretece canonical, TR/EN hreflang (x-default TR), Open Graph/Twitter kartı, 1200×630 `og-image.jpg`, `sitemap.xml`, robots Sitemap satırı ve markalı `404.html` (noindex) eklendi.
- Doğrulama: dört HTML'de etiket dengesi, tek h1, benzersiz kimlik ve baş etiketleri Python HTMLParser ile; sitemap XML ayrıştırıldı; yerel önizlemede 404 masaüstü/mobil (375 px, yatay taşma yok) ve ana sayfa görselleri/konsol hatasız. Canlı (curl, push sonrası): `/`, gizlilik, `sitemap.xml`, `robots.txt`, `og-image.jpg` 200 ve doğru içerik türü; ana sayfada canonical ve og:image mutlak adresle; olmayan yol 404 ve markalı başlık. Paylaşım önizlemesi bir sosyal uygulamada denenmedi.

## Söz kataloğu (4 Kasım 2026)

- `docs/gunebirsoz/sozler-v1.json` canlı: HTTP 200, `application/json`, gzip ~161 KB, CORS `*`, 1.910 kayıt (curl ile doğrulandı). Üretim ve yazar seçimi gunluk-alinti deposunda (`scripts/`).
- Gizlilik TR/EN güncellendi: 1.1.2 kataloğu bu siteden (GitHub Pages) indirir, 1.1.1 Vikisöz API'sine bağlanır; kuruluma özgü sıra bilgisi cihazdan çıkmaz.

- "Kaynaklar ve lisans" sayfası üretildi (141 satır; HTMLParser ile etiket dengesi, tek h1; yerel önizlemede 375 px'te taşma yok).

## Açık işler

- Play Console'da gizlilik URL incelemesinin onaylandığını kontrol et (Google: genelde 7 güne kadar).
- `www.arthyrastudio.info`'nun GitHub'a yönlendiğini önbellek dolunca doğrula.
- Mobil uygulamada politika bağlantısının Ayarlar'a eklenmesi; uygulamanın güncel durum dosyasında takip edilir.
- DMARC birkaç hafta rapor topladıktan sonra `p=quarantine` düşünülebilir.

Doğrulama (ilk yayın): Üç HTML sayfasında etiket dengesi, tek h1, benzersiz kimlikler, yerel bağlantı/varlıklar, doğru iletişim adresi ve script bulunmadığı doğrulandı; üç public HTTPS adresi github.io üzerinde HTTP200 döndü.

Politika dayanağı: Güne Bir Söz 1.1.1 uygulamasının storage, catalog, wikiquote, notifications, widget, story ve Android manifesti statik incelemesi. Yerel kayıt, doğrudan Vikisöz bağlantısında ağ metadatası, yerel bildirim, kullanıcı başlatmalı paylaşım ve allowBackup=true sistem yedeklemesi açıklanır. Google kabulü/hukuki uygunluk garantisi verilmez.

Yayın kapsamı bu site dosyaları ve kamuya açık logolardır. Mobil uygulamanın özel kaynakları ve imza dosyaları bu depoya dahil edilmedi. site.json ve generate.py, sonraki politika/iletişim güncellemeleri için tek kaynaktır; `python generate.py --publish` sonrası HTML değişiklikleri commit/push ile Pages'e gider. Sayfalar göreli bağlantı kullanır; `base_url` şu an üreteçte kullanılmıyor.

## 9 Kasım 2026 — katalog genişledi (Claude)

- `docs/gunebirsoz/sozler-v1.json` gunluk-alinti betiğiyle yeniden üretildi: 346 yazar, 2.688 söz (920 yeni, 142 çıkan). `generate.py --publish` ile `kaynaklar/index.html` güncellendi. `2a71295` ile push edildi; canlıda doğrulandı (curl): `sozler-v1.json` count 2.688, kaynaklar sayfası "2688 söz · 346 yazar".
- Haftalık otomatik yenileme gunluk-alinti deposundaki `.github/workflows/katalog.yml` ile yapılacak; bu depoya yazma yetkili deploy key gerekir (henüz eklenmedi).

## 10 Kasım 2026 — Ana sayfada Osmanlı Seferi

(Geçmiş kayıt; kart 10 Aralık 2026'da kaldırıldı.) Ana sayfa iki projeyi tanıtıyordu. generate.py ve docs/assets/site.css üzerinden Osmanlı Seferi kartı eklendi, oyun geliştirme aşamasında olarak gösteriliyor. Oyun özellikleri proje hafızası ve kaynak yapısı üzerinden kontrol edildi. Site üretimi ve ana sayfanın yerel bağlantı kontrolü geçti. GitHub Pages üzerinden b14730d ile yayımlandı. Canlı ana sayfa ve CSS HTTP 200 döndü; Osmanlı Seferi kartının HTML’de ve yeni stillerin CSS dosyasında olduğu doğrulandı.

## 17 Kasım 2026 — Search Console kontrolü

- Alan adı mülkünde tek gönderim var. `/sitemap.xml` için rapor 10 Kasım tarihli “Getirilemedi” ve 0 keşfedilen sayfa gösterdi. URL Denetimi canlı testinde tarama izni “Evet” ve sayfa getirme “Başarılı”. Canlı `sitemap.xml` dört HTTPS adresi içeriyor. Canlı `robots.txt` taramaya izin veriyor ve aynı haritayı gösteriyor. Site haritası raporunda başarılı işlenme henüz görülmedi.
- Dizin raporunda ana sayfa ve XML dizinde. Üç dışlama HTTP ve www ana sayfa varyantlarına ait “Yönlendirmeli sayfa” kayıtları. HTTPS www adresinin ana adrese yönlendiği tarayıcıda doğrulandı.
- Aynı gün kullanıcı isteğiyle mevcut alan adı mülkünde `https://arthyrastudio.info/sitemap.xml` bir kez yeniden gönderildi. Search Console kabulü doğrulandı ve gönderim tarihi 17 Kasım oldu. Gönderimden hemen sonraki raporda “Getirilemedi” ve 0 keşfedilen sayfa devam ediyordu. Son okuma tarihi ile keşfedilen sayfaları izle. İçerik sayfalarını ayrı URL Denetimi ile takip et.
- Genel kontrol: Yeniden açılan Search Console raporunda harita hâlâ “Getirilemedi”, dizin özeti 2 dizinde ve 3 yönlendirmeli URL gösterdi. Performans raporunun seçili üç aylık görünümünde 0 gösterim ve 0 tıklama vardı. Canlı tarayıcıda ana sayfa ve üç içerik URL’si açıldı, canonical adresleri kendi HTTPS adresleriyle eşleşti. Ana sayfada `WebSite` yapılandırılmış verisi yok ve projeler ayrı tanıtım sayfalarına bağlanmıyor. `generate.py` site haritasında tek politika tarihini tüm URL’lerin `lastmod` değeri olarak kullanıyor. Bunlar geliştirme bulguları, haritanın okunamama nedeni doğrulanmadı.

## 18 Kasım 2026 — Dizin takibi

- Search Console Site Haritaları: 17 Kasım gönderimi hâlâ “Getirilemedi”, 0 keşfedilen sayfa. Performans görünümü 0 gösterim ve tıklama. Dizin özeti 13 Kasım verisiyle 2 dizinde ve 3 yönlendirmeli URL.
- “Yönlendirmeli sayfa” doğrulamasında başarısız örnek `http://www.arthyrastudio.info/`. Tarayıcı aynı adresi beklenen `https://arthyrastudio.info/` adresine yönlendirdi. Doğrulama tekrarlanmadı.
- URL Denetimi `/gunebirsoz/gizlilik/`, `/gunebirsoz/privacy/` ve `/gunebirsoz/kaynaklar/` için ilk kontrolde “URL Google tarafından bilinmiyor” gösterdi. Üçü de canlı Google testinde “Sayfa dizine eklenebilir” sonucunu verdi ve üçü için “Dizine eklenmesi istendi” onayı alındı. Google dizin sonucu bekleniyor.
- `generate.py` ana sayfaya `WebSite` yapılandırılmış verisi ve üç içerik sayfasına doğrudan bağlantı ekliyor. `docs/sitemap.xml` dört canonical URL'yi artık ortak politika tarihi olmadan listeliyor. Yerel üretim sonrası XML ve HTML ayrıştırılarak dört URL, canonical bağlantıları, ana sayfadaki bağlantılar ve yapılandırılmış veri doğrulandı. Dosyalar GitHub Pages yayını bekliyor. Haritanın “Getirilemedi” durumunun nedeni doğrulanmadı.

## 5 Aralık 2026 — Alan adı ve web erişimi

- Genel DNS ve HTTPS istekleriyle doğrulandı: dört GitHub Pages A kaydı, www CNAME, Google MX/SPF/DKIM, DMARC p=none mevcut. Ana sayfa, Türkçe gizlilik, sitemap ve robots HTTP 200. HTTP/HTTPS ve www ana sayfa varyantları https://arthyrastudio.info/ adresine ulaşıyor. İlk yayındaki www önbellek sorunu bu kontrolde görülmedi.
- Canlı ana sayfada WebSite yapılandırılmış verisi bulunmuyor; 18 Kasım yerel SEO değişiklikleri yayın beklemeye devam ediyor. Commit/push yapılmadı. Aynı gün sonraki Search Console denetimi aşağıda.
- Alan adı hesap/fiyat ve yenileme denetimi özel ortak marka README dosyasında tutulur; fatura bilgilerini bu public depoya ekleme.
- Squarespace DNS tablosu aynı gün canlı arayüzde doğrulandı. Web Sitesi sekmesinin “Squarespace Varsayılanlar” ön ayarı önerisi GitHub Pages kullanımına uygulanmadı; resmi GitHub DNS değerleriyle eşleşme ve kök/www HTTPS HTTP 200 yeniden kontrol edildi. Workspace e-posta kurulum durumu MX, SPF ve DKIM için “Tamamlandı” gösterdi. Kurulum/DNS ayarı değişikliği gerekmedi.

## 5 Aralık 2026 — Search Console yeniden kontrolü

- Site Haritaları raporu yenilendi: 17 Kasım gönderimi “Getirilemedi”, 0 keşfedilen sayfa. Ayrıntı sayfasında son okuma 17.11.2026, “Site haritası okunamadı”. Canlı sitemap HTTP 200 / application/xml, XML ayrıştırması başarılı, dört beklenen HTTPS içerik adresi mevcut. Robots taramaya izin veriyor ve aynı haritaya bağlanıyor. Okunamama nedeni henüz kanıtlanmadı.
- 30 Kasım güncellemeli dizin raporu artık 4 dizinde, 4 dışarıda gösteriyor. Dizindeki adresler ana sayfa (21 Kasım taraması), kaynaklar ve İngilizce gizlilik (18 Kasım), sitemap.xml (10 Kasım). XML'in normal URL olarak dizinde görünmesi Site Haritaları raporunda başarıyla işlendiği anlamına gelmez.
- Türkçe gizlilik “Tarandı - şu anda dizine eklenmiş değil”, son tarama 18 Kasım. URL Denetimi tarama/getirme/dizin iznini başarılı gösteriyor, beyan edilen canonical kendisi. 5 Aralık 15:48 canlı Google testinde “URL, Google tarafından kullanılabilir / Sayfa dizine eklenebilir”. Diğer üç dışlama yönlendirmeli sayfa; raporda eski doğrulama başarısız. Bu kontrolde yeniden doğrulama veya dizine ekleme isteği gönderilmedi.
- Site adı kontrolü: canlı title “Arthyra Studio — Uygulamalar ve oyunlar”, og:site_name “Arthyra Studio”, canonical ana HTTPS adresi. WebSite JSON-LD hâlâ yerel değişiklikte, yayında bulunmuyor. Canlı sitemap tüm sayfalarda eski ortak lastmod=2026-11-04 taşıyor; bunun kaldırıldığı yerel dosya yayını bekliyor.
- Seçili üç aylık performans görünümü 3 Aralık'a kadar 0 gösterim / 0 tıklama. Bu ilk inceleme rapor ve canlı okuma kapsamındadır; sonraki yayın aşağıda.

## 5 Aralık 2026 — SEO yayını ve yeniden gönderim

- Kullanıcının yayın talebiyle `35e719b` main'e gönderildi. `generate.py --publish`, dört XML adresi ve canonical eşleşmesi, WebSite JSON-LD ayrıştırması ve diff kontrolü geçti. Ana sayfa ile sitemap HTTP 200; canlı ana sayfada Arthyra Studio WebSite verisi, canlı haritada dört URL ve eski ortak lastmod'un kaldırılması doğrulandı.
- Search Console “Site haritası başarıyla gönderildi” onayı verdi, gönderim tarihi 5 Aralık oldu. Hemen sonraki tabloda “Getirilemedi / Bilinmiyor / 0” devam ediyor; Google'ın haritayı başarılı işlediği henüz doğrulanmadı. Tekrarlı gönderim yerine sonraki okuma tarihi ve durum değişimi izlenmeli.
- Ana sayfa ve Türkçe gizlilik sayfası için ayrı ayrı “Dizine eklenmesi istendi” onayı alındı. Site adı seçimi, Türkçe sayfanın dizine alınması ve harita işlenme hatasının giderilmesi henüz Google sonucunda doğrulanmış değildir.

## 10 Aralık 2026 — Arama görünürlüğü kontrolü

- Chrome'da canlı ana sayfa, `robots.txt` ve `sitemap.xml` açıldı. Harita 5 HTTPS URL içeriyor. Yerel `docs/` ayrıştırmasında beş URL'nin canonical adresi, tek H1, taranabilirlik etiketleri, ana sayfadan bağlantıları ve CSS sürüm özeti doğrulandı. İki uygulama için ayrı tanıtım sayfası henüz yok.
- Search Console alan adı mülkü: 5 Aralık gönderimi hâlâ “Getirilemedi / Bilinmiyor”, son okuma alanı boş ve 0 keşfedilen sayfa. Haritanın URL Denetimi canlı testi başarılı. Robots raporunda kök HTTPS `robots.txt` “Getirildi”, tarama istatistiklerinde kök ve www için sorun gösterilmiyor. Harita raporundaki durumun nedeni doğrulanmadı.
- 7 Aralık veri tarihli dizin özeti 4 dahil, 4 hariç. Ana sayfa dizinde ve “Arthyra Studio” aramasında görüldü. Güne Bir Söz TR gizlilik “Tarandı - şu anda dizine eklenmiş değil”. Kuruşhane gizlilik URL'si dizinde bilinmiyor, canlı Google testi “Sayfa dizine eklenebilir”. Performans raporu 9 Kasım–8 Aralık'ta 0 gösterim ve 0 tıklama gösterdi. Bu kontrolde yeni harita veya dizin isteği gönderilmedi.
- Test sürümleri Play'de doğrulandı: Güne Bir Söz 1.1.5 (12), Kuruşhane 1.0.3 (8). Ürün sayfalarının yayını ve dizin istekleri aşağıda.

## 10 Aralık 2026 — Tanıtım sayfaları yayında

- `generate.py` içindeki `write_product`, `/gunebirsoz/` ve `/kurushane/` HTML'lerini üretir. Ana sayfadan iki bağlantı, dört WebP mağaza ekranı ve yedi canonical URL'lik `sitemap.xml` yayımlandı (`97ff5e6`, `main`). Yerelde HTML ve XML ayrıştırıldı; bağlantılar, canonical adresler, tek H1, görsel boyutları ve CSS sürümü doğrulandı. İki sayfa Chrome'da masaüstü ve 375 px'te incelendi. Canlıda iki ürün sayfası, ana sayfa bağlantıları ve yedi URL'lik XML açıldı.
- Search Console alan adı mülkü güncellenen `sitemap.xml` gönderimini kabul etti (gönderim 10 Aralık). Son kontrolde Site Haritaları raporu hâlâ “Getirilemedi” gösterdi. Her iki yeni ürün URL'si için ayrı “Dizine eklenmesi istendi” onayı alındı. Haritanın işlenmesi ve yeni sayfaların Google dizinine girmesi bekleniyor.

## 10 Aralık 2026 — Ana sayfada Kuruşhane (yayında)

- Osmanlı Seferi kartı yerine Kuruşhane kartı; ayrıntı CHANGELOG'da. Onur onayıyla `1015dde` main'e gönderildi; 12.42'de canlıda: ana sayfada `id="kurushane"` var, "Osmanlı" geçmiyor, iki Kuruşhane gizlilik bağlantısı, `/`, simge, CSS, `/kurushane/gizlilik/`, `/404.html` HTTP 200; canlı sayfa tarayıcıda görsel olarak kontrol edildi.

## 9 Aralık 2026 — Kuruşhane gizlilik politikası

- Onur onayıyla `8abac32` main'e gönderildi. `generate.py` yeni Türkçe politika ve sitemap satırını üretti. HTML canonical, tek başlık, yerel kaynak yolları ve destek adresi doğrulandı. [Canlı politika](https://arthyrastudio.info/kurushane/gizlilik/) HTTP 200 ve canlı sitemap URL eşleşmesi doğrulandı. Play Console URL alanı kaydedildi. Mobil paket ve Google incelemesi Kuruşhane'nin güncel durum dosyasında izlenir.
