"""/car-rental/ = the MY WAY Rent a Car home page (templates/myway_home.html), used as-is.

Only paths and links are adjusted so it works inside rhodestravelers.com:
assets -> ../media/rental/, pages that exist only on the MY WAY site are dropped or pointed
to the matching Rhodes Travellers page, and the Rhodes Travellers analytics beacon is added.
"""
import json
import os
import re

ASSETS = "../media/rental/"
BEACON = ('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
          'data-cf-beacon=\'{"token": "f1d7cadb527c4a8ca39943a8f48789b6"}\'></script>')
# MY WAY sub-pages -> Rhodes Travellers pages
LINKS = {
    "rhodes-travel-guide/index.html": "../",
    "privacy-policy/index.html": "../privacy/",
    "cookie-policy/index.html": "../privacy/",
    "legal-notice/index.html": "../terms/",
    "rental-terms/index.html": "../terms/",
    "accessibility/index.html": "../accessibility/",
}


from rhodes_articles import GROUP_URL, FB_ICON

RT_HEAD = """<link rel="stylesheet" href="../fonts/fonts.css">
<style>
  .rt-bar { position: sticky; top: 0; z-index: 60; background: #0B2A4A; color: #fff; font-family: "Figtree", system-ui, sans-serif; }
  .rt-bar .rt-wrap { max-width: 1180px; margin: 0 auto; padding: 0 20px; display: flex; align-items: center; gap: 20px; height: 56px; }
  .rt-brand { font-family: "Marcellus", "Times New Roman", serif; font-size: 21px; color: #fff; text-decoration: none; white-space: nowrap; display: inline-flex; align-items: center; gap: 10px; flex-shrink: 0; }
  .rt-brand img { width: 38px; height: 38px; border-radius: 50%; }
  .rt-bar nav { display: flex; gap: 2px; overflow: hidden; flex: 0 1 auto; min-width: 0; margin-inline-start: auto; }
  @media (min-width: 1200px) { .rt-bar .rt-wrap { max-width: 1600px; } }
  .rt-bar.tight .rt-brand span { display: none; }
  .rt-bar.tight nav a { padding: 6px 8px; font-size: 14.5px; }
  .rt-bar .more { position: relative; flex-shrink: 0; margin-inline-start: -14px; }
  .rt-bar .more[hidden] { display: none; }
  .rt-bar .more-i { display: none; font-size: 20px; line-height: 1; }
  .rt-bar .more > button { font: 500 15px "Figtree", system-ui, sans-serif; color: rgba(255,255,255,.9); background: none; border: 0; padding: 6px 11px; border-radius: 999px; cursor: pointer; white-space: nowrap; }
  .rt-bar .more > button:hover, .rt-bar .more > button[aria-expanded="true"] { color: #fff; background: rgba(255,255,255,.12); }
  .rt-bar .more.has-current > button { color: #0B2A4A; background: #fff; }
  .rt-bar .more-menu { position: absolute; top: calc(100% + 10px); inset-inline-end: 0; min-width: 210px; background: #fff; border-radius: 14px; box-shadow: 0 18px 44px rgba(8,28,50,.28); padding: 6px; display: grid; z-index: 1001; }
  .rt-bar .more-menu[hidden] { display: none; }
  .rt-bar .more-menu a { color: #13202F; text-decoration: none; font-size: 15px; font-weight: 500; padding: 10px 12px; border-radius: 10px; white-space: nowrap; }
  .rt-bar .more-menu a:hover, .rt-bar .more-menu a[aria-current="page"] { background: #E8F1FA; color: #0B2A4A; }
  @media (max-width: 640px) {
    .rt-bar nav { display: none; }
    .rt-bar .more { margin-inline-start: auto; }
    .rt-bar .more > button { padding: 6px 10px; }
    .rt-bar .more .more-i { display: inline; } .rt-bar .more .more-c { display: none; }
    .rt-bar .more .more-t { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
    .rt-bar .more .more-menu { position: fixed; top: 62px; inset-inline: 12px; min-width: 0; }
  }
  .rt-bar nav::-webkit-scrollbar { display: none; }
  .rt-bar nav a { text-decoration: none; font-size: 15px; font-weight: 500; padding: 6px 12px; border-radius: 999px; white-space: nowrap; color: rgba(255,255,255,.82); }
  .rt-bar nav a:hover { color: #fff; background: rgba(255,255,255,.1); }
  .rt-bar nav a[aria-current="page"] { color: #0B2A4A; background: #fff; }
  .rt-fb { display: inline-flex; align-items: center; justify-content: center; width: 34px; height: 34px; border-radius: 50%; color: #fff; background: transparent; flex-shrink: 0; }
  .rt-fb svg { width: 100%; height: 100%; display: block; }
  .rt-bar a:focus-visible, .rt-foot a:focus-visible { outline: 3px solid #ffbf00; outline-offset: 2px; }
  header.top { top: 56px !important; }
  html { scroll-padding-top: 140px !important; }
  .rt-foot { background: #0B2A4A; color: #dbe7f7; font: 15px/1.5 "Figtree", system-ui, sans-serif; text-align: center; padding: 22px 20px; }
  .rt-foot a { color: #fff; font-weight: 600; }
  @media (max-width: 760px) {
    .rt-brand span { display: none; }
    .rt-bar .rt-wrap { gap: 10px; padding: 0 12px; }
    .rt-bar nav a { font-size: 14px; padding: 6px 9px; }
    html { scroll-padding-top: 130px !important; }
  }
</style>
"""
RT_BAR = """<header class="rt-bar">
  <div class="rt-wrap">
    <a class="rt-brand" href="../" aria-label="Rhodes Travellers home"><img src="../img/logo-160.webp" width="38" height="38" alt=""><span>Rhodes Travellers</span></a>
    <nav aria-label="Rhodes Travellers sections"><a href="../">Trip planner</a><a href="../guides/">Guides</a><a href="../places/">Recommended</a><a href="../flights/">Flights</a><a href="../fly/">Getaways</a><a href="./" aria-current="page">Car rental</a><a href="../#do">Things to do</a></nav>
    <div class="more" hidden><button type="button" aria-expanded="false" aria-controls="more-menu"><span class="more-i" aria-hidden="true">☰</span><span class="more-t">More</span><span class="more-c" aria-hidden="true"> ▾</span></button><div class="more-menu" id="more-menu" hidden></div></div>
    <a class="rt-fb" href="%s" target="_blank" rel="noopener" aria-label="Rhodes Travellers on Facebook" title="Rhodes Travellers on Facebook">%s</a>
  </div>
</header>
<script>
/* top menu: keep it on one row; links that don't fit go into "More" */
(function () {
  var MORE = { en: "More", he: "עוד", de: "Mehr", fr: "Plus", it: "Altro", es: "Más", nl: "Meer", sv: "Mer", no: "Mer", da: "Mere", fi: "Lisää", pl: "Więcej", cs: "Více", hu: "Több", el: "Περισσότερα" };
  var nav = document.querySelector(".rt-bar nav"), wrap = document.querySelector(".rt-bar .more"), btn = wrap.querySelector("button"), menu = document.getElementById("more-menu");
  wrap.querySelector(".more-t").textContent = MORE[(document.documentElement.lang || "en").slice(0, 2)] || MORE.en;
  var all = [].slice.call(nav.querySelectorAll("a"));
  function fit() {
    all.forEach(function (a) { nav.appendChild(a); });
    wrap.hidden = true;
    if (window.innerWidth <= 640) { wrap.hidden = false; all.forEach(function (a) { menu.appendChild(a); }); wrap.classList.toggle("has-current", false); return; }
    if (nav.scrollWidth <= nav.clientWidth + 1) return;
    wrap.hidden = false;
    for (var i = all.length - 1; i >= 0 && nav.scrollWidth > nav.clientWidth + 1; i--) menu.insertBefore(all[i], menu.firstChild);
    wrap.classList.toggle("has-current", !!menu.querySelector('[aria-current]'));
  }
  function open(v) { menu.hidden = !v; btn.setAttribute("aria-expanded", String(v)); }
  btn.addEventListener("click", function () { open(menu.hidden); if (!menu.hidden) { var f = menu.querySelector("a"); f && f.focus(); } });
  menu.addEventListener("click", function (e) { if (e.target.closest("a")) open(false); });
  document.addEventListener("click", function (e) { if (!wrap.contains(e.target)) open(false); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !menu.hidden) { open(false); btn.focus(); } });
  var t; window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(function () { open(false); fit(); }, 100); });
  fit(); window.addEventListener("load", fit); if (document.fonts) document.fonts.ready.then(fit);
})();
</script>
""" % (GROUP_URL, FB_ICON)
RT_FOOT = """<div class="rt-foot">Car rental on Rhodes Travellers is provided by the local company MY WAY Rent a Car. &nbsp;
<a href="../">Rhodes Travellers</a> · <a href="../about/">About</a> · <a href="../privacy/">Privacy</a> · <a href="../terms/">Terms</a> · <a href="../accessibility/">Accessibility</a></div>
"""


