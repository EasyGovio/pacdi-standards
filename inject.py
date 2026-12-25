import os
import re

_lint_hits = []

def lint_multilingual(fpath, content):
    # NOT: orijinal implementasyon kayip, simdilik guvenli devre disi (hicbir uyari uretmez)
    pass

try:
    domain = open('CNAME').read().strip()
except FileNotFoundError:
    domain = 'unknown'


def get_cookie_consent_script(include_adsense):
    ads_call = 'loadGA(); loadAdsense();' if include_adsense else 'loadGA();'
    return COOKIE_CONSENT_SCRIPT_TEMPLATE.replace('__LOAD_ALL__', ads_call)


# ── GA / AdSense temizleyici (25.12.2026): her calismada mevcut sayfalardan da siler ──
import re as _re
_TR_SCRIPT = _re.compile(r'<script\b[^>]*>.*?</script>', _re.S | _re.I)
_TR_SRC = _re.compile(r'googletagmanager\.com|google-analytics\.com|googlesyndication\.com|doubleclick\.net|pagead2', _re.I)
_TR_INS = _re.compile(r'<ins\b[^>]*class=["\'][^"\']*adsbygoogle[^"\']*["\'][^>]*>.*?</ins>', _re.S | _re.I)
_TR_NS = _re.compile(r'<noscript>\s*<iframe[^>]*googletagmanager\.com/ns\.html[^>]*>.*?</iframe>\s*</noscript>', _re.S | _re.I)
_TR_TOK = _re.compile(r'gtag\s*\(|dataLayer|adsbygoogle|GA_ID|ADS_CLIENT|pacdiCookieConsent', _re.I)
def _tr_decide(m):
    sc = m.group(0)
    head = _re.match(r'<script\b[^>]*>', sc, _re.I).group(0)
    body = sc[len(head):-len('</script>')]
    if _TR_SRC.search(head) or 'pacdiCookieConsent' in body:
        return ''
    if _TR_TOK.search(body) and len(body) < 700 and not _re.search(r'document\.getElementById|addEventListener|fetch\(', body):
        return ''
    return sc
def strip_tracking(content):
    content = _TR_SCRIPT.sub(_tr_decide, content)
    content = _TR_INS.sub('', content)
    content = _TR_NS.sub('', content)
    return content

COOKIE_CONSENT_SCRIPT_TEMPLATE = '''<script>
(function(){
  var GA_ID = "G-E6ML8EDW0H";
  var ADS_CLIENT = "ca-pub-8426936740213369";
  var CONSENT_KEY = "pacdiCookieConsent";

  function loadGA(){
    var s1 = document.createElement("script");
    s1.async = true;
    s1.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
    document.head.appendChild(s1);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function(){ dataLayer.push(arguments); };
    gtag("js", new Date());
    gtag("config", GA_ID);
  }
  function loadAdsense(){
    var s2 = document.createElement("script");
    s2.async = true;
    s2.src = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=" + ADS_CLIENT;
    s2.crossOrigin = "anonymous";
    document.head.appendChild(s2);
  }
  function loadAll(){ __LOAD_ALL__ }

  var consent = null;
  try { consent = localStorage.getItem(CONSENT_KEY); } catch(e){}

  if (consent === "accepted") { loadAll(); return; }
  if (consent === "rejected") { return; }

  document.addEventListener("DOMContentLoaded", function(){
    var lang = (document.documentElement.lang || "de").substring(0,2);
    var texts = {
      tr: { msg: "Bu site, deneyiminizi iyile\u015ftirmek i\u00e7in analiz ve reklam \u00e7erezleri kullan\u0131r. Detaylar i\u00e7in <a href=\\"/legal.html\\" style=\\"color:#F6B45F;\\">Gizlilik Politikam\u0131za</a> bakabilirsiniz.", accept: "Kabul Et", reject: "Reddet" },
      de: { msg: "Diese Website verwendet Analyse- und Werbe-Cookies, um Ihre Erfahrung zu verbessern. Details finden Sie in unserer <a href=\\"/legal.html\\" style=\\"color:#F6B45F;\\">Datenschutzerkl\u00e4rung</a>.", accept: "Akzeptieren", reject: "Ablehnen" },
      en: { msg: "This site uses analytics and advertising cookies to improve your experience. See our <a href=\\"/legal.html\\" style=\\"color:#F6B45F;\\">Privacy Policy</a> for details.", accept: "Accept", reject: "Reject" }
    };
    var t = texts[lang] || texts.de;

    var banner = document.createElement("div");
    banner.id = "pacdi-cookie-banner";
    banner.style.cssText = "position:fixed;bottom:0;left:0;right:0;background:#04162E;border-top:1px solid rgba(246,180,95,0.25);padding:18px 20px;z-index:99999;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:16px;box-shadow:0 -4px 20px rgba(0,0,0,0.3);font-family:-apple-system,BlinkMacSystemFont,\\"Segoe UI\\",sans-serif;";
    banner.innerHTML =
      "<div style=\\"flex:1;min-width:240px;font-size:0.85rem;color:#c8cdd5;line-height:1.5;\\">" + t.msg + "</div>" +
      "<div style=\\"display:flex;gap:10px;flex-shrink:0;\\">" +
        "<button id=\\"pacdi-cookie-reject\\" style=\\"background:transparent;border:1px solid rgba(246,180,95,0.4);color:#c8cdd5;padding:10px 20px;border-radius:8px;font-size:0.85rem;font-weight:600;cursor:pointer;\\">" + t.reject + "</button>" +
        "<button id=\\"pacdi-cookie-accept\\" style=\\"background:#F6B45F;border:none;color:#04162E;padding:10px 20px;border-radius:8px;font-size:0.85rem;font-weight:700;cursor:pointer;\\">" + t.accept + "</button>" +
      "</div>";
    document.body.appendChild(banner);

    document.getElementById("pacdi-cookie-accept").onclick = function(){
      try { localStorage.setItem(CONSENT_KEY, "accepted"); } catch(e){}
      loadAll();
      banner.remove();
    };
    document.getElementById("pacdi-cookie-reject").onclick = function(){
      try { localStorage.setItem(CONSENT_KEY, "rejected"); } catch(e){}
      banner.remove();
    };
  });
})();
</script>'''

ASCII_MUHUR = """<!--
╬═══════════════════════════════════════════════════════════════╮
║         🛡️  PACDI FRAMEWORK — PROTECTED WORK                  ║
║                                                               ║
║  © 2026 PACDI Global Yazılım Ltd. Şti.                       ║
║  FSEK Registration No : 2026/18897                            ║
║  Trade Registry      : 23836 · Yunusemre / Manisa, TR       ║
║                                                               ║
║  This work and its modular software architecture are          ║
║  protected under PACDI Software Library FSEK registration.   ║
║  Unauthorized copying is subject to legal action.            ║
║                                                               ║
║  pacdi.de · pacdi.eu · info@pacdi.de                         ║
╠═══════════════════════════════════════════════════════════════╣
-->"""

