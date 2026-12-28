from pathlib import Path
from html import escape
import argparse,json,re,hashlib
from datetime import date as Date
from urllib.parse import quote as urlquote

ROOT=Path(__file__).resolve().parent
# CSS adresi içerik özetini taşır: GitHub Pages 10 dk önbellekler, değişen stil eski sürümle görünmesin.
def version(name):
    return hashlib.sha256((ROOT/'docs/assets'/name).read_bytes()).hexdigest()[:10]
CSS_VERSION=version('site.css')
parser=argparse.ArgumentParser(description='Build Arthyra Studio static pages.')
parser.add_argument('--publish',action='store_true',help='Reject an unfinished contact address before publication.')
args=parser.parse_args()
config=json.loads((ROOT/'site.json').read_text(encoding='utf-8'))
updated=Date.fromisoformat(config['updated'])
months_tr=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık']
months_en=['January','February','March','April','May','June','July','August','September','October','November','December']
email=config.get('contact_email')
if email and not re.fullmatch(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',email):
    raise SystemExit('Invalid contact email')
if args.publish and not email:
    raise SystemExit('Publication stopped: a user-approved public contact email is required.')
draft='' if email else '<div class="draft" role="note">Yayın öncesi önizleme · İletişim adresi henüz belirlenmedi</div>'
contact=(f'<a href="mailto:{escape(email)}">{escape(email)}</a>' if email else '<span class="missing-contact">Destek e-postası yayın öncesinde eklenecek.</span>')
contact_en=(f'<a href="mailto:{escape(email)}">{escape(email)}</a>' if email else '<span class="missing-contact">A public support email will be added before publication.</span>')

base=config['base_url'].rstrip('/')
if not re.fullmatch(r'https://[a-z0-9.-]+(/[A-Za-z0-9._-]+)*',base):
    raise SystemExit('Invalid base_url')
KURUSHANE_POLICY='/kurushane/gizlilik/'
# Google Play'de herkese açık uygulamalar. Yeni uygulama yayımlanınca buraya ekle: durum yazısı ve indirme düğmesi değişir.
PLAY={'gunebirsoz':'https://play.google.com/store/apps/details?id=com.onrart.gunlukalinti',
      'kurushane':'https://play.google.com/store/apps/details?id=com.arthyrastudio.kurushane'}
PAGES=['/','/gunebirsoz/','/kurushane/','/gunebirsoz/gizlilik/','/gunebirsoz/privacy/','/gunebirsoz/kaynaklar/',KURUSHANE_POLICY]
POLICY_ALTERNATES=[('tr','/gunebirsoz/gizlilik/'),('en','/gunebirsoz/privacy/'),('x-default','/gunebirsoz/gizlilik/')]

def seo(title,description,lang,path,alternates=()):
    # Absolute URLs come from site.json base_url; page links stay relative so local preview works.
    url=base+path
    links=''.join(f'<link rel="alternate" hreflang="{code}" href="{base}{alt}">' for code,alt in alternates)
    return (f'<link rel="canonical" href="{url}">{links}<meta property="og:type" content="website"><meta property="og:site_name" content="Arthyra Studio">'
            f'<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{base}/assets/og-image.jpg?v={version("og-image.jpg")}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="Arthyra Studio"><meta property="og:locale" content="{"en_US" if lang=="en" else "tr_TR"}"><meta name="twitter:card" content="summary_large_image">')

def head(title,description,prefix='',lang='tr',extra='',theme='#f1f0ee'):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(description)}"><meta name="theme-color" content="{theme}"><link rel="icon" type="image/png" href="{prefix}assets/arthyra-icon-128.png"><link rel="preload" href="{prefix}assets/fonts/figtree-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{prefix}assets/site.css?v={CSS_VERSION}">{extra}</head><body>{draft}<a class="skip" href="#main">{'Skip to content' if lang=='en' else 'İçeriğe geç'}</a>"""

def brand(prefix=''):
    return f'<a class="brand" href="{prefix or "./"}" aria-label="Arthyra Studio"><img src="{prefix}assets/arthyra-icon-128.png" width="43" height="43" alt="">Arthyra <span>Studio</span></a>'

def privacy_menu(prefix=''):
    return (f'<details class="menu"><summary>Gizlilik</summary><div><a href="{prefix}gunebirsoz/gizlilik/">Güne Bir Söz</a>'
            f'<a href="{prefix}kurushane/gizlilik/">Kuruşhane</a></div></details>')

def footer(prefix='',lang='tr'):
    label='Privacy' if lang=='en' else 'Gizlilik'
    path='privacy' if lang=='en' else 'gizlilik'
    return f'<div class="dark"><footer class="wrap footer"><span>© 2026 Arthyra Studio</span><span class="footer-links"><a href="{prefix}gunebirsoz/{path}/">Güne Bir Söz · {label}</a><a href="{prefix}kurushane/gizlilik/">Kuruşhane · {label}</a></span></footer></div></body></html>'

def play_status(slug):
    return 'Ücretsiz · Android · '+('Google Play Türkiye’de yayında' if slug in PLAY else 'Google Play’de kapalı testte')

def play_actions(slug,href,label):
    # Yayındaki uygulamada ana düğme mağazaya gider, sayfa içi bağlantı ikinci sıraya iner.
    if slug not in PLAY:
        return f'<a class="button" href="{href}">{label}</a>'
    return f'<p class="actions"><a class="button" href="{escape(PLAY[slug])}">Google Play’den indir</a><a href="{href}">{label}</a></p>'

def script(prefix=''):
    return f'<script type="module" src="{prefix}assets/site.js?v={version("site.js")}"></script>'

# Ekran görüntülerinden öne çıkan parçalar: (sol, üst, sağ, alt, köşe yarıçapı, yükseklik); 576x1024 piksel üzerinde.
LIFTS={
    'gunebirsoz-gunun-sozu':[(20,240,557,823,22,.34)],
    'kurushane-genel-bakis':[(23,537,553,695,20,.34),(437,52,553,96,12,.1),(24,709,553,851,18,.2)],
}