def build_cars(css, site, site_dir, templates_dir):
    h = open(os.path.join(templates_dir, "myway_home.html"), encoding="utf-8").read()
    url = site.rstrip("/") + "/car-rental/"

    # assets live in /media/rental/
    h = re.sub(r'(["\'(])assets/', r"\1" + ASSETS, h)
    h = h.replace('"logo.png"', '"' + ASSETS + 'logo.png"')

    # head: our address, no hreflang to MY WAY language pages
    h = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", h)
    h = h.replace('<link rel="canonical" href="https://www.rhodesrentalcar.com/">', '<link rel="canonical" href="%s">' % url)
    h = h.replace('<meta property="og:url" content="https://www.rhodesrentalcar.com/">', '<meta property="og:url" content="%s">' % url)
    h = h.replace('content="%smyway-vito-office-wide.webp"' % ASSETS, 'content="%s/media/rental/myway-vito-office-wide.webp"' % site.rstrip("/"))

    # language menu points at MY WAY pages that aren't part of this site
    h = re.sub(r'\s*<details class="lang">.*?</details>', "", h, flags=re.S)
    # footer SEO link rows (car types / delivery areas) point at MY WAY-only pages
    h = re.sub(r'<div class="wrap legal-links seo-links">.*?</div>', "", h, flags=re.S)
    for a, b in LINKS.items():
        h = h.replace('href="%s"' % a, 'href="%s"' % b)
    h = h.replace('>Rhodes guide<', '>Rhodes Travellers guide<')
    # any other relative page link left -> the same page on the MY WAY site
    h = re.sub(r'href="([a-z][a-z0-9-]*/)index\.html"', r'href="https://www.rhodesrentalcar.com/\1"', h)

    # one WhatsApp button is enough: the header and the car card already have one, so no floating round button
    h = re.sub(r'<a class="fab" [^>]*>.*?</a>\s*', "", h, count=1, flags=re.S)

    # WhatsApp messages say where the customer came from, so MY WAY can count enquiries from this site
    h = h.replace("Hi%20MY%20WAY%21", "Hi%20MY%20WAY%21%20%28via%20Rhodes%20Travellers%29")
    h = h.replace("Hi MY WAY! I would like", "Hi MY WAY! (via Rhodes Travellers) I would like")

    # Rhodes Travellers site header on top (same as every other page), MY WAY header sticks under it
    h = h.replace("</head>", RT_HEAD + "</head>", 1)
    h = h.replace('<header class="top">', RT_BAR + '<header class="top">', 1)
    h = h.replace("</footer>", "</footer>\n" + RT_FOOT, 1)
    h = h.replace("</body>", BEACON + "\n</body>", 1)

    h = add_quote_help(h)

    from rhodes_office import make_office_assets, make_car_cuts
    office = make_office_assets(os.path.join(site_dir, "media", "rental"))
    if office and make_car_cuts(os.path.join(site_dir, "media", "rental", "cut"), os.path.join(site_dir, "media", "rental", "cut-s")):
        h = h.replace(ASSETS + "cut/", ASSETS + "cut-s/")   # cleaned car pictures for the photo background
        # cars further out sit closer together, so the row reads as one group
        h = h.replace("translateX('+(dir*o*gap)+'%)", "translateX('+(dir*(a<=1?o*gap:(o<0?-1:1)*(gap+(a-1)*gap*.6)))+'%)")

    langs = [l for l in CAR_LANGS if os.path.exists(os.path.join(templates_dir, "myway_i18n", l + ".json"))]
    alts = '<link rel="alternate" hreflang="en" href="%s">\n' % url + "".join(
        '<link rel="alternate" hreflang="%s" href="%s/%s/car-rental/">\n' % (l, site.rstrip("/"), l) for l in langs) + \
        '<link rel="alternate" hreflang="x-default" href="%s">\n' % url
    out = os.path.join(site_dir, "car-rental")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        he = add_office(h, ASSETS, "en") if office else h
        f.write(he.replace("</head>", alts + "</head>", 1) if langs else he)
    urls = [url]
    for l in langs:
        tr = json.load(open(os.path.join(templates_dir, "myway_i18n", l + ".json"), encoding="utf-8"))
        tr = dict(EXTRA_TR.get(l, {}), **{k: v for k, v in tr.items() if v})
        lurl = "%s/%s/car-rental/" % (site.rstrip("/"), l)
        hl = localize(h, l, tr, url, lurl).replace("</head>", alts + "</head>", 1)
        if office:
            hl = add_office(hl, "../" + ASSETS, l)
        d = os.path.join(site_dir, l, "car-rental")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(hl)
        urls.append(lurl)
    return urls