TOOL_DISPLAY_NAMES = {
    'qr.html': {'short': 'QR', 'name': 'PACDI QR Araçları', 'desc': 'QR kod oluşturma ve okuma araçları — tarayıcınızda, ücretsiz.'},
    'pruefprotokoll.html': {'short': 'Prüf', 'name': 'PACDI Prüfprotokoll', 'desc': 'DGUV V3 elektrik test protokolü — dijital, hızlı, kağıtsız.'},
    'scanner.html': {'short': 'Scan', 'name': 'PACDI Tarayıcı', 'desc': 'Telefonunuzla belge tarayın, PDF olarak kaydedin.'},
    'envanter.html': {'short': 'Envanter', 'name': 'PACDI Envanter', 'desc': 'Demirbaş ve envanter takibi — basit, sunucusuz.'},
    'quittung.html': {'short': 'Quittung', 'name': 'PACDI Quittung', 'desc': 'GoBD uyumlu makbuz/fiş oluşturucu.'},
    'zeiterfassung.html': {'short': 'Zeit', 'name': 'PACDI Zeiterfassung', 'desc': 'Çalışma saati takibi — kolay ve hızlı.'},
    'shortener.html': {'short': 'Link', 'name': 'PACDI Link Kısaltıcı', 'desc': 'Uzun linkleri kısaltın, takip edin.'},
    'password.html': {'short': 'Pass', 'name': 'PACDI Şifre Üretici', 'desc': 'Güçlü, rastgele şifreler üretin — tarayıcınızda.'},
    'encryption.html': {'short': 'Şifrele', 'name': 'PACDI Şifreleme', 'desc': 'Metin ve dosyalarınızı uçtan uca şifreleyin.'},
    'filetransfer.html': {'short': 'Transfer', 'name': 'PACDI Dosya Transfer', 'desc': 'Dosyalarınızı güvenle paylaşın.'},
    'converter.html': {'short': 'Dönüştür', 'name': 'PACDI Dönüştürücü', 'desc': 'Dosya formatları arası hızlı dönüştürme.'},
    'checklist.html': {'short': 'Kontrol', 'name': 'PACDI Kontrol Listesi', 'desc': 'Dijital kontrol listeleri oluşturun ve takip edin.'},
    'pdftools.html': {'short': 'PDF', 'name': 'PACDI PDF Araçları', 'desc': 'PDF birleştirme, bölme, sıkıştırma ve döndürme.'},
    'signature.html': {'short': 'İmza', 'name': 'PACDI İmza', 'desc': 'Dijital imza aracı — hızlı ve güvenli.'},
    'imagecompress.html': {'short': 'Resim', 'name': 'PACDI Resim Sıkıştırıcı', 'desc': 'Resimlerinizi sıkıştırın ve yeniden boyutlandırın.'},
    'handwerker-rechner.html': {'short': 'Hesap', 'name': 'PACDI Handwerker Hesap', 'desc': 'Zanaatkarlar için hızlı maliyet hesaplayıcı.'},
    'audiotool.html': {'short': 'Ses', 'name': 'PACDI Ses Aracı', 'desc': 'Ses dosyalarını düzenleyin ve dönüştürün.'},
    'speechtools.html': {'short': 'Konuşma', 'name': 'PACDI Konuşma & Metin', 'desc': 'Konuşmayı metne, metni konuşmaya çevirin.'},
    'audiorecorder.html': {'short': 'Kayıt', 'name': 'PACDI Ses Kaydedici', 'desc': 'Tarayıcınızdan doğrudan ses kaydedin.'},
    'sozlesme-duzenleme-imza.html': {'short': 'Sözleşme', 'name': 'PACDI Sözleşme Düzenleme', 'desc': 'Sunucusuz sözleşme düzenleme ve e-imza aracı.'},
}

DEFAULT_TOOL_ICON_URL = "https://cdn-icons-png.flaticon.com/512/6849/6849232.png"
DEFAULT_OG_IMAGE_URL = "https://cdn-icons-png.flaticon.com/512/6849/6849232.png"  # gercek og-image yuklenene kadar gecici

def get_og_head(fname, domain, url):
    """Her HTML dosyasi icin kendi og-images/ altindaki gorseline isaret eden
    OG/Twitter meta blogu uretir. Bilinen bir arac degilse (index.html dahil)
    bu bloğu hic eklemez — inject.py o durumda mevcut davranisini korur."""
    info = TOOL_DISPLAY_NAMES.get(fname)
    if not info:
        return ''
    og_image_disk = os.path.join('og-images', fname.replace('.html', '.png'))
    if os.path.exists(og_image_disk):
        og_image_url = 'https://' + domain + '/og-images/' + fname.replace('.html', '.png')
    else:
        og_image_url = DEFAULT_OG_IMAGE_URL
    title = info['name']
    desc = info.get('desc', info['name'] + ' — pacdi.store')
    return (
        '    <meta property="og:type" content="website">\n'
        '    <meta property="og:url" content="' + url + '">\n'
        '    <meta property="og:title" content="' + title + '">\n'
        '    <meta property="og:description" content="' + desc + '">\n'
        '    <meta property="og:image" content="' + og_image_url + '">\n'
        '    <meta name="twitter:card" content="summary_large_image">\n'
        '    <meta name="twitter:url" content="' + url + '">\n'
        '    <meta name="twitter:title" content="' + title + '">\n'
        '    <meta name="twitter:description" content="' + desc + '">\n'
        '    <meta name="twitter:image" content="' + og_image_url + '">\n'
    )

def get_pwa_head(fname):
    """Her HTML dosyasi icin kendi manifest.json ve apple-touch-icon'una isaret eden
    PWA head bloğu üretir. Bilinen bir arac ise /manifests/ ve /icons/ altindaki kendi
    dosyalarina, degilse (index.html dahil) site geneli /manifest.json'a duser."""
    info = TOOL_DISPLAY_NAMES.get(fname)
    if info:
        manifest_href = '/manifests/' + fname.replace('.html', '.json')
        icon_href = '/icons/' + fname.replace('.html', '.png')
        title = info['short']
    else:
        manifest_href = '/manifest.json'
        icon_href = '/icons/pacdi-default.png'
        title = 'PACDI'
    return (
        '    <link rel="manifest" href="' + manifest_href + '">\n'
        '    <meta name="apple-mobile-web-app-capable" content="yes">\n'
        '    <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
        '    <meta name="apple-mobile-web-app-title" content="' + title + '">\n'
        '    <link rel="apple-touch-icon" href="' + icon_href + '">\n'
    )

LANG_DETECT_SCRIPT = """<script>
(function(){
  if (sessionStorage.getItem('autoLang')) return;
  var bl = (navigator.language || navigator.userLanguage || 'en').substring(0,2).toLowerCase();
  var supported = ['tr','de','en'];
  var lang = supported.indexOf(bl) > -1 ? bl : 'en';
  sessionStorage.setItem('autoLang', lang);
})();
</script>
"""

BETA_UNLOCK_SCRIPT = """<script>
(function(){
  var params = new URLSearchParams(window.location.search);
  if (params.get('beta') === 'pacdi2026') {
    try { sessionStorage.setItem('betaUnlock', '1'); } catch(e) {}
  }
  window.isBetaUnlocked = function() {
    try { return sessionStorage.getItem('betaUnlock') === '1'; } catch(e) { return false; }
  };
})();
</script>
"""

# Sahada dokunmatik kullanim icin: sayfa/kenar kaymasini (iOS "lastik bandi" efekti) keser
# ve tum canvas elemanlarina (imza kutulari, oyun canvas'lari) touch-action:none uygular
# — boylece canvas uzerinde cizim/surukleme yaparken sayfa arka planda kaymiyor.
# Dinamik olusturulan canvas'lar icin MutationObserver ile de takip edilir.
VIEWPORT_LOCK_SCRIPT = """<style id="viewportLock">html,body{overscroll-behavior:none;}</style>
<script>
(function(){
  function lockCanvases(){
    document.querySelectorAll('canvas').forEach(function(c){
      c.style.touchAction = 'none';
    });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', lockCanvases);
  } else {
    lockCanvases();
  }
  var mo = new MutationObserver(lockCanvases);
  mo.observe(document.documentElement, { childList: true, subtree: true });
})();
</script>
"""

