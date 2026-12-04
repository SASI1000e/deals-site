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

    # WhatsApp messages say where the customer came from, so MY WAY can count enquiries from this site
    h = h.replace("Hi%20MY%20WAY%21", "Hi%20MY%20WAY%21%20%28via%20Rhodes%20Travellers%29")
    h = h.replace("Hi MY WAY! I would like", "Hi MY WAY! (via Rhodes Travellers) I would like")

    # Rhodes Travellers site header on top (same as every other page), MY WAY header sticks under it
    h = h.replace("</head>", RT_HEAD + "</head>", 1)
    h = h.replace('<header class="top">', RT_BAR + '<header class="top">', 1)
    h = h.replace("</footer>", "</footer>\n" + RT_FOOT, 1)
    h = h.replace("</body>", BEACON + "\n</body>", 1)
    # Load the Rhodes Travellers AI guide on the MY WAY landing page too.
    # The relative path is adjusted by localize() for the Hebrew/German copies.
    h = h.replace("</head>", '<script src="../a11y.js?v=6" defer></script>\n</head>', 1)

    langs = [l for l in CAR_LANGS if os.path.exists(os.path.join(templates_dir, "myway_i18n", l + ".json"))]
    alts = '<link rel="alternate" hreflang="en" href="%s">\n' % url + "".join(
        '<link rel="alternate" hreflang="%s" href="%s/%s/car-rental/">\n' % (l, site.rstrip("/"), l) for l in langs) + \
        '<link rel="alternate" hreflang="x-default" href="%s">\n' % url
    out = os.path.join(site_dir, "car-rental")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
        f.write(h.replace("</head>", alts + "</head>", 1) if langs else h)
    urls = [url]
    for l in langs:
        tr = json.load(open(os.path.join(templates_dir, "myway_i18n", l + ".json"), encoding="utf-8"))
        lurl = "%s/%s/car-rental/" % (site.rstrip("/"), l)
        hl = localize(h, l, tr, url, lurl).replace("</head>", alts + "</head>", 1)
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