# ---------------- translated car rental pages: /<lang>/car-rental/ ----------------
CAR_LANGS = ("he", "de")
FOOT_TXT = {"he": "השכרת הרכב ב-Rhodes Travellers מסופקת על ידי חברת ההשכרה המקומית MY WAY Rent a Car.",
            "de": "Die Autovermietung auf Rhodes Travellers bietet das lokale Unternehmen MY WAY Rent a Car an."}
# words the MY WAY dictionary leaves in English (filters, car badges) and the short perk under the car
EXTRA_TR = {
    "he": {"Any": "הכל", "Automatic": "אוטומטי", "Manual": "ידני", "Gearbox": "תיבת הילוכים", "Hybrid": "היברידי",
           "Convertible": "גג נפתח", "Compact": "קומפקטי", "Diesel": "דיזל", "Petrol": "בנזין", "Estate": "סטיישן",
           "Reply on WhatsApp": "מענה אישי בוואטסאפ",
           "Price varies with the season and the number of rental days": "משתנה לפי עונת התיירות ומספר ימי ההשכרה"},
    "de": {"Any": "Egal", "Automatic": "Automatik", "Manual": "Schaltgetriebe", "Gearbox": "Getriebe", "Hybrid": "Hybrid",
           "Convertible": "Cabrio", "Compact": "Kompakt", "Diesel": "Diesel", "Petrol": "Benzin", "Estate": "Kombi",
           "Reply on WhatsApp": "Persönliche Antwort per WhatsApp",
           "Price varies with the season and the number of rental days": "Abhängig von Reisesaison und Mietdauer"},
}
LANGNOTE = {"he": " (Customer language: Hebrew)", "de": " (Customer language: German)"}