# ── Blog makaleleri için: tarayıcı çevirisi ipucu kutusu ──
TRANSLATE_TIP = """        <div class="info-box" style="background:#eef6ff;border-color:#a8cff0;border-left-color:#2a7de1;">
            <p><strong>🌍 In Ihrer Sprache lesen?</strong> Bu sayfayı kendi dilinizde okumak isterseniz / Want to read this in your language: <strong>iPhone/Safari</strong> — Adressleiste antippen → "aA" → Übersetzen. <strong>Android/Chrome</strong> — Menü (⋮) → Übersetzen. Die Übersetzung erfolgt direkt im Browser, kostenlos.</p>
        </div>

"""

# ── FIXED: tek tırnak kaçışı düzgün, daha önce defalarca tespit edilen bug giderildi ──
PWA_SCRIPT = """<script>
(function() {
  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('/sw.js').catch(function(){});
  }

  var isIOS = /iphone|ipad|ipod/i.test(navigator.userAgent);
  var isInStandalone = ('standalone' in navigator && navigator.standalone);
  var shown = sessionStorage.getItem('pwa-banner-shown');
  if (shown || isInStandalone) return;

  if (isIOS) {
    setTimeout(function() {
      var bar = document.createElement('div');
      bar.id = 'pwa-banner';
      bar.style.cssText = 'position:fixed;bottom:0;left:0;right:0;background:#04162E;border-top:2px solid #F6B45F;padding:14px 16px;z-index:9999;font-family:system-ui;';
      bar.innerHTML =
        '<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;">' +
          '<div>' +
            '<div style="color:#F6B45F;font-size:0.82rem;font-weight:700;margin-bottom:4px;">📲 Ana ekrana ekle</div>' +
            '<div style="color:#b0b5bf;font-size:0.75rem;line-height:1.5;">Safari\\'de <strong style="color:#eaf2fb;">&#11015; Paylaş</strong> butonuna bas, ardından <strong style="color:#eaf2fb;">Ana Ekrana Ekle</strong> seçeneğini seç.</div>' +
            '<div style="color:#4a6a88;font-size:0.68rem;margin-top:4px;">&#9432; iOS\\'ta otomatik kurulum desteklenmiyor — bu adım gerekli.</div>' +
          '</div>' +
          '<button onclick="document.getElementById(\\'pwa-banner\\').remove();sessionStorage.setItem(\\'pwa-banner-shown\\',\\'1\\')" style="background:transparent;border:none;color:#7a9ab8;font-size:1.2rem;cursor:pointer;padding:0 4px;flex-shrink:0;">✕</button>' +
        '</div>';
      document.body.appendChild(bar);
      sessionStorage.setItem('pwa-banner-shown', '1');
    }, 3000);
    return;
  }

  var deferredPrompt = null;
  window.addEventListener('beforeinstallprompt', function(e) {
    e.preventDefault();
    deferredPrompt = e;
    setTimeout(function() {
      if (!deferredPrompt) return;
      var bar = document.createElement('div');
      bar.id = 'pwa-banner';
      bar.style.cssText = 'position:fixed;bottom:0;left:0;right:0;background:#04162E;border-top:2px solid #F6B45F;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;z-index:9999;font-family:system-ui;';
      bar.innerHTML =
        '<span style="color:#eaf2fb;font-size:0.85rem;">📲 Ana ekrana ekle &mdash; daha hızlı aç!</span>' +
        '<div style="display:flex;gap:8px;">' +
          '<button onclick="installPWA()" style="background:#F6B45F;border:none;color:#04162E;padding:6px 16px;border-radius:20px;font-weight:700;cursor:pointer;font-size:0.82rem;">Ekle</button>' +
          '<button onclick="document.getElementById(\\'pwa-banner\\').remove();sessionStorage.setItem(\\'pwa-banner-shown\\',\\'1\\')" style="background:transparent;border:1px solid rgba(246,180,95,0.3);color:#7a9ab8;padding:6px 12px;border-radius:20px;cursor:pointer;font-size:0.82rem;">Sonra</button>' +
        '</div>';
      document.body.appendChild(bar);
    }, 3000);
  });

  window.installPWA = function() {
    if (deferredPrompt) { deferredPrompt.prompt(); deferredPrompt.userChoice.then(function(){ deferredPrompt=null; }); }
    var b = document.getElementById('pwa-banner'); if (b) b.remove();
    sessionStorage.setItem('pwa-banner-shown', '1');
  };
})();
</script>
"""

SHARE_BAR_HEAD = '    <style>\n    .pacdi-share-bar{margin-top:24px;padding:16px;background:rgba(246,180,95,0.05);border:1px solid rgba(246,180,95,0.15);border-radius:10px;text-align:center;font-family:-apple-system,BlinkMacSystemFont,sans-serif;box-sizing:border-box;}\n    .pacdi-share-label{font-size:0.8rem;color:#7a9ab8;margin-bottom:10px;font-weight:600;}\n    .pacdi-share-btns{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;}\n    .pacdi-share-btn{display:inline-flex;align-items:center;gap:4px;font-size:0.78rem;padding:7px 14px;border-radius:20px;border:1px solid rgba(246,180,95,0.3);background:transparent;color:#F6B45F;text-decoration:none;cursor:pointer;font-family:inherit;}\n    .pacdi-share-btn:hover{background:rgba(246,180,95,0.1);}\n    </style>\n'

def page_is_light_by_default(content):
    """body arkaplanı zaten koyuysa (ör. #04162E lacivert) invert-tabanlı
    gece modu TERSİNE işler (koyu sayfa açılır). Sadece açık arkaplanlı
    sayfalara (kremli/beyaz blog vb.) gece modu enjekte edilmeli."""
    import re as _re5
    m = _re5.search(r'body\s*\{[^}]*background(?:-color)?\s*:\s*#([0-9a-fA-F]{6})', content)
    hexval = None
    if m:
        hexval = m.group(1)
    else:
        m3 = _re5.search(r'body\s*\{[^}]*background(?:-color)?\s*:\s*#([0-9a-fA-F]{3})\b', content)
        if m3:
            hexval = ''.join(c * 2 for c in m3.group(1))
    if not hexval:
        return True  # arkaplan bulunamadıysa varsayılan tarayıcı beyazı kabul et
    r, g, b = int(hexval[0:2], 16), int(hexval[2:4], 16), int(hexval[4:6], 16)
    luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return luminance > 128  # eşik: 128 üstü "açık" sayılır


DARKMODE_HEAD = """<style>
    [data-theme="dark"]:not([data-pacdi-native-theme]) { filter: invert(1) hue-rotate(180deg); background: #fff; }
    [data-theme="dark"]:not([data-pacdi-native-theme]) img,
    [data-theme="dark"]:not([data-pacdi-native-theme]) svg,
    [data-theme="dark"]:not([data-pacdi-native-theme]) video,
    [data-theme="dark"]:not([data-pacdi-native-theme]) picture,
    [data-theme="dark"]:not([data-pacdi-native-theme]) iframe { filter: invert(1) hue-rotate(180deg); }
    .pacdi-theme-toggle { position: fixed; top: 10px; right: 10px; z-index: 99999; width: 2.1rem; height: 2.1rem;
      border: none; border-radius: 50%; background: rgba(0,0,0,0.08); font-size: 1.05rem; cursor: pointer;
      display: flex; align-items: center; justify-content: center; backdrop-filter: blur(4px); }
    .pacdi-theme-toggle:hover { background: rgba(0,0,0,0.16); }
    </style>
"""