def device(name,alt,prefix='',lifts=True):
    """CSS 3D telefon. Öne çıkan parçalar aynı ekran görüntüsünün kırpılmış arka planıdır."""
    slabs=''.join(f'<i class="slab" style="--i:{n}"></i>' for n in range(8,0,-1))
    image=f'{prefix}assets/{name}.webp'
    layers=''
    for x0,y0,x1,y1,radius,z in LIFTS.get(name,[]) if lifts else []:
        w,h=x1-x0,y1-y0
        # Ekran, 600x1048 gövdenin içinde 12 px çerçeveyle durur.
        box=f'left:{(x0+12)/6:.3f}%;top:{(y0+12)/10.48:.3f}%;width:{w/6:.3f}%;height:{h/10.48:.3f}%;--r:{radius/600:.4f}'
        layers+=(f'<i class="hole" style="{box}"></i><i class="lift" style="{box};--z:{z};background-image:url({image});'
                 f'background-size:{57600/w:.3f}% {102400/h:.3f}%;background-position:{100*x0/(576-w):.3f}% {100*y0/(1024-h):.3f}%"></i>')
    return f'<div class="device">{slabs}<div class="screen"><img src="{image}" width="576" height="1024" alt="{escape(alt)}"></div>{layers}</div>'

home_title,home_desc='Arthyra Studio — Uygulamalar ve oyunlar','Arthyra Studio’nun projeleri: günlük alıntı uygulaması Güne Bir Söz ve gelir gider takibi uygulaması Kuruşhane.'
site_name=json.dumps({'@context':'https://schema.org','@type':'WebSite','name':'Arthyra Studio','url':base+'/'})
home=head(home_title,home_desc,extra=seo(home_title,home_desc,'tr','/')+f'<script type="application/ld+json">{site_name}</script>{script()}')+f"""
<div class="over"><header class="wrap header">{brand()}<nav class="nav" aria-label="Ana menü"><a href="#uygulamalar">Projeler</a>{privacy_menu()}<a href="#iletisim">İletişim</a></nav></header></div>
<main id="main"><div class="opening"><section class="wrap hero"><div class="hero-copy"><h1>İyi fikirler, gündelik hayatın içinde.</h1><p class="intro">Ücretsiz uygulamalar ve oyunlar geliştiriyoruz. Sade, özenli ve kullanması keyifli deneyimler için.</p><a class="button" href="#uygulamalar">Projelerimizi keşfedin</a></div></section>
<div class="stage" id="sahne" data-scene="assets/3d/scene.js?v={version('3d/scene.js')}" aria-hidden="true"><img src="assets/3d/logo-poster.webp?v={version('3d/logo-poster.webp')}" width="1000" height="1000" alt=""><p class="hint">Çevirmek için sürükle</p></div></div>
<div id="uygulamalar">
<section class="app app--gunebirsoz" aria-labelledby="gunebirsoz-baslik"><div class="wrap"><div><div class="app-header"><img src="assets/gunebirsoz-icon.png" width="76" height="76" alt=""><h2 id="gunebirsoz-baslik">Güne Bir Söz</h2></div><p class="app-lead">Her gün yeni bir söz oku, sevdiklerini sakla ve hatırlatma saatini kendin seç. Türkçe veya İngilizce kullanabilirsin; sözler internetsiz de yanında.</p><ul class="features"><li>Türkçe ve İngilizce sözler</li><li>Favori koleksiyonu</li><li>Günlük hatırlatma</li><li>Ana ekran widget’ı</li></ul><p class="app-status">{play_status('gunebirsoz')}</p>{play_actions('gunebirsoz','gunebirsoz/','Uygulamayı incele')}<p class="app-links"><a href="gunebirsoz/gizlilik/">Gizlilik politikası</a><a href="gunebirsoz/privacy/" lang="en">Privacy policy</a><a href="gunebirsoz/kaynaklar/">Kaynaklar ve lisans</a></p></div>
<div class="scene3d" data-turn="-24"><div class="turn">{device('gunebirsoz-gunun-sozu','Güne Bir Söz uygulamasında Bugün ekranı ve günün alıntısı')}</div></div></div></section>
<section class="app app--kurushane" id="kurushane" aria-labelledby="kurushane-baslik"><div class="wrap"><div><div class="app-header"><img src="assets/kurushane-icon.png" width="76" height="76" alt=""><h2 id="kurushane-baslik">Kuruşhane</h2></div><p class="app-lead">Gelirini, harcamanı ve yaklaşan ödemelerini bir arada gör; ay sonuna ne kalacağını önceden bil. Hesap açman gerekmez, kayıtların telefonunda kalır. Her kuruş yerli yerinde.</p><ul class="features"><li>Gelir, gider ve bütçe</li><li>Ödeme hatırlatmaları</li><li>Ortak harcama paylaşımı</li><li>Ana ekran widget’ı</li></ul><p class="app-status">{play_status('kurushane')}. Ekrandaki veriler örnektir.</p>{play_actions('kurushane','kurushane/','Uygulamayı incele')}<p class="app-links"><a href="kurushane/gizlilik/">Gizlilik politikası</a></p></div>
<div class="scene3d" data-turn="24"><div class="turn">{device('kurushane-genel-bakis','Kuruşhane genel bakış ekranında örnek bakiye, aylık harcama ve ay sonuna kalan tutar')}</div></div></div></section>
</div>
<section class="wrap principles" id="yaklasim"><h2>Yaklaşımımız</h2><ul><li><h3>Herkes için ücretsiz</h3><p>Uygulamalarımızı ücretsiz sunuyoruz. İyi bir deneyime ulaşmak kolay olsun istiyoruz.</p></li><li><h3>İşe yarayan ayrıntılar</h3><p>Güne Bir Söz’de favorilerini saklayabilir, bildirim saatini seçebilir ve alıntıları paylaşabilirsin.</p></li><li><h3>Ne yaptığımız açık</h3><p>Her uygulamanın veri kullanımını kendi gizlilik sayfasında anlatıyoruz. Bilgiler doğrudan okunabilir, giriş gerekmez.</p></li></ul></section>
<div class="closing"><section class="wrap contact" id="iletisim"><div><h2>Bir fikrin veya sorun mu var?</h2><p>Uygulamalar ve gizlilik konuları için bize ulaşabilirsin.</p></div><div class="contact-address">{contact}</div></section></div></main>
"""+footer()
(ROOT/'docs/index.html').write_text(home,encoding='utf-8')