def localize(h, lang, tr, en_url, url):
    """The English car page (one folder deep) -> /<lang>/car-rental/ (two folders deep), translated with tr."""
    import html as _h
    from rhodes_articles import LOC
    L = LOC[lang]
    tr = {k: v for k, v in tr.items() if v}
    h = h.replace('"../', '"../../').replace("'../", "'../../").replace("(../", "(../../").replace(" ../", " ../../")
    h = h.replace('<html lang="en" dir="ltr">', '<html lang="%s" dir="%s">' % (lang, L["dir"]), 1)
    h = h.replace('<link rel="canonical" href="%s">' % en_url, '<link rel="canonical" href="%s">' % url)
    h = h.replace('<meta property="og:url" content="%s">' % en_url, '<meta property="og:url" content="%s">' % url)

    # Rhodes Travellers bar and footer
    n = L["nav"]
    nav_en = '<a href="../../">Trip planner</a><a href="../../guides/">Guides</a><a href="../../places/">Recommended</a><a href="../../flights/">Flights</a><a href="../../fly/">Getaways</a><a href="./" aria-current="page">Car rental</a><a href="../../#do">Things to do</a>'
    pl_href = "../places/"   # every car-rental language also has its own /<lang>/places/ page
    nav_l = ('<a href="../">%s</a><a href="../guides/">%s</a><a href="%s">%s</a><a href="../../flights/">%s</a><a href="../fly/">%s</a><a href="./" aria-current="page">%s</a><a href="../#do">%s</a>'
             % ((_h.escape(n[0]), _h.escape(n[1]), pl_href, _h.escape(L.get("places_nav", "Recommended"))) + tuple(_h.escape(x) for x in n[2:])))
    assert nav_en in h
    h = h.replace(nav_en, nav_l, 1)
    h = h.replace('<a class="rt-brand" href="../../" aria-label="Rhodes Travellers home">', '<a class="rt-brand" href="../" aria-label="%s">' % _h.escape(L["brand_aria"]), 1)
    h = h.replace('aria-label="Rhodes Travellers on Facebook" title="Rhodes Travellers on Facebook"', 'aria-label="%s" title="%s"' % (_h.escape(L["fb"]), _h.escape(L["fb"])))
    g = L["legal"]
    foot_en = ('Car rental on Rhodes Travellers is provided by the local company MY WAY Rent a Car. &nbsp;\n<a href="../../">Rhodes Travellers</a> · <a href="../../about/">About</a> · '
               '<a href="../../privacy/">Privacy</a> · <a href="../../terms/">Terms</a> · <a href="../../accessibility/">Accessibility</a>')
    assert foot_en in h
    h = h.replace(foot_en, '%s &nbsp;\n<a href="../">Rhodes Travellers</a> · <a href="../../about/">%s</a> · <a href="../../privacy/">%s</a> · <a href="../../terms/">%s</a> · <a href="../../%saccessibility/">%s</a>'
                  % (_h.escape(FOOT_TXT[lang]), g[0], g[1], g[2], (lang + "/") if L["own_a11y"] else "", g[3]), 1)

    def t(x):
        k = _h.unescape(x.strip())
        return tr.get(k)

    # text nodes and attributes, outside <script>/<style>
    parts = re.split(r"(<script\b.*?</script>|<style\b.*?</style>)", h, flags=re.S)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        seg = re.sub(r">([^<>]+)<", lambda m: (">" + m.group(1).replace(m.group(1).strip(), _h.escape(t(m.group(1)), quote=False)) + "<") if t(m.group(1)) else m.group(0), seg)
        seg = re.sub(r'\b(alt|aria-label|placeholder|title|data-label)="([^"]+)"', lambda m: '%s="%s"' % (m.group(1), _h.escape(t(m.group(2)))) if t(m.group(2)) else m.group(0), seg)
        seg = re.sub(r'(<meta (?:name="description"|property="og:(?:title|description)"|name="twitter:(?:title|description)") content=")([^"]+)(")',
                     lambda m: m.group(1) + _h.escape(t(m.group(2))) + m.group(3) if t(m.group(2)) else m.group(0), seg)
        parts[i] = seg
    # <title> sits outside scripts too, handled above; car data (JSON) and the small UI dictionary inside the scripts
    for i in range(1, len(parts), 2):
        seg = parts[i]
        if 'id="carData"' in seg:
            mm = re.match(r"(<script[^>]*>)(.*)(</script>)", seg, re.S)
            data = json.loads(mm.group(2))
            for d in data:
                d["alt"] = tr.get(d["alt"], d["alt"])
                d["html"] = re.sub(r">([^<>]+)<", lambda m: (">" + _h.escape(t(m.group(1)), quote=False) + "<") if t(m.group(1)) else m.group(0), d["html"])
            seg = mm.group(1) + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + mm.group(3)
        if "I18N={" in seg:
            mm = re.search(r"I18N=(\{.*?\})", seg)
            ui = json.loads(mm.group(1))
            ui = {k: (LANGNOTE[lang] if k == "langnote" else tr.get(v, v)) for k, v in ui.items()}
            seg = seg.replace(mm.group(1), json.dumps(ui, ensure_ascii=False), 1)
        parts[i] = seg
    return "".join(parts)