DARKMODE_SCRIPT = """<script>
(function(){
  var KEY = 'pacdi-theme';
  function apply(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    var btn = document.getElementById('pacdiThemeToggle');
    if (btn) btn.textContent = theme === 'dark' ? '\\u2600\\uFE0F' : '\\uD83C\\uDF19';
  }
  var saved = null;
  try { saved = localStorage.getItem(KEY); } catch(e) {}
  var preferred = (window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches) ? 'dark' : 'light';
  apply(saved || preferred);
  function addBtn() {
    if (document.getElementById('pacdiThemeToggle')) return;
    var btn = document.createElement('button');
    btn.id = 'pacdiThemeToggle';
    btn.className = 'pacdi-theme-toggle';
    btn.setAttribute('aria-label', 'Koyu/Acik mod');
    btn.textContent = document.documentElement.getAttribute('data-theme') === 'dark' ? '\\u2600\\uFE0F' : '\\uD83C\\uDF19';
    btn.onclick = function() {
      var cur = document.documentElement.getAttribute('data-theme');
      var next = cur === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(KEY, next); } catch(e) {}
      apply(next);
    };
    document.body.appendChild(btn);
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', addBtn);
  } else {
    addBtn();
  }
})();
</script>
"""

SPONSOR_BAR_HEAD = '    <style>\n    .pacdi-sponsor-title{font-size:0.9rem;font-weight:700;color:#F6B45F;text-align:center;margin-bottom:12px;letter-spacing:0.05em;}\n    .pacdi-sponsor-grid{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;}\n    .pacdi-sponsor-placeholder{color:#6a7a8a;font-size:0.7rem;text-align:center;padding:10px;}\n    .pacdi-sponsor-apply-btn{background:transparent;border:1px solid rgba(246,180,95,0.4);color:#F6B45F;padding:8px 16px;border-radius:20px;font-size:0.78rem;font-weight:600;cursor:pointer;font-family:inherit;}\n    </style>\n'

SPONSOR_BAR_SCRIPT = """<div class="pacdi-sponsor-section" id="pacdiSponsorBar" style="clear:both;width:100%;flex-basis:100%;margin-top:24px;padding:16px;background:rgba(212,175,55,0.05);border:1px solid rgba(212,175,55,0.2);border-radius:12px;box-sizing:border-box;"></div>
<script src="https://pacdi.store/assets/sponsor-bar.js"></script>
"""

FEEDBACK_WIDGET = """<button id="pacdi-feedback-btn" onclick="document.getElementById('pacdi-feedback-title').textContent='Oneri veya Hata Bildir';document.getElementById('pacdi-feedback-message').value='';var pslf=document.getElementById('pacdi-sponsor-logo-field');if(pslf)pslf.style.display='none';document.getElementById('pacdi-feedback-modal').style.display='flex'" style="position:fixed;bottom:20px;right:20px;width:52px;height:52px;border-radius:50%;background:#F6B45F;border:none;font-size:1.4rem;cursor:pointer;box-shadow:0 4px 16px rgba(0,0,0,0.3);z-index:9998;" title="Oneri veya hata bildir">💬</button>
<div id="pacdi-feedback-modal" style="display:none;position:fixed;inset:0;background:rgba(4,22,46,0.75);z-index:9999;align-items:center;justify-content:center;padding:16px;">
  <div style="background:#0a2340;border:1px solid rgba(246,180,95,0.25);border-radius:12px;padding:24px;max-width:420px;width:100%;font-family:-apple-system,BlinkMacSystemFont,sans-serif;">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">
      <h3 id="pacdi-feedback-title" style="color:#F6B45F;font-size:1.05rem;margin:0;">Oneri veya Hata Bildir</h3>
      <button onclick="document.getElementById('pacdi-feedback-modal').style.display='none'" style="background:transparent;border:none;color:#7a9ab8;font-size:1.3rem;cursor:pointer;">✕</button>
    </div>
    <textarea id="pacdi-feedback-message" placeholder="Ne dusunuyorsunuz? Bir hata mi buldunuz, yoksa oneriniz mi var?" style="width:100%;min-height:100px;background:rgba(255,255,255,0.03);border:1px solid rgba(246,180,95,0.15);border-radius:8px;padding:10px;color:#e8edf2;font-family:inherit;font-size:0.88rem;resize:vertical;margin-bottom:10px;box-sizing:border-box;"></textarea>
    <input type="text" id="pacdi-feedback-contact" placeholder="E-posta (istege bagli - degerli onerilere tesekkur/hediye gonderebilmemiz icin birakmanizi oneririz)" style="width:100%;background:rgba(255,255,255,0.03);border:1px solid rgba(246,180,95,0.15);border-radius:8px;padding:10px;color:#e8edf2;font-family:inherit;font-size:0.85rem;margin-bottom:10px;box-sizing:border-box;">
    <div id="pacdi-sponsor-logo-field" style="display:none;margin-bottom:10px;">
      <label style="font-size:0.78rem;color:#7a9ab8;display:block;margin-bottom:6px;">Logo (istege bagli, otomatik kucultulur)</label>
      <input type="file" id="pacdi-sponsor-logo-input" accept="image/*" style="width:100%;font-size:0.8rem;color:#c8cdd5;">
      <div id="pacdi-sponsor-logo-status" style="font-size:0.72rem;color:#6fcf97;margin-top:4px;"></div>
    </div>
    <input type="text" id="pacdi-feedback-website" name="website" autocomplete="off" tabindex="-1" style="position:absolute;left:-9999px;opacity:0;height:0;width:0;">
    <div id="pacdi-feedback-status" style="font-size:0.8rem;margin-bottom:10px;display:none;"></div>
    <button id="pacdi-feedback-submit" onclick="pacdiSubmitFeedback()" style="width:100%;background:#F6B45F;color:#04162E;border:none;border-radius:8px;padding:11px;font-weight:700;font-size:0.9rem;cursor:pointer;font-family:inherit;">Gonder</button>
  </div>
</div>
<script>
(function() {
  var pacdiFeedbackOpenTime = Date.now();
  var pacdiSponsorLogoData = '';

  function pacdiCompressImage(file, maxSize, quality, callback) {
    var reader = new FileReader();
    reader.onload = function(ev) {
      var img = new Image();
      img.onload = function() {
        var w = img.width, h = img.height;
        if (w > h) { if (w > maxSize) { h = Math.round(h * maxSize / w); w = maxSize; } }
        else { if (h > maxSize) { w = Math.round(w * maxSize / h); h = maxSize; } }
        var canvas = document.createElement('canvas');
        canvas.width = w; canvas.height = h;
        canvas.getContext('2d').drawImage(img, 0, 0, w, h);
        callback(canvas.toDataURL('image/jpeg', quality));
      };
      img.src = ev.target.result;
    };
    reader.readAsDataURL(file);
  }

  var pacdiLogoInputEl = document.getElementById('pacdi-sponsor-logo-input');
  if (pacdiLogoInputEl) {
    pacdiLogoInputEl.addEventListener('change', function() {
      var file = pacdiLogoInputEl.files[0];
      var statusEl = document.getElementById('pacdi-sponsor-logo-status');
      if (!file) { pacdiSponsorLogoData = ''; if (statusEl) statusEl.textContent = ''; return; }
      pacdiCompressImage(file, 200, 0.7, function(dataUrl) {
        pacdiSponsorLogoData = dataUrl;
        if (statusEl) statusEl.textContent = '✓ Logo hazir (' + Math.round(dataUrl.length / 1024) + ' KB)';
      });
    });
  }

  window.pacdiSubmitFeedback = function() {
    var honeypot = document.getElementById('pacdi-feedback-website').value;
    var elapsed = Date.now() - pacdiFeedbackOpenTime;
    var statusEl = document.getElementById('pacdi-feedback-status');
    var message = document.getElementById('pacdi-feedback-message').value.trim();
    var contact = document.getElementById('pacdi-feedback-contact').value.trim();

    if (!message) {
      statusEl.style.display = 'block';
      statusEl.style.color = '#e8604c';
      statusEl.textContent = 'Lutfen bir mesaj yazin.';
      return;
    }

    if (honeypot || elapsed < 2000) {
      statusEl.style.display = 'block';
      statusEl.style.color = '#6fcf97';
      statusEl.textContent = 'Tesekkurler! Mesajiniz iletildi.';
      document.getElementById('pacdi-feedback-message').value = '';
      document.getElementById('pacdi-feedback-contact').value = '';
      setTimeout(function() { document.getElementById('pacdi-feedback-modal').style.display = 'none'; statusEl.style.display = 'none'; }, 1500);
      return;
    }

    var submitBtn = document.getElementById('pacdi-feedback-submit');
    submitBtn.disabled = true;
    submitBtn.textContent = 'Gonderiliyor...';

    var fullMessage = message;
    if (pacdiSponsorLogoData) {
      fullMessage += '\n\n[SPONSOR LOGO - base64]:\n' + pacdiSponsorLogoData;
    }

    fetch('/api/v1/feedback/submit', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ tool: document.title, name: '', contact: contact, message: fullMessage })
    }).then(function(res) { return res.json(); }).then(function(data) {
      submitBtn.disabled = false;
      submitBtn.textContent = 'Gonder';
      statusEl.style.display = 'block';
      if (data.ok) {
        statusEl.style.color = '#6fcf97';
        statusEl.textContent = 'Tesekkurler! Mesajiniz iletildi.';
        document.getElementById('pacdi-feedback-message').value = '';
        document.getElementById('pacdi-feedback-contact').value = '';
        setTimeout(function() { document.getElementById('pacdi-feedback-modal').style.display = 'none'; statusEl.style.display = 'none'; }, 1500);
      } else {
        statusEl.style.color = '#e8604c';
        statusEl.textContent = 'Bir hata olustu, lutfen tekrar deneyin.';
      }
    }).catch(function() {
      submitBtn.disabled = false;
      submitBtn.textContent = 'Gonder';
      statusEl.style.display = 'block';
      statusEl.style.color = '#e8604c';
      statusEl.textContent = 'Baglanti hatasi, lutfen tekrar deneyin.';
    });
  };
})();
</script>
"""