product_css_version = version('product.css')


def write_product(slug, name, category, description, features, screenshots, resource_links=()):
    title = f'{name} — {category} | Arthyra Studio'
    path = f'/{slug}/'
    stylesheet = f'<link rel="stylesheet" href="../assets/product.css?v={product_css_version}">'
    shots = ''.join(
        device(f'{slug}-{filename}', alt, '../', lifts=n == 0) for n, (filename, alt) in enumerate(screenshots)
    )
    feature_cards = '\n'.join(
        f'<li><h3>{escape(heading)}</h3><p>{escape(detail)}</p></li>' for heading, detail in features
    )
    links = ' '.join(
        f'<a href="{escape(url)}">{escape(label)}</a>'
        for url, label in (('gizlilik/', 'Gizlilik politikası'), *resource_links)
    )
    html = head(title, description, '../', extra=seo(title, description, 'tr', path) + stylesheet + script('../'),
                theme='#b5552e' if slug == 'gunebirsoz' else '#3a2210')
    html += f"""
<div class="over over--light"><header class="wrap header">{brand('../')}<nav class="nav" aria-label="Ana menü"><a href="../#uygulamalar">Uygulamalar</a><a href="#destek">Destek</a></nav></header></div>
<main id="main">
  <div class="product-top product-top--{slug}">
    <section class="wrap product-hero" aria-labelledby="urun-adi">
      <div>
        <img class="product-icon" src="../assets/{slug}-icon.png" width="76" height="76" alt="">
        <h1 id="urun-adi">{escape(name)}</h1>
        <p class="product-category">{escape(category)}</p>
        <p class="intro">{escape(description)}</p>
        <p class="product-status">{play_status(slug)}</p>
        {play_actions(slug, '#ozellikler', 'Özellikleri keşfet')}
      </div>
      <figure class="product-preview">
        <div class="scene3d" data-turn="-24"><div class="turn">{shots}</div></div>
        <figcaption>Uygulama ekranları{ ' · Örnek veriler' if slug == 'kurushane' else ''}</figcaption>
      </figure>
    </section>
  </div>
  <section class="wrap product-details" id="ozellikler" aria-labelledby="ozellik-baslik">
    <h2 id="ozellik-baslik">Uygulamada neler var?</h2>
    <ul class="product-features">{feature_cards}</ul>
  </section>
  <div class="closing"><section class="wrap contact product-help" id="destek" aria-labelledby="destek-baslik">
    <div><h2 id="destek-baslik">Destek ve gizlilik</h2><p>Soru ve geri bildirimler için {contact}</p></div>
    <nav aria-label="Uygulama kaynakları">{links}</nav>
  </section></div>
</main>
"""
    (ROOT / f'docs/{slug}/index.html').write_text(html + footer('../'), encoding='utf-8')


write_product(
    'gunebirsoz', 'Güne Bir Söz', 'Günlük alıntılar ve Android widget',
    'Her gün yeni bir söz oku, Türkçe veya İngilizce. Sevdiklerini sakla, yazarları keşfet ve hatırlatma saatini kendin seç.',
    [
        ('Günün sözü', 'Her gün değişen bir alıntıyla başla. Kaçırdığın sözler için son günlere dön.'),
        ('Türkçe ve İngilizce', 'Dilini ilk açılışta veya Ayarlar’dan seç. Her dilin sözleri ve favorileri ayrıdır; birçok sözün diğer dildeki metnini de kartta açabilirsin.'),
        ('Keşfet ve sakla', 'Yazar, söz veya eser adına göre ara. Sevdiklerini favorilerine ekle.'),
        ('Bildirim ve widget', 'Günün sözü seçtiğin saatte bildirimle gelsin ya da ana ekranında dursun.'),
        ('Çevrimdışı okuma', 'Sözler uygulamayla birlikte gelir, internetsiz de okunur. Türkçe koleksiyonu bağlandığında yenileyebilirsin.'),
        ('Metin ve hikâye paylaşımı', 'Alıntıyı metin olarak paylaş veya seçtiğin temayla bir hikâye görseli oluştur.'),
    ],
    [('gunun-sozu', 'Güne Bir Söz uygulamasında Bugün ekranı ve günün alıntısı'),
     ('ingilizce', 'Güne Bir Söz uygulamasının İngilizce ekranında Goethe’den bir söz')],
    [('kaynaklar/', 'Kaynaklar ve lisans'), ('privacy/', 'Privacy policy (English)')],
)

write_product(
    'kurushane', 'Kuruşhane', 'Gelir, gider ve bütçe takibi',
    'Gelirini, harcamanı ve yaklaşan ödemelerini bir arada gör; ay sonuna ne kalacağını önceden bil. Hesap açman gerekmez, kayıtların telefonunda kalır.',
    [
        ('Gelir ve gider', 'Gelirini, harcamalarını ve iadelerini kaydet. Planladığın ödemeler düşülünce ay sonuna ne kalacağını gör.'),
        ('Para ve borç', 'Elindeki parayı ve borcunu bir kez gir, güncel bakiyeni takip et. Kart ödemelerini borcundan düşebilirsin.'),
        ('Kategori bütçeleri', 'Market, ulaşım ve diğer kategorilere aylık sınır koy, yaklaştığında uyarı gör.'),
        ('Fatura ve abonelikler', 'Fatura, taksit ve aboneliklerini planla. Ödeme gününden önce hatırlatma al.'),
        ('Dövizli harcamalar', 'Dolar, euro, sterlin veya İsviçre frangı ile kaydet. Güncel kur kendiliğinden gelir, istersen elle yaz.'),
        ('Ortak harcamalar', 'Ailen veya ev arkadaşların için kişiler ekle, harcamayı bölüş. Kişiler yalnız senin telefonunda durur.'),
        ('Birikim takibi', 'Altın ve dövizini güncel fiyatla izle, maliyetiyle karşılaştır. Hisse ve fon fiyatlarını kendin girersin.'),
        ('Ana ekran widget’ı', 'Bu ayki harcamanı ve sıradaki ödemelerini uygulamayı açmadan ana ekranında gör.'),
        ('Yedek ve gizlilik', 'Uygulamayı kilitle, kayıtlarını parolalı dosyayla yedekle veya CSV olarak dışa aktar. Türkçe ve İngilizce kullanılır.'),
    ],
    [('genel-bakis', 'Kuruşhane genel bakış ekranında örnek bakiye, aylık harcama ve ay sonuna kalan tutar'),
     ('hareketler', 'Kuruşhane hareketler ekranında örnek gelir, dövizli abonelik ve ortak harcamalar')],
)