# ---------------- the real MY WAY office behind the car picker ----------------
OFFICE_CSS = """<style id="office-stage">
#cars .show{padding:0;overflow:hidden;border:0;border-radius:28px;background:linear-gradient(180deg,#ffffff 0%,#eef5fe 40%,#d6e6fa 78%,#c3d9f6 100%);box-shadow:0 30px 70px -30px rgba(7,35,75,.55)}
#cars .stage{height:clamp(420px,42vw,580px)!important;isolation:isolate;background:#8fb8e3;container-type:size}
#cars .scene{--sw:max(168cqw,178.1cqh);position:absolute;z-index:-3;width:var(--sw);aspect-ratio:2928/1644;left:calc(50cqw - var(--sw)*var(--cx,.448));top:calc(var(--sw)/1.781*var(--ty,-.165));pointer-events:none;animation:ofcKB 40s ease-in-out infinite alternate;transform-origin:50% 40%}
#cars .scene>img.bg{position:absolute;inset:0;width:100%;height:100%;display:block}
#cars .scene.blur{z-index:-2;filter:blur(8px) saturate(1.05);-webkit-mask-image:linear-gradient(to bottom,transparent 0,transparent 64%,#000 80%);mask-image:linear-gradient(to bottom,transparent 0,transparent 64%,#000 80%)}
#cars .stage .tint{position:absolute;inset:0;z-index:-1;pointer-events:none;background:linear-gradient(to right,rgba(238,244,251,.8) 0,rgba(238,244,251,0) 9%,rgba(238,244,251,0) 91%,rgba(238,244,251,.8) 100%),linear-gradient(to bottom,rgba(8,30,60,.16) 0,rgba(8,30,60,0) 16%,rgba(8,30,60,0) 68%,rgba(238,244,251,.8) 82%,#eef4fb 95%,#eef4fb 100%)}
@keyframes ofcKB{from{transform:scale(1.01)}to{transform:scale(1.07) translate(-1%,.8%)}}
#cars .stage::before{left:28%;right:28%;bottom:3%;height:11%;background:radial-gradient(closest-side,rgba(6,27,57,.5),rgba(6,27,57,.14) 60%,transparent)}
#cars .stage::after{left:19%;right:19%;bottom:-4%;height:21%;border:2px solid rgba(255,255,255,.8);background:radial-gradient(closest-side,rgba(255,255,255,.95),rgba(255,255,255,.4) 55%,rgba(255,255,255,0));box-shadow:0 0 40px rgba(255,255,255,.5)}
#cars .cf-item{top:77%!important;width:min(33%,410px)!important}
#cars .cf-item img{filter:drop-shadow(0 16px 16px rgba(0,0,0,.35))}
@media (min-width:901px) and (max-width:1199px){#cars .cf-item{top:72%!important}}
#cars .st-nav{background:rgba(255,255,255,.85);backdrop-filter:blur(10px);border-color:rgba(255,255,255,.7)}
#cars .st-count{background:rgba(255,255,255,.88);backdrop-filter:blur(8px)}
#cars .st-info{padding:12px 22px 16px!important;border-top:0}
#cars a.ofc-map{position:absolute;top:14px;left:50%;transform:translateX(-50%);z-index:22;display:flex;align-items:center;gap:7px;padding:7px 15px 7px 11px;border-radius:999px;background:rgba(255,255,255,.9);color:#0B2A4A;font:800 .84rem Manrope,Arial,sans-serif;white-space:nowrap;text-decoration:none;backdrop-filter:blur(8px);box-shadow:0 8px 20px rgba(0,0,0,.2)}
#cars a.ofc-map svg{width:18px;height:18px;flex:none}
#cars a.ofc-map:hover{background:#fff}
@media (max-width:900px){
 #cars .show{border-radius:22px}
 #cars .stage{height:360px!important}
 #cars .scene{--sw:max(100cqw,178.1cqh);--cx:.47;--ty:-.06}
 #cars .cf-item{top:75%!important;width:68%!important}
 #cars .st-info{padding:12px 14px 16px!important}
 #cars a.ofc-map{font-size:.74rem;top:10px;padding:6px 11px 6px 9px;left:auto;transform:none;inset-inline-start:10px}
}
@media (prefers-reduced-motion:reduce){#cars .scene{animation:none}}
</style>"""
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=My+Way+Rent+a+Car+Kremasti+Rhodes"
MAPS_TXT = {"en": "Our branch on Google Maps", "he": "הסניף שלנו ב-Google Maps", "de": "Unsere Filiale auf Google Maps"}
MAPS_PIN = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 22s7-6.1 7-12a7 7 0 1 0-14 0c0 5.9 7 12 7 12z" fill="#EA4335"/>'
            '<circle cx="12" cy="10" r="2.6" fill="#fff"/></svg>')