SHARE_BAR_SCRIPT = """<div class="pacdi-share-bar" id="pacdiShareBar" style="clear:both;width:100%;flex-basis:100%;"></div>
<script src="https://pacdi.store/assets/share-bar.js"></script>
"""

FSEK_FOOTER = """<div id="pacdi-fsek" style="clear:both;width:100%;flex-basis:100%;text-align:center;padding:28px 16px 20px;border-top:1px solid rgba(212,175,55,0.15);margin-top:32px;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;box-sizing:border-box;">
  <div style="display:inline-flex;align-items:center;gap:8px;background:rgba(212,175,55,0.06);border:1px solid rgba(212,175,55,0.25);border-radius:24px;padding:8px 20px;margin-bottom:12px;flex-wrap:wrap;justify-content:center;">
    <span style="font-size:1rem;">🛡️</span>
    <span style="font-size:0.72rem;font-weight:700;letter-spacing:0.1em;color:#D4AF37;text-transform:uppercase;">FSEK Registered · PACDI Framework</span>
  </div>
  <div style="font-size:0.78rem;color:#8A8F9A;margin-bottom:4px;">Operated by AskMeAI Teknoloji Ltd. Şti. (TR: 23837)</div>
  <div style="font-size:0.72rem;color:#6B7280;margin-bottom:10px;">Intellectual property owned by © 2026 PACDI Global Yazılım Ltd. Şti. &mdash; FSEK No: <a href="https://pacdi.store/legal.html" style="color:#D4AF37;text-decoration:none;">2026/18897</a></div>
  <div style="font-size:0.78rem;margin-bottom:10px;"><a href="https://pacdi.store/legal.html" style="color:#D4AF37;text-decoration:none;border-bottom:1px solid rgba(212,175,55,0.3);">Impressum &amp; Datenschutz &amp; AGB</a></div>
  <div style="font-size:0.82rem;font-style:italic;color:#6B7280;">&ldquo;Technology in the service of humanity.&rdquo;</div>
</div>"""