tr=[
('kapsam','1. Kapsam ve yayıncı', """<p>Bu politika, Arthyra Studio tarafından geliştirilen <strong>Güne Bir Söz</strong> Android uygulamasının veri kullanımını açıklar. Uygulama günlük alıntılar, favoriler, isteğe bağlı yerel bildirimler, ana ekran widget’ı ve paylaşım özellikleri sunar.</p><p>Uygulama içinde hesap oluşturulmaz; ad, telefon veya e-posta girilmesi istenmez. Uygulama reklam veya kullanıcı davranışını izleyen analitik araçları kullanmaz. Bu açıklama 1.1.1 ve 1.1.2 sürümlerinin özelliklerine göre hazırlanmıştır; sürümler arasındaki fark ilgili bölümde belirtilir.</p>"""),
('yerel','2. Cihazda saklanan bilgiler', """<p>Şu bilgiler uygulamanın cihazınızdaki depolama alanında tutulur:</p><ul><li>Favorilere eklediğiniz alıntıların kimlikleri.</li><li>Bildirimlerin açık/kapalı durumu ve seçtiğiniz saat.</li><li>Çevrimdışı okumak için alıntı koleksiyonu ve kaynak bilgileri.</li><li>Günün alıntısının tutarlı kalması için yapılan günlük seçimler.</li><li>1.1.2 ve sonrasında: günlük alıntıların size özgü bir sırayla gelmesi için cihazda rastgele üretilen bir sıra bilgisi. Bu bilgi cihazdan gönderilmez ve sizi tanımlamak için kullanılmaz.</li></ul><p>Bu kayıtları Arthyra Studio’ya ait bir kullanıcı sunucusuna yüklemiyoruz. Widget, gösterilecek alıntıları cihazdaki uygulamadan alır.</p>"""),
('internet','3. İnternet bağlantısı ve üçüncü taraflar', """<p>Uygulama açılışta, ön plana döndüğünde veya koleksiyonu elle yenilediğinizde alıntı koleksiyonunu indirir. Otomatik yenilemeler arasında en az 6 saat bulunur. <strong>1.1.2 ve sonrasında</strong> koleksiyon, Arthyra Studio’nun bu web sitesinden (<code>arthyrastudio.info</code>) tek bir dosya olarak indirilir. Vikisöz kataloğunu <a href="https://tr.wikiquote.org/">Türkçe Vikisöz</a> kayıtlarından hazırlıyoruz. Eser bağlantılarını destekleyen sürümlerde editoryal seçki hazır olduğunda uygulama onu yine bu siteden indirir. <strong>1.1.1 ve öncesinde</strong> uygulama alıntı sayfalarını doğrudan Türkçe Vikisöz API’sinden ister.</p><p>İsteklere yalnızca uygulamanın adını ve sürümünü içeren bir tarayıcı kimliği eklenir. Favorileriniz, bildirim ayarlarınız veya cihazınıza özgü bir kimlik gönderilmez. Her internet bağlantısında olduğu gibi, isteği karşılayan hizmet bağlantıyı sağlamak için IP adresinizi ve isteğe ilişkin teknik bilgileri görebilir. Bu, 1.1.2’de web sitemizi sunan GitHub’dır (bkz. bölüm 9), 1.1.1’de Wikimedia’dır (<a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy">Wikimedia gizlilik politikası</a>). Bir kaynak bağlantısını açtığınızda tarayıcınız bağlantının ait olduğu siteye bağlanır. O site bağlantı bilgilerini kendi gizlilik koşullarına göre işleyebilir.</p><p>Google Play’den indirme ve güncelleme gibi platform işlemleri Google’ın kendi koşullarına ve gizlilik politikasına tabidir.</p>"""),
('bildirim','4. Bildirimler ve izinler', """<p>Hatırlatmalar Android’in yerel bildirim sistemiyle cihazda planlanır. Uygulama uzaktan push bildirim hizmeti için kayıt oluşturmaz ve bildirim göndermek amacıyla bir push token talep etmez.</p><p>Bildirim gösterme izni ve desteklenen cihazlarda tam zamanlı alarm izni, seçtiğiniz saatte hatırlatma sunmak için kullanılır. Bildirimleri uygulama veya Android ayarlarından kapatabilirsiniz.</p>"""),
('paylasim','5. Paylaşım ve oluşturulan görseller', """<p>Paylaşımı siz başlattığınızda seçtiğiniz alıntı metni veya alıntıdan üretilen hikâye görseli Android’in paylaşım menüsüne aktarılır. Hangi uygulama veya alıcıyla paylaşılacağını siz seçersiniz; otomatik paylaşım yapılmaz.</p><p>Hikâye görseli cihazda üretilir ve uygulamanın geçici dosya alanında tutulabilir. Arthyra Studio’ya otomatik yüklenmez. Paylaşmayı seçtiğiniz uygulama veya hizmet, içeriği kendi gizlilik koşullarına göre işleyebilir.</p>"""),
('saklama','6. Saklama, silme ve cihaz yedekleri', """<p>Favori ve tercih kayıtları siz uygulama verilerini temizleyene veya uygulamayı kaldırana kadar cihazda kalabilir. Bir favoriyi uygulama içinden kaldırabilirsiniz. Tüm yerel kayıtları silmek için Android’de uygulamanın depolama/veri temizleme seçeneklerini kullanabilirsiniz. Bu işlem favorileri, tercihleri ve indirilen koleksiyonu sıfırlar.</p><p><strong>Cihaz yedekleri:</strong> Android sürümüne, cihazınıza ve yedekleme ayarlarınıza bağlı olarak uygulama verilerinizin bir kopyası sistem yedeklemesine dahil edilebilir ve yeniden kurulumda geri gelebilir. Arthyra Studio bu sistem yedeklerini işletmez. Yedekleri Android veya yedekleme sağlayıcınızın ayarlarından yönetebilirsiniz. <a href="https://support.google.com/android/answer/2819582?hl=tr">Android yedekleme bilgileri</a>.</p><p>Geçici paylaşım görselleri cihazın önbellek yönetimi veya uygulama verilerinin temizlenmesiyle kaldırılabilir. Uygulamada kapatılacak bir kullanıcı hesabı bulunmaz.</p>"""),
('guvenlik','7. Güvenlik ve kullanım sınırları', """<p>Çevrimiçi alıntı istekleri HTTPS üzerinden yapılır. Yerel kayıtlar cihazdaki uygulama depolama alanında saklanır. Cihazın kilidi, güncelliği, işletim sistemi izinleri ve seçtiğiniz yedekleme hizmeti bu kayıtların güvenliğini de etkiler.</p><p>Uygulama kişilerinize, mikrofonunuza, kameranıza veya hassas konumunuza dayalı bir özellik sunmaz. Verilerinizi reklam hedeflemesi için kullanmıyoruz veya satmıyoruz.</p>"""),
('cocuklar','8. Çocukların gizliliği', """<p>Uygulama kullanıcıdan yaş veya doğum tarihi istemez. Çocukların kişisel bilgilerini talep etmeyiz. Bir çocuğun bizimle iletişim sırasında kişisel bilgi paylaştığını düşünüyorsanız aşağıdaki iletişim adresinden ulaşabilirsiniz.</p>"""),
('site','9. Bu web sitesi ve değişiklikler', """<p>Bu sayfada reklam, ziyaretçi analitiği veya bizim eklediğimiz izleme çerezleri kullanılmaz. Sayfa GitHub Pages üzerinde sunulur; GitHub erişim isteklerine ilişkin teknik bilgileri kendi hizmet koşulları kapsamında işleyebilir. <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub gizlilik açıklaması</a>.</p><p>Uygulamanın özellikleri veya veri kullanımı değişirse bu politika da güncellenir. Güncel metin ve son güncelleme tarihi bu sayfada yayımlanır.</p>"""),
('iletisim','10. İletişim', f"""<p>Uygulama ve gizlilik sorularınız için yayıncı: <strong>Arthyra Studio</strong>.</p><p>{contact}</p><p>Bu adrese yazmayı seçerseniz e-posta adresinizi ve mesaj içeriğini talebinizi yanıtlamak için işleriz. Mesajlar talebin takibi ve gerekli kayıtların tutulması amacıyla, ihtiyaç duyulan süre boyunca saklanabilir; uygulamanın favori ve bildirim verileri mesajınıza otomatik eklenmez.</p>""")]