def add_office(h, media, lang):
    """Put the office photo behind the car picker and a Google Maps link on top. media = path to media/rental/."""
    def scene(cls):
        return ('<div class="scene%s" aria-hidden="true"><img class="bg" src="%soffice-front.webp" srcset="%soffice-front-s.webp 1100w, %soffice-front.webp 2000w" '
                'sizes="(max-width:900px) 600px, 1200px" alt="" decoding="async">'
                '</div>') % ((cls,) + (media,) * 3)
    pin = ('<a class="ofc-map" href="%s" target="_blank" rel="noopener">%s%s ↗</a>' % (MAPS_URL, MAPS_PIN, MAPS_TXT.get(lang, MAPS_TXT["en"])))
    a = '<div class="stage cf" id="stage">'
    if h.count(a) != 1:
        return h
    h = h.replace(a, a + scene("") + scene(" blur") + '<div class="tint" aria-hidden="true"></div>' + pin, 1)
    h = h.replace("</head>", OFFICE_CSS + "</head>", 1)
    # the type / gearbox filters move onto the photo, so the section is shorter
    m = re.search(r'\n\s*<div class="pick">.*?</div></div>\s*</div>', h, re.S)
    if m and h.count('<a class="ofc-map"') == 1:
        pick = m.group(0).strip().replace('<div class="pick">', '<div class="pick on-cover">', 1)
        h = h[:m.start()] + h[m.end():]
        h = h.replace('<a class="ofc-map"', pick + '<a class="ofc-map"', 1)
        h = h.replace("</head>", COVER_PICK_CSS + "</head>", 1)
    return h