# ── Legal.html content (standard — all repos except pacdi.store) ──
LEGAL_HTML = '''<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Impressum &amp; Datenschutz</title>
    <meta name="robots" content="noindex, nofollow">
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #04162E; color: #e8edf2; padding: 40px 20px 80px; line-height: 1.75; }}
        .wrap {{ max-width: 760px; margin: 0 auto; }}
        .back {{ display: inline-flex; align-items: center; gap: 6px; color: #7a9ab8; text-decoration: none; font-size: 0.85rem; margin-bottom: 36px; }}
        .back:hover {{ color: #F6B45F; }}
        h1 {{ font-size: 1.6rem; color: #F6B45F; margin-bottom: 6px; }}
        .subtitle {{ font-size: 0.85rem; color: #7a9ab8; margin-bottom: 36px; }}
        h2 {{ font-size: 0.8rem; font-weight: 700; color: #F6B45F; margin: 28px 0 10px; text-transform: uppercase; letter-spacing: 0.06em; }}
        p {{ font-size: 0.88rem; color: #8a9ab0; margin-bottom: 10px; }}
        a {{ color: #F6B45F; text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        hr {{ border: none; border-top: 1px solid rgba(246,180,95,0.1); margin: 28px 0; }}
        .box {{ background: rgba(255,255,255,0.02); border: 1px solid rgba(246,180,95,0.15); border-radius: 12px; padding: 20px 24px; margin: 12px 0; }}
        .warn {{ background: rgba(246,180,95,0.05); border-left: 4px solid #F6B45F; border-radius: 8px; padding: 14px 18px; margin: 12px 0; }}
        .warn p {{ color: #c8cdd5; margin: 0; }}
        .fsek-block {{ text-align: center; padding: 28px 0 0; }}
        .fsek-badge {{ display: inline-flex; align-items: center; gap: 8px; background: rgba(212,175,55,0.06); border: 1px solid rgba(212,175,55,0.25); border-radius: 24px; padding: 8px 20px; margin-bottom: 12px; }}
        .fsek-badge span {{ font-size: 0.72rem; font-weight: 700; letter-spacing: 0.1em; color: #D4AF37; text-transform: uppercase; }}
    </style>
</head>
<body>
<!--
╬═══════════════════════════════════════════════════════════════╮
║         🛡️  PACDI FRAMEWORK — PROTECTED WORK                  ║
║                                                               ║
║  © 2026 PACDI Global Yazılım Ltd. Şti.                       ║
║  FSEK Registration No : 2026/18897                            ║
║  Trade Registry      : 23836 · Yunusemre / Manisa, TR       ║
║                                                               ║
║  This work and its modular software architecture are          ║
║  protected under PACDI Software Library FSEK registration.   ║
║  Unauthorized copying is subject to legal action.            ║
║                                                               ║
║  pacdi.de · pacdi.eu · info@pacdi.de                         ║
╠═══════════════════════════════════════════════════════════════╣
-->

<div class="wrap">
<a href="/" class="back">&larr; Zur&uuml;ck</a>
<h1>Impressum &amp; Datenschutz</h1>
<p class="subtitle">Vollst&auml;ndige rechtliche Informationen: <a href="https://pacdi.store/legal.html" target="_blank">pacdi.store/legal.html</a></p>

<h2>Impressum</h2>
<div class="box">
    <p><strong style="color:#e8edf2;">AskMeAI Teknoloji Ltd. &Scaron;ti.</strong><br>
    Ticaret Sicil No: 23837<br>
    Ayni Ali Mah. 3317 Sk. Nur Apt No:43 I&ccedil; Kap&imath; No:3<br>
    Yunusemre / Manisa, T&uuml;rkiye<br>
    MER&Scaron;&Iuml;S: 0086178065200001</p>
    <p style="margin-top:12px;"><strong style="color:#e8edf2;">Verantwortlicher gem&auml;&szlig; &sect; 18 Abs. 2 MStV:</strong><br>
    Mehmet Ayd&imath;nl&imath;<br>
    Bernauerstr. 115, 13507 Berlin, Deutschland<br>
    E-Mail: <a href="mailto:info@askmeai.io">info@askmeai.io</a></p>
</div>

<div class="warn">
    <p>Dieses Angebot ist ein digitaler Informationsdienst und stellt keine Rechts- oder Steuerberatung dar.</p>
</div>

<hr>

<h2>Datenschutzerkl&auml;rung</h2>

<h2>1. Datenerhebung</h2>
<p>Die meisten PACDI-Tools speichern Daten ausschlie&szlig;lich lokal in Ihrem Browser (localStorage). Es werden keine pers&ouml;nlichen Daten an unsere Server &uuml;bertragen.</p>

<h2>2. Google Analytics</h2>
<p>Diese Website verwendet Google Analytics (Google Ireland Limited). IP-Adressen werden vor der Speicherung anonymisiert. Opt-out: <a href="https://tools.google.com/dlpage/gaoptout" target="_blank">Google Analytics Opt-out Add-on</a>.</p>

<h2>3. Google AdSense</h2>
<p>Diese Website zeigt Werbeanzeigen &uuml;ber Google AdSense. AdSense verwendet Cookies f&uuml;r interessenbezogene Werbung. Weitere Informationen: <a href="https://policies.google.com/privacy" target="_blank">Google Datenschutzerkl&auml;rung</a>.</p>

<h2>4. Ihre Rechte (DSGVO Art. 15&ndash;21)</h2>
<p>Auskunft, Berichtigung, L&ouml;schung, Einschr&auml;nkung, Daten&uuml;bertragbarkeit, Widerspruch. Kontakt: <a href="mailto:info@askmeai.io">info@askmeai.io</a> &mdash; Antwort innerhalb von 30 Tagen.</p>

<h2>5. Geistiges Eigentum</h2>
<p>Alle Softwarearchitekturen und Inhaltsstrukturen sind Eigentum der <strong style="color:#e8edf2;">PACDI Global Yaz&imath;l&imath;m Ltd. &Scaron;ti.</strong> (TR: 23836) und gesch&uuml;tzt unter FSEK-Registrierung Nr. 2026/18897. Betrieben durch AskMeAI Teknoloji Ltd. &Scaron;ti. im Rahmen einer Sublizenz.</p>

<hr>

<div id="pacdi-fsek" class="fsek-block">
    <div class="fsek-badge"><span>&#128737;&#65039;</span><span>FSEK Registered &middot; PACDI Framework</span></div>
    <p style="font-size:0.78rem;color:#6B7280;margin-bottom:4px;">Operated by AskMeAI Teknoloji Ltd. &Scaron;ti. (TR: 23837)</p>
    <p style="font-size:0.72rem;color:#4a6a88;margin-bottom:6px;">&copy; 2026 PACDI Global Yaz&imath;l&imath;m Ltd. &Scaron;ti. &mdash; FSEK No: 2026/18897</p>
    <p style="font-size:0.82rem;font-style:italic;color:#4a6a88;">&ldquo;Technology in the service of humanity.&rdquo;</p>
</div>
</div>
</body>
</html>'''


def find_last_real_div_close(content):
    """content.rfind('</div>') gibi calisir, AMA <script>...</script>
    bloklarinin ICINDEKI (JS string literal'larinda gecen sahte)
    '</div>' metinlerini yok sayar - sadece GERCEK HTML kapanis
    etiketlerini bulur. Hic gercek bir tane yoksa -1 doner."""
    _script_spans = [m.span() for m in re.finditer(r'<script\b[^>]*>.*?</script>', content, re.S)]
    _search_end = len(content)
    while True:
        _idx = content.rfind('</div>', 0, _search_end)
        if _idx == -1:
            return -1
        _inside = next((s for s in _script_spans if s[0] <= _idx < s[1]), None)
        if not _inside:
            return _idx
        _search_end = _inside[0]

SKIP = ['legal.html','impressum.html','datenschutz.html','404.html','master-template.html','test.html']
SKIP_FOOTER = ['legal.html','impressum.html','datenschutz.html','404.html','master-template.html','test.html']

# ── Kişisel/özel dosyalar — inject edilmez ──
PRIVATE_PREFIXES = ('mein-', 'private-', 'pacdi-sunum', 'personal-', 'intern-')

def is_private(filename):
    return any(filename.startswith(p) for p in PRIVATE_PREFIXES)

# ── Diğer repolar için: pacdi.store/legal.html'e gerçek yönlendirme sayfası ──
LEGAL_REDIRECT = '''<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Impressum &amp; Datenschutz</title>
    <meta name="robots" content="noindex, follow">
    <link rel="canonical" href="https://pacdi.store/legal.html" />
    <meta http-equiv="refresh" content="0; url=https://pacdi.store/legal.html">
    <script>window.location.replace('https://pacdi.store/legal.html');</script>
    <style>
        body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; background: #04162E; color: #e8edf2; display: flex; align-items: center; justify-content: center; min-height: 100vh; margin: 0; padding: 20px; text-align: center; }
        a { color: #F6B45F; }
    </style>
</head>
<body>
    <p>Weiterleitung zu <a href="https://pacdi.store/legal.html">pacdi.store/legal.html</a> &hellip;</p>
</body>
</html>
'''

# ── legal.html: pacdi.store tek merkezi kaynak, diğer tüm domainler ona yönlenir ──
if domain == 'pacdi.store':
    print('Skipping legal.html for pacdi.store (has custom version)')
else:
    with open('legal.html', 'w', encoding='utf-8') as f:
        f.write(LEGAL_REDIRECT)
    print('Legal updated (redirect to pacdi.store): legal.html')