en=[
('scope','1. Scope and publisher', '<p>This policy explains data handling in <strong>Güne Bir Söz</strong>, the Android app published by <strong>Arthyra Studio</strong>. The app provides daily quotations, favorites, optional local reminders, a home screen widget and sharing.</p><p>The app does not require an account or ask you to enter a name, phone number or email address. It does not use advertisements or behavioral analytics tools. This description reflects versions 1.1.1 and 1.1.2; differences are noted where they apply.</p>'),
('local','2. Information stored on your device', '<p>The app stores favorite quotation identifiers, reminder preferences and time, downloaded quotations and source information, selected daily quotations and, from version 1.1.2, a randomly generated ordering value that gives you your own sequence of daily quotations, in its local app storage. The ordering value is not sent from the device and is not used to identify you. Daily selections keep the same quotation consistent across the app, reminders and widget.</p><p>These records are not uploaded to an Arthyra Studio user server. The widget receives the quotations it displays from the app on your device.</p>'),
('internet','3. Internet connections and third parties', '<p>At startup, on returning to the foreground, or when you manually refresh the collection, the app downloads the quotation collection; automatic refreshes are at least 6 hours apart. <strong>From version 1.1.2</strong> the collection is a single file downloaded from this Arthyra Studio website (<code>arthyrastudio.info</code>). We compile the Wikiquote catalog from <a href="https://tr.wikiquote.org/">Turkish Wikiquote</a>. Versions that support work links download the editorial collection from this site once it becomes available. <strong>Version 1.1.1 and earlier</strong> request author pages directly from the Turkish Wikiquote API.</p><p>Requests carry only a user agent with the app name and version. Your favorites, reminder preferences and any device-specific identifier are not included. As with any internet connection, the service answering the request can receive your IP address and technical request information: GitHub, which hosts this website (see section 9), for 1.1.2, and Wikimedia for 1.1.1 (<a href="https://foundation.wikimedia.org/wiki/Policy:Privacy_policy">Wikimedia Privacy Policy</a>). Opening a source link connects your browser to the site that hosts it. That site may handle connection information under its own privacy policy.</p><p>Downloading and updating the app through Google Play are platform activities governed by Google’s own terms and privacy policy.</p>'),
('notifications','4. Reminders and permissions', '<p>Reminders are scheduled on your device using Android’s local notification system. The app does not register you for a remote push notification service or request a push token to send these reminders.</p><p>The notification permission, and exact alarm permission where supported, are used to provide reminders at your chosen time. You can disable notifications in the app or Android settings.</p>'),
('sharing','5. Sharing and generated images', '<p>When you choose to share, the selected quotation text or an image generated from it is passed to the Android share sheet. You select the destination app or recipient. The app does not share automatically.</p><p>Story images are created on your device and may be kept in temporary app files. They are not automatically uploaded to Arthyra Studio. A destination app or service you select may process the shared content under its own privacy policy.</p>'),
('retention','6. Retention, deletion and device backups', '<p>Favorites and preferences may remain on your device until you clear app data or uninstall the app. You can remove an individual favorite within the app. Android’s app storage/data clearing options reset favorites, preferences and downloaded quotations.</p><p><strong>System backups:</strong> Depending on your Android version, device and backup settings, copies of app data may be included in system backups and restored after reinstallation. Arthyra Studio does not operate these backups. Manage them through Android or your backup provider’s settings. <a href="https://support.google.com/android/answer/2819582?hl=en">Android backup information</a>.</p><p>Temporary sharing images may be removed by cache management or clearing app data. There is no in-app user account to close.</p>'),
('security','7. Security and limits', '<p>Online quotation requests use HTTPS. Local records are stored in the app storage area on your device. Your device lock, software updates, operating system permissions and chosen backup service also affect their security.</p><p>The app does not offer features based on contacts, microphone, camera or precise location access. We do not use your data for ad targeting or sell it.</p>'),
('children','8. Children’s privacy', '<p>The app does not ask for your age or date of birth. We do not request children’s personal information. If you believe a child has shared personal information with us through a support message, please contact us below.</p>'),
('website','9. This website and policy updates', '<p>This website does not include advertisements, visitor analytics or tracking cookies added by us. It is hosted on GitHub Pages; GitHub may process technical request information under its own service terms. See the <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub General Privacy Statement</a>.</p><p>We update this policy when app features or data handling changes. The current policy and its last updated date are published on this page.</p>'),
('contact','10. Contact',f'<p>Publisher for app and privacy questions: <strong>Arthyra Studio</strong>.</p><p>{contact_en}</p><p>If you choose to email us, we process your email address and message to answer your request. Messages may be kept for as long as needed to handle the request and retain necessary records. Your app favorites and reminder data are not attached automatically.</p>')]