COVER_PICK_CSS = """<style id="cover-pick">
#cars .scene>img.bg{filter:blur(5px) saturate(.75)}
#cars .scene.blur{display:none}
#cars .stage .tint{background:linear-gradient(180deg,rgba(31,95,191,.55) 0%,rgba(120,170,235,.42) 38%,rgba(234,242,253,.8) 74%,#fff 100%)!important}
#cars .pick.on-cover{position:absolute;z-index:24;top:14px;left:50%;transform:translateX(-50%);margin:0;display:flex;flex-wrap:nowrap;align-items:center;gap:6px;
 padding:5px;border-radius:16px;background:rgba(255,255,255,.88);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);box-shadow:0 10px 26px -12px rgba(6,27,57,.45);max-width:calc(100% - 150px)}
#cars .on-cover .pick-row{display:flex;gap:0;margin:0}
#cars .on-cover .pick-l{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
#cars .on-cover .chips{border:0;background:none;padding:0;gap:2px;flex-wrap:nowrap}
#cars .on-cover .chips button{padding:8px 13px;font-size:.84rem;white-space:nowrap}
#cars .on-cover .pick-row+.pick-row{border-inline-start:1px solid #d5e0ee;padding-inline-start:6px}
#cars a.ofc-map{top:auto;bottom:16px;left:16px;transform:none}
@media (max-width:1199px) and (min-width:901px){
 #cars .on-cover .chips button{padding:7px 10px;font-size:.78rem}
}
@media (max-width:900px){
 #cars .pick.on-cover{top:8px;left:8px;right:8px;transform:none;max-width:none;padding:4px;border-radius:14px;overflow-x:auto;scrollbar-width:none;-webkit-overflow-scrolling:touch;
  -webkit-mask-image:linear-gradient(to left,transparent 0,#000 26px);mask-image:linear-gradient(to left,transparent 0,#000 26px)}
 [dir=rtl] #cars .pick.on-cover{-webkit-mask-image:linear-gradient(to right,transparent 0,#000 26px);mask-image:linear-gradient(to right,transparent 0,#000 26px)}
 #cars .pick.on-cover::-webkit-scrollbar{display:none}
 #cars .on-cover .chips button{padding:7px 11px;font-size:.78rem}
 #cars .st-count{display:none}
 #cars a.ofc-map{bottom:10px;left:10px;inset-inline-start:auto;font-size:0;gap:0;padding:8px;border-radius:50%}
 #cars a.ofc-map svg{width:20px;height:20px}
}
</style>"""


# ---------------- easier to ask for a price: perks by the buttons, a quote bar on phones ----------------
PERKS = '<ul class="si-perks"><li>Unlimited km</li><li>Free delivery</li><li>Reply on WhatsApp</li></ul>'
QBAR = ('<div class="qbar" id="qbar" aria-hidden="true"><span class="qb-car"><small>Price on request</small><b></b></span>'
        '<button type="button" class="btn primary" tabindex="-1">Get a quote</button></div>')