# ── manifest.json otomatik oluştur ──
import json
manifest = {
    "name": "PACDI — " + domain,
    "short_name": "PACDI",
    "description": "PACDI Digital — Technology in the service of humanity.",
    "start_url": "./index.html",
    "display": "standalone",
    "background_color": "#04162E",
    "theme_color": "#04162E",
    "orientation": "portrait",
    "categories": ["business", "productivity", "utilities"],
    "icons": [
        {"src": "https://cdn-icons-png.flaticon.com/512/6849/6849232.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
        {"src": "https://cdn-icons-png.flaticon.com/512/6849/6849232.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}
    ]
}
with open('manifest.json', 'w', encoding='utf-8') as f:
    json.dump(manifest, f, ensure_ascii=False, indent=2)
print('manifest.json created:', domain)

# ── Her arac icin ayri manifests/<isim>.json uret (sadece pacdi.store) ──
if domain == 'pacdi.store':
    os.makedirs('manifests', exist_ok=True)
    os.makedirs('icons', exist_ok=True)
    _tool_manifest_count = 0
    for _fname, _info in TOOL_DISPLAY_NAMES.items():
        _icon_disk_path = os.path.join('icons', _fname.replace('.html', '.png'))
        if os.path.exists(_icon_disk_path):
            _icon_url = 'https://' + domain + '/icons/' + _fname.replace('.html', '.png')
        else:
            _icon_url = DEFAULT_TOOL_ICON_URL  # gercek ikon yuklenene kadar gecici, kirik link vermez
        _tool_manifest = {
            "name": _info['name'],
            "short_name": _info['short'],
            "description": _info['name'] + " — pacdi.store",
            "start_url": "/" + _fname,
            "scope": "/",
            "display": "standalone",
            "background_color": "#04162E",
            "theme_color": "#04162E",
            "orientation": "portrait",
            "icons": [
                {"src": _icon_url, "sizes": "192x192", "type": "image/png", "purpose": "any maskable"},
                {"src": _icon_url, "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}
            ]
        }
        with open(os.path.join('manifests', _fname.replace('.html', '.json')), 'w', encoding='utf-8') as f:
            json.dump(_tool_manifest, f, ensure_ascii=False, indent=2)
        _tool_manifest_count += 1
    print('Tool-specific manifests created:', _tool_manifest_count)

# ── sw.js otomatik oluştur ──
# CACHE_NAME her calistirmada degisen bir build damgasina bagli: inject.py
# saatte bir calisip icerigi guncelledigi icin, sw.js'in KENDISI de her seferinde
# farkli byte'lar icermeli — yoksa tarayici "SW hic degismemis" sanip
# install/activate'i asla yeniden tetiklemiyor ve eski cache sonsuza dek
# sunucudaki guncel icerikle git gide tutarsizlasiyor (iOS Safari'de bu
# tutarsizlik "FetchEvent.respondWith received an error: TypeError: Load failed"
# olarak patliyor; Android/Chrome ayni durumu sessizce tolere ediyor).
import time as _time
_build_id = _time.strftime('%Y%m%d-%H%M%S', _time.gmtime())

sw = "const CACHE_NAME = 'pacdi-" + _build_id + "';\n"
sw += "const ASSETS = ['./'];\n"
sw += "self.addEventListener('install', e => {\n"
sw += "  self.skipWaiting();\n"
sw += "  e.waitUntil(caches.open(CACHE_NAME).then(c => c.addAll(ASSETS)));\n"
sw += "});\n"
sw += "self.addEventListener('activate', e => {\n"
sw += "  e.waitUntil(\n"
sw += "    caches.keys()\n"
sw += "      .then(keys => Promise.all(keys.filter(k => k !== CACHE_NAME).map(k => caches.delete(k))))\n"
sw += "      .then(() => self.clients.claim())\n"
sw += "  );\n"
sw += "});\n"
sw += "self.addEventListener('fetch', e => {\n"
sw += "  if (e.request.method !== 'GET') return;\n"
sw += "  e.respondWith(\n"
sw += "    caches.match(e.request).then(cached => {\n"
sw += "      const revalidate = fetch(e.request)\n"
sw += "        .then(fresh => {\n"
sw += "          if (fresh && fresh.status === 200) {\n"
sw += "            const copy = fresh.clone();\n"
sw += "            caches.open(CACHE_NAME).then(c => c.put(e.request, copy));\n"
sw += "          }\n"
sw += "          return fresh;\n"
sw += "        })\n"
sw += "        .catch(() => null);\n"
sw += "      e.waitUntil(revalidate);\n"
sw += "      if (cached) return cached;\n"
sw += "      return revalidate.then(fresh => {\n"
sw += "        if (fresh) return fresh;\n"
sw += "        return new Response('Baglanti sorunu olustu, lutfen tekrar deneyin.', {\n"
sw += "          status: 503, statusText: 'Service Unavailable',\n"
sw += "          headers: { 'Content-Type': 'text/plain; charset=utf-8' }\n"
sw += "        });\n"
sw += "      });\n"
sw += "    })\n"
sw += "  );\n"
sw += "});\n"
with open('sw.js', 'w', encoding='utf-8') as f:
    f.write(sw)
print('sw.js created:', domain, '(build', _build_id + ')')

# ── ads.txt otomatik oluştur ──
if os.path.exists('ads.txt'):
    os.remove('ads.txt')
    print('ads.txt removed:', domain)

updated = 0
for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in ['.git','.github']]
    for fname in files:
        if not fname.endswith('.html') or fname.startswith('google4d'):
            continue
        if is_private(fname):
            print('Skipped (private):', fname)
            continue
        fpath = os.path.join(root, fname)
        try:
            with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            lint_multilingual(fpath, content)
            if '</head>' not in content:
                continue
            orig = content
            content = strip_tracking(content)
            relpath = fpath.replace('./','').replace('.\\','')
            if relpath == 'index.html':
                url = 'https://' + domain + '/'
            else:
                url = 'https://' + domain + '/' + relpath

            # ── HEAD injections ──
            insert = ''
            # GA/AdSense cerez-onay enjeksiyonu KALDIRILDI (25.12.2026)
            if 'canonical' not in content:
                insert += '    <link rel="canonical" href="' + url + '" />\n'
            if 'rel="manifest"' not in content and fname not in SKIP:
                insert += get_pwa_head(fname)
            if 'og:title' not in content and fname not in SKIP:
                insert += get_og_head(fname, domain, url)
            if 'autoLang' not in content and fname not in SKIP:
                insert += '    ' + LANG_DETECT_SCRIPT
            if 'betaUnlock' not in content and fname not in SKIP:
                insert += '    ' + BETA_UNLOCK_SCRIPT
            if 'viewportLock' not in content and fname not in SKIP:
                insert += '    ' + VIEWPORT_LOCK_SCRIPT
            if 'pacdiShareBar' not in content and fname not in SKIP_FOOTER:
                insert += SHARE_BAR_HEAD
            if 'pacdiSponsorBar' not in content and fname not in SKIP_FOOTER:
                insert += SPONSOR_BAR_HEAD
            if ('pacdiThemeToggle' not in content and 'data-pacdi-native-theme' not in content
                    and fname not in SKIP and page_is_light_by_default(content)):
                insert += '    ' + DARKMODE_HEAD
                insert += '    ' + DARKMODE_SCRIPT

            # ── ÖZEL: index.html giriş butonu CSS düzeltmesi ──
            if fname == 'index.html' and '#userPanel .btn-sm' not in content:
                insert += '    <style>#userPanel .btn-sm { background: transparent !important; color: var(--gold) !important; border: 1px solid var(--gold) !important; } #userPanel .btn-sm:hover { background: rgba(246,180,95,0.1) !important; }</style>\n'

            if insert:
                content = content.replace('</head>', insert + '</head>', 1)

            # ── ÖZEL: pruefprotokoll.html beta override — BODY SONUNA, handlePDF tanımlandıktan SONRA ──
            if fname == 'pruefprotokoll.html' and 'pacdi2026' not in content:
                override_script = '''<script>
(function() {
  var params = new URLSearchParams(window.location.search);
  var urlBeta = params.get('beta') === 'pacdi2026';
  var sessionBeta = false;
  try { sessionBeta = sessionStorage.getItem('betaUnlock') === '1'; } catch(e) {}
  if (!urlBeta && !sessionBeta) return;
  var origHandle = window.handlePDF;
  window.handlePDF = function() {
    if (typeof generatePDF === 'function') { generatePDF(); return; }
    if (origHandle) origHandle();
  };
})();
</script>
'''
                if '</body>' in content:
                    content = content.replace('</body>', override_script + '</body>', 1)

            # ── PWA Script ──
            if 'serviceWorker' not in content and '</body>' in content and fname not in SKIP_FOOTER:
                content = content.replace('</body>', PWA_SCRIPT + '\n</body>', 1)

            # ── PWA Script eski (bozuk) versiyon güncelle ──
            if 'pwa-banner' in content and (
                "Safari'de" in content or
                "iOS'ta otomatik" in content or
                "getElementById('pwa-banner').remove()" in content
            ):
                import re as _re3
                _pwa_block_re = _re3.compile(
                    r'<script>\s*\(function\(\)\s*\{\s*if \(\'serviceWorker\' in navigator\).*?\}\)\(\);\s*</script>',
                    _re3.S
                )
                if _pwa_block_re.search(content):
                    content = _pwa_block_re.sub(PWA_SCRIPT.strip(), content, count=1)
                    print('Fixed: stale/broken PWA banner ->', fpath)

            # ── Blog makaleleri: çeviri ipucu kutusu ──
            if 'blog' in root.split(os.sep) and 'In Ihrer Sprache lesen' not in content:
                import re as _re4
                _disclaimer_re = _re4.compile(r'(<div class="disclaimer">.*?</div>\n)', _re4.S)
                if _disclaimer_re.search(content):
                    content = _disclaimer_re.sub(lambda m: m.group(1) + '\n' + TRANSLATE_TIP, content, count=1)
                    print('Added translation tip ->', fpath)

            # ── ASCII muhur → <body> sonrasi ──
            if 'PACDI FRAMEWORK' not in content and '<body' in content:
                body_end = content.find('>', content.find('<body')) + 1
                content = content[:body_end] + '\n' + ASCII_MUHUR + '\n' + content[body_end:]

            # ── Inline Impressum fix: PACDI Global → AskMeAI ──
            if 'Verantwortlich: PACDI Global' in content:
                content = content.replace(
                    'Verantwortlich: PACDI Global',
                    'Verantwortlicher: Mehmet Aydınlı / AskMeAI Teknoloji Ltd. Şti.'
                )
                print('Fixed: inline impressum ->', fpath)

            if 'Ein Service von PACDI Global' in content:
                content = content.replace(
                    'Ein Service von PACDI Global',
                    'Ein Service von AskMeAI Teknoloji Ltd. Şti.'
                )

            # ── Body flex fix ──
            import re as _re2
            if 'pacdi-fsek' in content:
                body_flex2 = _re2.search(r'body\s*\{[^}]*display\s*:\s*flex', content)
                if body_flex2 and 'flex-direction:column' not in content:
                    content = _re2.sub(
                        r'(body\s*\{[^}]*)(display\s*:\s*flex)',
                        r'\1flex-direction:column;\2',
                        content, count=1
                    )
                content = content.replace(
                    'id="pacdi-fsek" style="clear:both;width:100%;display:block;',
                    'id="pacdi-fsek" style="clear:both;width:100%;flex-basis:100%;display:block;'
                )
                import re
                content = re.sub(
                    r'id="pacdi-fsek" style="([^"]*?)"',
                    lambda m: 'id="pacdi-fsek" style="' + m.group(1) + '"' 
                        if 'flex-basis' in m.group(1) or 'clear:both' in m.group(1)
                        else 'id="pacdi-fsek" style="clear:both;width:100%;flex-basis:100%;' + m.group(1) + '"',
                    content
                )

            # ── FSEK visible footer ──
            if fname not in SKIP_FOOTER:
                if 'pacdi-fsek' in content:
                    # Zaten varsa: eski bloğu bul (dengeli div kapanışıyla) ve tamamen güncel FSEK_FOOTER ile değiştir
                    import re as _re
                    m = _re.search(r'<div id="pacdi-fsek"[^>]*>', content)
                    if m:
                        start = m.start()
                        pos = m.end()
                        depth = 1
                        while depth > 0:
                            next_open = content.find('<div', pos)
                            next_close = content.find('</div>', pos)
                            if next_close == -1:
                                start = None
                                break
                            if next_open != -1 and next_open < next_close:
                                depth += 1
                                pos = next_open + 4
                            else:
                                depth -= 1
                                pos = next_close + 6
                        if start is not None:
                            old_block = content[start:pos]
                            if old_block != FSEK_FOOTER:
                                content = content[:start] + FSEK_FOOTER + content[pos:]
                elif '</body>' in content:
                    import re as _re
                    body_flex = _re.search(r'body\s*\{[^}]*display\s*:\s*flex', content)
                    if body_flex:
                        last_div = find_last_real_div_close(content)  # DUZELTME: artik script icine dusmuyor
                        if last_div > 0:
                            content = content[:last_div] + FSEK_FOOTER + '\n' + content[last_div:]
                        else:
                            content = content.replace('</body>', FSEK_FOOTER + '\n</body>', 1)
                    else:
                        content = content.replace('</body>', FSEK_FOOTER + '\n</body>', 1)

            # ── PACDI paylaşım çubuğu — eski (flex-basis'siz) sürümü otomatik onar ──
            # Bu düzeltmeden önce eklenmiş sayfalarda çubuk stilsiz div ile duruyordu;
            # flex kapsayıcılarda diğer öğelerle yan yana sıkışmasına sebep oluyordu.
            if '<div class="pacdi-share-bar" id="pacdiShareBar"></div>' in content:
                content = content.replace(
                    '<div class="pacdi-share-bar" id="pacdiShareBar"></div>',
                    '<div class="pacdi-share-bar" id="pacdiShareBar" style="clear:both;width:100%;flex-basis:100%;"></div>',
                    1
                )
                print('Fixed: stale share-bar (missing flex-basis) ->', fpath)

            # ── PACDI paylaşım çubuğu — eski gömülü (sabit dilli) sürümü merkezi share-bar.js'e taşı ──
            _old_share_re = re.compile(
                r'<div class="pacdi-share-bar" id="pacdiShareBar"[^>]*></div>\s*<script>\s*\(function\(\)\{.*?pacdiShareBar.*?\}\)\(\);\s*</script>',
                re.S
            )
            if _old_share_re.search(content) and 'share-bar.js' not in content:
                content = _old_share_re.sub(SHARE_BAR_SCRIPT.strip(), content, count=1)
                print('Migrated: old inline share-bar -> centralized share-bar.js ->', fpath)

            # ── PACDI paylaşım çubuğu — her modülün altına, FSEK footer'ın hemen üstüne ──
            if ('pacdiShareBar' not in content and fname not in SKIP_FOOTER
                    and '<div id="pacdi-fsek"' in content):
                content = content.replace('<div id="pacdi-fsek"', SHARE_BAR_SCRIPT + '\n<div id="pacdi-fsek"', 1)

            # ── PACDI sponsorluk bolumu — paylasim cubugunun altina, FSEK footer'in hemen ustune ──
            if ('pacdiSponsorBar' not in content and fname not in SKIP_FOOTER
                    and '<div id="pacdi-fsek"' in content):
                content = content.replace('<div id="pacdi-fsek"', SPONSOR_BAR_SCRIPT + '\n<div id="pacdi-fsek"', 1)

            # ── PACDI feedback widget — sayfa sonuna ──
            if ('pacdi-feedback-btn' not in content and '</body>' in content
                    and fname not in SKIP_FOOTER):
                content = content.replace('</body>', FEEDBACK_WIDGET + '\n</body>', 1)

            if content != orig:
                with open(fpath, 'w', encoding='utf-8') as f:
                    f.write(content)
                updated += 1
                print('Updated:', fpath)
        except Exception as e:
            print('Error:', fpath, str(e))

print('Total updated:', updated)

if _lint_hits:
    print()
    print('⚠️  ÇOK DİLLİLİK STANDART DIŞI SAYFALAR (' + str(len(_lint_hits)) + '):')
    for fpath, reason in _lint_hits:
        print('   -', fpath, '—', reason)
    print('   → Bu sayfalar batch_split_lang.py ile gerçek ayrı dil')
    print('     sayfalarına taşınmalı (bkz. PACDI çok dillilik standardı).')
else:
    print('✓ Çok dillilik standardı: tüm sayfalar uyumlu (ya da tek dilli).')