for lang,slug,sections in [('tr','gizlilik',tr),('en','privacy',en)]:
    title='Gizlilik Politikası' if lang=='tr' else 'Privacy Policy'
    intro=('Hangi bilginin cihazında kaldığını, internet bağlantısında neler olduğunu ve verilerini nasıl yönetebileceğini burada açıklıyoruz.' if lang=='tr' else 'How information stays on your device, what happens when the app connects to the internet, and how you can manage your records.')
    toc=''.join(f'<a href="#{anchor}">{escape(heading.split(". ",1)[1])}</a>' for anchor,heading,_ in sections)
    article=''.join(f'<section aria-labelledby="{anchor}"><h2 id="{anchor}">{escape(heading)}</h2>{body}</section>' for anchor,heading,body in sections)
    language=('<a href="../gizlilik/" aria-current="page" lang="tr">TR</a> / <a href="../privacy/" lang="en">EN</a>' if lang=='tr' else '<a href="../gizlilik/" lang="tr">TR</a> / <a href="../privacy/" aria-current="page" lang="en">EN</a>')
    summary=('<strong>Kısaca:</strong> Favoriler ve tercihler cihazında tutulur. Alıntı koleksiyonu internet üzerinden yenilenir. Bildirimler yereldir; paylaşımı sen başlatırsın.' if lang=='tr' else '<strong>At a glance:</strong> Favorites and preferences are stored on your device. Refreshing the quotation collection uses an internet connection. Reminders are local, and sharing is initiated by you.')
    date=(f'Son güncelleme: {updated.day} {months_tr[updated.month-1]} {updated.year}' if lang=='tr' else f'Last updated: {updated.day} {months_en[updated.month-1]} {updated.year}')
    page_title=f'Güne Bir Söz — {title} | Arthyra Studio'
    html=head(page_title,intro,'../../',lang,seo(page_title,intro,lang,f'/gunebirsoz/{slug}/',POLICY_ALTERNATES))+f"""<header class="wrap header">{brand('../../')}<nav class="language" aria-label="Language">{language}</nav></header><main class="wrap policy" id="main"><div class="policy-layout"><aside class="policy-index" aria-label="{'İçindekiler' if lang=='tr' else 'Contents'}"><strong>{'Bu sayfada' if lang=='tr' else 'On this page'}</strong>{toc}</aside><article><p class="eyebrow">Arthyra Studio / Güne Bir Söz</p><h1>{title}</h1><p class="lead">{intro}</p><div class="meta"><span>{date}</span><span>Android · com.onrart.gunlukalinti</span></div><div class="summary"><p>{summary}</p></div>{article}</article></div></main>"""+footer('../../',lang)
    (ROOT/f'docs/gunebirsoz/{slug}/index.html').write_text(html,encoding='utf-8')