QUOTE_CSS = """<style id="quote-help">
.si-perks{list-style:none;margin:0 0 10px;padding:0;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:.8rem;font-weight:700;color:#0b6b3a}
.si-perks li{display:flex;align-items:center;gap:5px;white-space:nowrap}
.si-perks li::before{content:"";width:14px;height:14px;flex-shrink:0;border-radius:50%;background:#16a34a url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='%23fff' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/10px no-repeat}
.price-why{display:block;margin-top:2px;font-size:.72rem;font-weight:600;color:#5b6b80;line-height:1.35}
.qbar{display:none}
@media (min-width:901px){
 #cars .st-info .si-c{flex-direction:column;align-items:center;gap:7px}
 #cars .si-perks{margin:0;justify-content:center;gap:2px 10px;font-size:.72rem;max-width:300px}
 #cars .si-perks li::before{width:12px;height:12px;background-size:8px}
}
@media (max-width:900px){
 #cars .st-info .si-c{order:1}
 #cars .st-info .st-specs{order:2}
 #cars .si-perks{justify-content:center}
 html.qb-on .a11y-btn{bottom:96px!important}
 .qbar{display:flex;align-items:center;gap:12px;position:fixed;inset-inline:10px;bottom:10px;z-index:900;padding:10px 10px 10px 16px;border-radius:18px;
  background:linear-gradient(135deg,#ffffff 0%,#eef5fe 50%,#d3e4fa 100%);box-shadow:0 12px 34px -8px rgba(6,27,57,.45);border:1px solid #c3d9f6;
  transform:translateY(140%);visibility:hidden;transition:transform .3s ease,visibility 0s .3s}
 [dir=rtl] .qbar{padding:10px 16px 10px 10px}
 .qbar.on{transform:none;visibility:visible;transition:transform .3s ease}
 .qbar .qb-car{flex:1;min-width:0;display:grid;line-height:1.2}
 .qbar small{font-size:.72rem;color:#5b6b80;font-weight:700}
 .qbar b{font-size:.95rem;color:#061b39;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 .qbar .btn{flex:0 0 auto;white-space:nowrap}
}
@media (prefers-reduced-motion:reduce){.qbar,.qbar.on{transition:none}}
</style>"""
QUOTE_JS = """<script>
(function(){
 var bar=document.getElementById('qbar'),stage=document.getElementById('stage'),info=document.getElementById('stInfo');
 if(!bar||!stage||!info)return;
 var mq=window.matchMedia('(max-width:900px)'),btn=bar.querySelector('button'),nm=bar.querySelector('b'),tick=0;
 function name(){var b=info.querySelector('.brand'),h=info.querySelector('h3');nm.textContent=((b?b.textContent+' ':'')+(h?h.textContent:'')).trim();}
 function upd(){tick=0;var H=window.innerHeight,r=stage.getBoundingClientRect(),a=info.querySelector('.car-actions'),ar=a?a.getBoundingClientRect():null;
  var on=mq.matches&&r.bottom>60&&r.top<H-80&&!!ar&&ar.top>H-70;
  if(on!==bar.classList.contains('on')){bar.classList.toggle('on',on);document.documentElement.classList.toggle('qb-on',on);bar.setAttribute('aria-hidden',on?'false':'true');btn.tabIndex=on?0:-1;}}
 function q(){if(!tick){tick=1;requestAnimationFrame(upd);}}
 btn.addEventListener('click',function(){var c=info.querySelector('.choose');if(c)c.click();});
 if('MutationObserver' in window)new MutationObserver(function(){name();q();}).observe(info,{childList:true});
 window.addEventListener('scroll',q,{passive:true});window.addEventListener('resize',q);
 name();upd();
})();
</script>"""


def add_quote_help(h):
    """Three short perks by the quote buttons, the buttons right under the car name on phones, and a quote bar
    that follows the visitor on phones while the buttons are still below the screen."""
    n = h.count('<div class="si-c"><div class="car-actions">') + h.count('<div class=\\"si-c\\"><div class=\\"car-actions\\">')
    if not n:
        return h
    h = h.replace('<div class="si-c"><div class="car-actions">', '<div class="si-c">' + PERKS + '<div class="car-actions">')
    h = h.replace('<div class=\\"si-c\\"><div class=\\"car-actions\\">', '<div class=\\"si-c\\">' + PERKS.replace('"', '\\"') + '<div class=\\"car-actions\\">')
    # why there is no fixed price, right under "Price on request"
    why = "Price varies with the season and the number of rental days"
    h = h.replace('<div class="price ask">Price on request</div>', '<div class="price ask">Price on request<small class="price-why">' + why + '</small></div>')
    h = h.replace('<div class=\\"price ask\\">Price on request<\\/div>', '<div class=\\"price ask\\">Price on request<small class=\\"price-why\\">' + why + '<\\/small><\\/div>')
    h = h.replace("</head>", QUOTE_CSS + "</head>", 1)
    h = h.replace("</body>", QBAR + QUOTE_JS + "\n</body>", 1)
    return h