kurushane_title='Kuruşhane — Gizlilik Politikası | Arthyra Studio'
kurushane_intro='Kuruşhane, harcama ve bütçe kayıtlarınızı cihazınızda tutar. Bu politika, cihazda tutulan kayıtları ve piyasa fiyatları için kurulan bağlantıları açıklar.'
kurushane_policy=head(kurushane_title,kurushane_intro,'../../','tr',seo(kurushane_title,kurushane_intro,'tr',KURUSHANE_POLICY))+f"""
<header class="wrap header">{brand('../../')}</header>
<main class="wrap policy" id="main"><article class="sources">
<p class="eyebrow">Arthyra Studio / Kuruşhane</p><h1>Gizlilik Politikası</h1>
<p class="lead">{kurushane_intro}</p>
<div class="meta"><span>Son güncelleme 21 Aralık 2026</span><span>Android · com.arthyrastudio.kurushane</span></div>
<section aria-labelledby="kayitlar"><h2 id="kayitlar">Cihazda tutulan kayıtlar</h2>
<p>Girdiğiniz kişi adları, hareketler, ödeme planları, kategori bütçeleri, varlık kayıtları ve uygulama tercihleri cihazınızdaki uygulama depolamasında saklanır. Uygulama hesabı, bulut eşitlemesi ve bu kayıtları alan bir Arthyra Studio sunucusu bulunmaz. Kuruşhane reklam veya uygulama içi analiz hizmeti kullanmaz.</p></section>
<section aria-labelledby="fiyatlar"><h2 id="fiyatlar">Piyasa verileri için internet bağlantısı</h2>
<p>Uygulama döviz ve değerli metal fiyatları için TCMB, Truncgil, Frankfurter ve gold-api hizmetlerine doğrudan bağlanır. Bu isteklerdeki döviz ve metal kodları sabittir. Kayıtlarınız, aramalarınız ve alış tarihleriniz fiyat isteklerine eklenmez. Hisse ve fon kodları ile elle girdiğiniz fiyatlar cihazda kalır.</p>
<p>İsteği karşılayan hizmet IP adresinizi, isteğin zamanını ve bağlantının diğer teknik bilgilerini görebilir ve bu bilgileri kendi koşulları uyarınca işleyebilir.</p></section>
<section aria-labelledby="cihaz"><h2 id="cihaz">Hatırlatmalar ve uygulama kilidi</h2>
<p>Ödeme hatırlatmaları Android tarafından cihazda zamanlanır ve gösterilir. İsteğe bağlı uygulama kilidinde kimliği Android doğrular. Kuruşhane yalnız doğrulamanın sonucunu alır. Parmak izi, yüz verisi veya cihaz şifresi uygulamaya aktarılmaz.</p></section>
<section aria-labelledby="yedek"><h2 id="yedek">Dışa aktarma ve kayıtları silme</h2>
<p>Android’in otomatik uygulama yedeklemesi kapalıdır. Kayıtlarınızı cihazda oluşturulan bir yedek dosyasına veya hareketleri bir CSV dosyasına aktarabilirsiniz. Parolalı yedek şifrelenir. Parolasız yedek ve CSV şifrelenmez; dosyaya erişen herkes içindeki kayıtları okuyabilir. Uygulama parolasız yedekten önce sizi uyarır. Paylaşımı siz başlatırsınız ve dosyanın gideceği yeri Android’in paylaşım menüsünden siz seçersiniz. Seçtiğiniz hizmet dosyayı kendi koşullarına göre işleyebilir.</p>
<p>Kayıtları uygulama içinden silebilirsiniz. Android ayarlarından uygulama verilerini temizlediğinizde veya uygulamayı kaldırdığınızda cihazdaki uygulama kayıtları silinir. Dışa aktardığınız dosyaları, sakladığınız konumlardan ayrıca silebilirsiniz.</p></section>
<section aria-labelledby="iletisim"><h2 id="iletisim">Yayıncı ve iletişim</h2>
<p>Yayıncı Arthyra Studio’dur. Gizlilik soruları için {contact} adresine yazabilirsiniz. Yazmayı seçerseniz e-posta adresiniz ve mesajınız talebinizi yanıtlamak için işlenir ve talebin takibi için gereken süre boyunca saklanabilir.</p>
<p>Bu politika GitHub Pages üzerinde barındırılır. GitHub, sayfayı ziyaret ettiğinizde oluşan bağlantı bilgilerini kendi gizlilik koşullarına göre işleyebilir. <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub gizlilik açıklaması</a>.</p></section>
</article></main>"""+footer('../../')
kurushane_path=ROOT/'docs/kurushane/gizlilik'
kurushane_path.mkdir(parents=True,exist_ok=True)
(kurushane_path/'index.html').write_text(kurushane_policy,encoding='utf-8')

# Attribution page for the quote catalog (CC BY-SA 4.0 §3(a)(2): a linked resource with the credits).
# The app links here from Ayarlar instead of showing the Vikisöz credit on every quote card.
catalog=json.loads((ROOT/'docs/gunebirsoz/sozler-v1.json').read_text(encoding='utf-8'))
if catalog.get('format')!=1 or catalog.get('license')!='CC BY-SA 4.0': raise SystemExit('Unexpected quote catalog format')
by_author={}
for q in catalog['quotes']:
    entry=by_author.setdefault(q['author'],{'count':0,'revision':q['revision']})
    entry['count']+=1; entry['revision']=max(entry['revision'],q['revision'])
generated=Date.fromisoformat(catalog['generated'])
rows=''.join(
    f'<tr><td>{escape(name)}</td><td>{e["count"]}</td><td><a href="https://tr.wikiquote.org/w/index.php?title={urlquote(name)}&amp;oldid={e["revision"]}">Sayfa</a> · '
    f'<a href="https://tr.wikiquote.org/w/index.php?title={urlquote(name)}&amp;action=history">Katkıda bulunanlar</a></td></tr>'
    for name,e in sorted(by_author.items(),key=lambda kv:kv[0].lower()))
src_title='Güne Bir Söz — Kaynaklar ve lisans | Arthyra Studio'
src_intro='Uygulamadaki alıntıların nereden geldiği, kimin emeği olduğu ve hangi lisansla kullanıldığı.'

def catalog_link(url, label):
    if (not isinstance(url, str) or re.search(r'[\s\\\x00-\x1f\x7f]', url)
            or not re.fullmatch(r'https://(?:[a-z0-9-]+\.)+[a-z0-9-]+(?::\d{1,5})?(?:[/?#].*)?', url, re.ASCII | re.IGNORECASE)):
        raise SystemExit('Unexpected work URL')
    return f'<a href="{escape(url)}">{escape(label)}</a>'

def editorial_sources():
    path=ROOT/'docs/gunebirsoz/sozler-v3.json'
    version=3
    if not path.is_file():
        path=ROOT/'docs/gunebirsoz/sozler-v2.json'
        version=2
        if not path.is_file(): return ''
    data=json.loads(path.read_text(encoding='utf-8'))
    items=data['quotes']
    works={work['id']: work for work in data['works']}
    work_items=[item for item in items if item.get('sourceType')=='work'] if version==3 else items
    wiki_items=[item for item in items if item.get('sourceType') is None] if version==3 else []
    expected_work_ids={item.get('workId') for item in work_items}
    if (data.get('format')!=version or data.get('count')!=len(items) or len(items)<1000
            or len({item['id'] for item in items})!=len(items)
            or len(works)!=len(data['works']) or set(works)!=expected_work_ids
            or (version==3 and (len(wiki_items)!=data.get('wikiquoteCount')
                                or len(work_items)!=data.get('workQuoteCount')
                                or any(not item.get('sourceUrl','').startswith('https://tr.wikiquote.org/') for item in wiki_items)))):
        raise SystemExit('Unexpected editorial quote catalog format')
    credits=[]
    for work in sorted(works.values(), key=lambda work: (work['author'].casefold(), work['title'].casefold())):
        title=catalog_link(work['url'], work['title'])
        evidence=catalog_link(work['evidenceUrl'], 'Baskı kaydı')
        credits.append(f'<li><strong>{escape(work["author"])}</strong> · {title}<br>'
                       f'{escape(work["edition"])} · {evidence}<br>'
                       f'{escape(work["license"])}. {escape(work["rightsBasis"])}</li>')
    count=f'{len(items):,}'.replace(',', '.')
    if version==3:
        detail=f'{data["wikiquoteCount"]:,}'.replace(',', '.')+' Vikisöz sözü · '+f'{data["workQuoteCount"]:,}'.replace(',', '.')+' eser alıntısı'
        catalog_name='sozler-v3.json'
    else:
        detail=f'{len(items):,}'.replace(',', '.')+' kaynaklı eser alıntısı'
        catalog_name='sozler-v2.json'
    return (f'<section aria-labelledby="eserler"><h2 id="eserler">Birleşik söz havuzu</h2>'
            f'<p><a href="../{catalog_name}">{count} söz</a> · {detail} · {len(works)} eser. '
            'Her sözün kaydı, metnin alındığı bölümü ve çeviri bilgisini gösterir.</p>'
            f'<ul>{"".join(credits)}</ul></section>')

editorial=editorial_sources()
legacy_heading='<section aria-labelledby="vikisoz"><h2 id="vikisoz">Vikisöz kataloğu</h2></section>' if editorial else ''
sources=head(src_title,src_intro,'../../','tr',seo(src_title,src_intro,'tr','/gunebirsoz/kaynaklar/'))+f"""<header class="wrap header">{brand('../../')}</header><main class="wrap policy" id="main"><article class="sources"><p class="eyebrow">Arthyra Studio / Güne Bir Söz</p><h1>Kaynaklar ve lisans</h1><p class="lead">{src_intro}</p>{editorial}{legacy_heading}<div class="meta"><span>Derleme: {generated.day} {months_tr[generated.month-1]} {generated.year}</span><span>{catalog['count']} söz · {len(by_author)} yazar</span></div>
<div class="summary"><p><strong>Kısaca:</strong> Birleşik havuzda kalite incelemesinden geçen Vikisöz kayıtları ve kaynak, çeviri, kullanım bilgisi bulunan eser alıntıları yer alır. Vikisöz katkılarının lisansı <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.tr">CC BY-SA 4.0</a>'tür; eser kayıtlarının dayanakları yukarıda listelenmiştir.</p></div>
<section aria-labelledby="nasil"><h2 id="nasil">Koleksiyon nasıl hazırlanır?</h2><p>Vikisöz bölümü, daha önce kalite incelemesinden geçirilip korunan sözlerden oluşur; seçki dışına çıkarılan kayıtlar bu havuza alınmaz. Kaynaklı eser alıntıları ayrı kaynak, çeviri ve kullanım incelemesinden geçer. Yaşayan kişilerin sözleri eklenmez.</p><p>Vikisöz katkılarının CC BY-SA 4.0 atfı <a href="../sozler-v1.json">sozler-v1.json</a> içinde; birleşik havuzun tamamı <a href="../sozler-v3.json">sozler-v3.json</a> adresindedir.</p></section>
<section aria-labelledby="yazarlar"><h2 id="yazarlar">Yazarlar ve Vikisöz sayfaları</h2><p>“Sayfa” bağlantısı sözlerin alındığı sürümü, “Katkıda bulunanlar” bağlantısı o sayfanın yazar geçmişini açar.</p><table><thead><tr><th scope="col">Yazar</th><th scope="col">Söz</th><th scope="col">Vikisöz</th></tr></thead><tbody>{rows}</tbody></table></section>
<section aria-labelledby="iletisim"><h2 id="iletisim">Düzeltme ve iletişim</h2><p>Bir sözün kaynağında veya atfında hata görürseniz bize yazın: {contact}</p></section></article></main>"""+footer('../../')
(ROOT/'docs/gunebirsoz/kaynaklar').mkdir(parents=True,exist_ok=True)
(ROOT/'docs/gunebirsoz/kaynaklar/index.html').write_text(sources,encoding='utf-8')

# GitHub Pages serves 404.html for any missing path, so links are root-absolute here.
notfound=head('Sayfa bulunamadı | Arthyra Studio','Aradığın sayfa bulunamadı.','/','tr','<meta name="robots" content="noindex">'+script('/'))+f"""
<div class="dark"><header class="wrap header">{brand('/')}<nav class="nav" aria-label="Ana menü"><a href="/#uygulamalar">Uygulamalar</a>{privacy_menu("/")}<a href="/#iletisim">İletişim</a></nav></header></div>
<main id="main" class="wrap notfound"><p class="eyebrow">404</p><h1>Bu sayfa bulunamadı.</h1><p class="lead">Aradığın adres taşınmış ya da hiç var olmamış olabilir.<br><span lang="en">This page could not be found.</span></p><div class="actions"><a class="button" href="/">Ana sayfaya dön</a><a href="/gunebirsoz/gizlilik/">Güne Bir Söz gizlilik politikası</a><a href="/kurushane/gizlilik/">Kuruşhane gizlilik politikası</a></div></main>
"""+footer('/')
(ROOT/'docs/404.html').write_text(notfound,encoding='utf-8')
urls='\n'.join(f'  <url><loc>{base}{path}</loc></url>' for path in PAGES)
(ROOT/'docs/sitemap.xml').write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',encoding='utf-8')
(ROOT/'docs/robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n',encoding='utf-8')
print('Generated home, product pages, privacy, sources, 404, sitemap and robots. Contact:', 'ready' if email else 'awaiting user address')
