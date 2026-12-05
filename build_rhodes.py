#!/usr/bin/env python3
"""
Builds the Rhodes guide as one ready-made HTML page per language, so Google, Bing
and AI assistants can read the full content without running JavaScript.

  templates/rhodes.html  +  site/i18n/*.json
      -> site/index.html                   (English, the site's home page)
      -> site/<lang>/index.html            (14 more languages)
      -> site/guides/...                   (English articles)
      -> site/rhodes/...                   (redirects from the old /rhodes/ addresses)
      -> site/sitemap.xml, site/robots.txt, site/llms.txt

The site address comes from config.json ("site_url"), so moving to your own domain
means changing one line there.
"""
import html, json, os, re, shutil
import rhodes_articles as RA
import rhodes_legal as RL
import rhodes_cars as RC
import rhodes_partner as RP
import rhodes_flights as RF
import rhodes_fly as RY
import rhodes_places as RPL
from urllib.parse import urlencode, quote

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.join(ROOT_DIR, "site")
RH_DIR = SITE_DIR  # the Rhodes guide is the site root
I18N = os.path.join(SITE_DIR, "i18n")

LANGS = [("en", "English"), ("de", "Deutsch"), ("fr", "Français"), ("it", "Italiano"), ("es", "Español"),
         ("nl", "Nederlands"), ("sv", "Svenska"), ("no", "Norsk"), ("da", "Dansk"), ("fi", "Suomi"),
         ("pl", "Polski"), ("cs", "Čeština"), ("hu", "Magyar"), ("el", "Ελληνικά"), ("he", "עברית")]
OG_LOCALE = {"en": "en_GB", "de": "de_DE", "fr": "fr_FR", "it": "it_IT", "es": "es_ES", "nl": "nl_NL", "sv": "sv_SE",
             "no": "nb_NO", "da": "da_DK", "fi": "fi_FI", "pl": "pl_PL", "cs": "cs_CZ", "hu": "hu_HU", "el": "el_GR", "he": "he_IL"}
HREFLANG = {"no": "nb"}
GROUP_URL = "https://www.facebook.com/groups/691281086357454"

# ---- partner links (same rules as the page's JavaScript) ----
MARKER = "312658"
EXPEDIA = ("489655", "8645", "594")
WELCOME = ("608671", "8919", "627")
KIWITAXI = ("608671", "647", "1")
AIRALO = ("608671", "8310", "541")
GYG_LOC = {"de": "de-de", "fr": "fr-fr", "it": "it-it", "es": "es-es", "nl": "nl-nl", "sv": "sv-se", "no": "no-no",
           "da": "da-dk", "fi": "fi-fi", "pl": "pl-pl", "cs": "cs-cz", "hu": "hu-hu", "el": "el-gr", "he": "he-il"}
EXP_DOM = {"de": "www.expedia.de", "fr": "www.expedia.fr", "it": "www.expedia.it", "es": "www.expedia.es", "nl": "www.expedia.nl",
           "sv": "www.expedia.se", "no": "www.expedia.no", "da": "www.expedia.dk", "fi": "www.expedia.fi"}

TOURS = [("aqbay.jpg", "Rhodes boat trip to Lindos", True), ("symi.jpg", "Symi day trip from Rhodes", False),
         ("knights.jpg", "Rhodes Old Town walking tour", False), ("mandraki.jpg", "Rhodes sunset cruise", False),
         ("acropolis.jpg", "Lindos Acropolis tour", False), ("prasonisi.jpg", "Rhodes jeep safari", False),
         ("petaloudes.jpg", "Rhodes Valley of the Butterflies", False), ("kallithea.jpg", "Rhodes scuba diving", False),
         (None, "Marmaris day trip from Rhodes", False)]
DAYQ = ["Rhodes Old Town walking tour", "Rhodes boat trip to Lindos", "Symi day trip from Rhodes"]
AREA_DEST = ["Rhodes Town, Rhodes, Greece", "Faliraki, Rhodes, Greece", "Lindos, Rhodes, Greece", "Ixia, Rhodes, Greece",
             "Kolymbia, Rhodes, Greece", "Pefkos, Rhodes, Greece", "Kallithea, Rhodes, Greece"]


def esc(s):
    return html.escape(str(s), quote=True)


def tp(prog, url, sub):
    trs, p, c = prog
    return "https://tp.media/r?" + urlencode({"campaign_id": c, "marker": MARKER, "p": p, "sub_id": sub, "trs": trs, "u": url})


def links_for(lang):
    sub = "rhodes-page" + ("" if lang == "en" else "-" + lang)
    loc = GYG_LOC.get(lang)
    gyg = lambda q: "https://www.getyourguide.com/" + (loc + "/" if loc else "") + "s/?" + urlencode({"q": q, "partner_id": "UFE9XFV", "cmp": sub})
    dom = EXP_DOM.get(lang, "www.expedia.com")
    hotel = lambda d: tp(EXPEDIA, "https://%s/Hotel-Search?%s" % (dom, urlencode({"destination": d, "adults": "2"})), sub)
    welcome = "https://www.welcomepickups.com/" + ({"fr": "fr/", "de": "de/", "it": "it/", "es": "es/", "el": "el/", "pl": "pl/", "sv": "sv/"}.get(lang, ""))
    kiwitaxi = "https://kiwitaxi.com/" + {"de": "de", "fr": "fr", "it": "it", "es": "es", "pl": "pl", "nl": "nl", "hu": "hu"}.get(lang, "en")
    airalo = "https://www.airalo.com/" + ("" if lang == "en" else ("nb" if lang == "no" else lang) + "/") + "greece-esim"
    services = [tp(WELCOME, welcome, sub), tp(KIWITAXI, kiwitaxi, sub), tp(AIRALO, airalo, sub)]
    return gyg, hotel, services


def page_url(site, lang):
    return site + "/" + ("" if lang == "en" else lang + "/")


def add_missing_language_pickers(site_dir, template, labels):
    """Group published pages by route, and link only translations present in the build."""
    from pathlib import Path

    root = Path(site_dir)
    names = dict(LANGS)
    routes = {}
    for file in root.rglob("*.html"):
        relative = file.relative_to(root)
        if relative.parts[0] == "rhodes":
            continue
        page = file.read_text(encoding="utf-8")
        language = re.search(r'<html\b[^>]*\blang=["\']([\w-]+)', page, re.I)
        if not language or re.search(r'<meta\b[^>]*http-equiv=["\']refresh', page, re.I):
            continue
        lang = language[1].lower().split("-")[0]
        if lang not in names:
            continue
        parts = relative.parts
        route = parts[1:] if parts[0] == lang else parts
        routes.setdefault(route, {})[lang] = file

    control = re.search(r'<label class="lang">.*?</label>', template, re.S).group()
    count = 0
    for translations in routes.values():
        for lang, file in translations.items():
            page = file.read_text(encoding="utf-8")
            header = re.search(r'<header\b[^>]*>.*?</header>', page, re.I | re.S)
            if header and re.search(r'<(?:label|details)\b[^>]*class=["\']lang["\']|<select\b[^>]*id=["\'](?:lang|language)["\']', header[0]):
                continue
            options = []
            for code, name in LANGS:
                if code in translations:
                    dest = translations[code].relative_to(root).as_posix()
                    url = "/" + dest.removesuffix("index.html") if dest.split("/")[-1] == "index.html" else "/" + dest
                    options.append('<option value="%s" lang="%s"%s>%s</option>' % (
                        esc(url), code, " selected" if lang == code else "", esc(name)))
            picker = control.replace('lang-label', 'page-lang-label').replace('>Language<', '>%s<' % esc(labels[lang]))
            picker = picker.replace('id="lang"', 'onchange="location.assign(this.value)"' if len(options) > 1 else "disabled")
            picker = picker.replace('</select>', ''.join(options) + '</select>')
            if header and re.search(r'<a class="(?:rt-)?fb"', header[0]):
                pos = header.start() + re.search(r'<a class="(?:rt-)?fb"', header[0]).start()
            elif header:
                pos = header.end() - len('</header>')
            else:
                body = re.search(r'<body\b[^>]*>', page, re.I)
                if not body:
                    continue
                pos = body.end()
            page = page[:pos] + picker + page[pos:]
            if not header or 'class="bar"' not in header[0].split(">", 1)[0]:
                page = page.replace('</head>', '<style>.lang{display:inline-flex;align-items:center;gap:5px;flex:none}.lang select{font:inherit;max-width:9em;border-radius:1em;padding:4px 8px}.lang .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}</style></head>', 1)
            file.write_text(page, encoding="utf-8")
            count += 1
    print("Added language pickers to %d pages" % count)


def build():
    cfg = json.load(open(os.path.join(ROOT_DIR, "config.json"), encoding="utf-8"))
    site = cfg.get("site_url", "https://sasi1000e.github.io/deals-site").rstrip("/")
    tpl = open(os.path.join(ROOT_DIR, "templates", "rhodes.html"), encoding="utf-8").read()
    en = json.load(open(os.path.join(I18N, "en.json"), encoding="utf-8"))
    articles = RA.load_articles(os.path.join(ROOT_DIR, "templates", "articles"))
    FIRST = ["rhodes-airport-car-rental", "rhodes-all-inclusive-hotels", "rhodes-luxury-hotels", "rhodes-adults-only-hotels", "rhodes-hotels-with-water-parks", "driving-and-parking-in-rhodes", "rhodes-boat-trips", "rhodes-private-boat-hire", "where-to-stay-in-rhodes", "rhodes-scenic-drives"]
    articles.sort(key=lambda x: FIRST.index(x["slug"]) if x["slug"] in FIRST else len(FIRST))
    # translated guides (templates/articles/<lang>/<same slug>.md), in the same order as the English ones
    order = [a["slug"] for a in articles]
    articles_loc = {}
    for l in RA.LOC:
        if "car" not in RA.LOC[l]:   # guide labels for this language not ready yet (templates/articles/<lang>/guide_ui.json)
            continue
        lst = [a for a in RA.load_articles(os.path.join(ROOT_DIR, "templates", "articles", l)) if a["slug"] in order]
        if lst:
            articles_loc[l] = sorted(lst, key=lambda x: order.index(x["slug"]))
    RA.CAR_LANGS.clear()
    RA.CAR_LANGS.update(l for l in RC.CAR_LANGS if os.path.exists(os.path.join(ROOT_DIR, "templates", "myway_i18n", l + ".json")))
    RA.LANG_SLUGS.clear()
    RA.LANG_SLUGS.update({l: {a["slug"] for a in v} for l, v in articles_loc.items()})
    css = re.search(r"<style>(.*?)</style>", tpl, re.S).group(1)

    alternates = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (HREFLANG.get(c, c), page_url(site, c)) for c, _ in LANGS)
    alternates += '\n<link rel="alternate" hreflang="x-default" href="%s">' % page_url(site, "en")

    language_labels = {}
    for lang, _ in LANGS:
        T = json.load(open(os.path.join(I18N, lang + ".json"), encoding="utf-8")) if lang != "en" else en
        def get(key):
            v = T.get(key)
            return v if v not in (None, "") else en[key]
        st = lambda k: T["static"].get(k) or en["static"][k]
        root = "" if lang == "en" else "../"
        url = page_url(site, lang)
        gyg, hotel, services = links_for(lang)
        h = tpl

        # <html>, title, meta
        h = h.replace('<html lang="en" dir="ltr">', '<html lang="%s" dir="%s" data-root="%s">' % (lang, "rtl" if lang == "he" else "ltr", root), 1)
        title, desc = get("meta_title"), get("meta_desc")
        h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % esc(title), h, count=1)
        h = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % esc(desc), h, count=1)
        h = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % esc(title), h, count=1)
        h = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % esc(desc), h, count=1)
        h = h.replace("https://sasi1000e.github.io/deals-site/rhodes/img/", site + "/img/")

        # static text, alt text, aria labels
        h = re.sub(r'(<(\w+)\b[^>]*\sdata-i18n="(\w+)"[^>]*>)([^<]*)(</\2>)',
                   lambda m: m.group(1) + esc(st(m.group(3))) + m.group(5), h)
        h = re.sub(r'(<(\w+)\b[^>]*\sdata-k="(\w+)"[^>]*>)([^<]*)(</\2>)', lambda m: m.group(1) + esc(get(m.group(3))) + m.group(5), h)
        h = re.sub(r'alt="[^"]*" data-i18n-alt="(\w+)"', lambda m: 'alt="%s" data-i18n-alt="%s"' % (esc(st(m.group(1))), m.group(1)), h)
        h = re.sub(r'aria-label="[^"]*" data-i18n-aria="(\w+)"', lambda m: 'aria-label="%s" data-i18n-aria="%s"' % (esc(st(m.group(1))), m.group(1)), h)
        language_labels[lang] = get("lang_label")
        h = h.replace('<span class="sr" id="lang-label">Language</span>', '<span class="sr" id="lang-label">%s</span>' % esc(get("lang_label")))

        if lang == "he":
            h = h.replace('href="{ROOT}accessibility/">Accessibility</a>', 'href="accessibility/">הצהרת נגישות</a>', 1)
        h = h.replace("{ROOT}", root).replace("{TOUR_LANG}", lang)
        # asset paths for language sub-folders
        if root:
            h = re.sub(r'((?:srcset|imagesrcset)="[^"]*")', lambda m: re.sub(r'(?<![./\w])img/', '../img/', m.group(1)), h)
            h = h.replace('src="img/', 'src="../img/').replace('href="img/', 'href="../img/').replace('href="fonts/', 'href="../fonts/')

        h = add_beach_trip_planner(h, lang, root, order)

        # GetYourGuide links in the HTML itself (crawlers and no-JS visitors see the real destination)
        h = re.sub(r'data-gyg="([^"]+)" href="#"', lambda m: 'data-gyg="%s" href="%s" target="_blank" rel="sponsored noopener"' % (m.group(1), esc(gyg(html.unescape(m.group(1))))), h)

        # pre-rendered sections (the script re-draws them with live data)
        tours_html = []
        for i, (img, q, feature) in enumerate(TOURS):
            t = get("tours")[i]
            cls = "tour" + (" feature" if feature else "") + ("" if img else " text")
            ph = '<div class="ph">%s</div>' % ('<img src="%simg/%s" alt="%s" loading="lazy">' % (root, img, esc(get("tour_alts")[i])) if img else "")
            tours_html.append('<a class="%s" href="%s" target="_blank" rel="sponsored noopener">%s<h3>%s</h3><p>%s</p><div class="meta"><span>%s</span></div><span class="go">%s</span></a>'
                              % (cls, esc(gyg(q)), ph, esc(t["t"]), esc(t["d"]), esc(t["time"]), esc(get("see_tours_prices"))))
        h = h.replace('<div class="tours" id="tours"></div>', '<div class="tours" id="tours">%s</div>' % "".join(tours_html))
        areas_html = "".join('<a class="area" data-dest="%s" href="%s" target="_blank" rel="sponsored noopener"><h3>%s</h3><span class="go">%s</span><p>%s</p><span class="fit">%s</span></a>'
                             % (esc(d), esc(hotel(d)), esc(a["n"]), esc(get("see_hotels")), esc(a["d"]), esc(a["fit"])) for d, a in zip(AREA_DEST, get("areas")))
        h = h.replace('<div class="areas" id="areas"></div>', '<div class="areas" id="areas">%s</div>' % areas_html)
        days_html = "".join('<li class="day"><span class="n">%s</span><div><h3>%s</h3><p>%s</p><a href="%s" target="_blank" rel="sponsored noopener">%s</a></div></li>'
                            % (esc(get("day_n").replace("{n}", str(i + 1))), esc(d["t"]), esc(d["d"]), esc(gyg(DAYQ[i])), esc(d["cta"])) for i, d in enumerate(get("days")[:3]))
        h = h.replace('<ol class="days" id="days"></ol>', '<ol class="days" id="days">%s</ol>' % days_html)
        serv_html = "".join('<a class="service" href="%s" target="_blank" rel="sponsored noopener"><small>%s</small><h3>%s</h3><p>%s</p><span class="go">%s</span></a>'
                            % (esc(u), esc(s["kind"]), esc(s["name"]), esc(s["d"]), esc(s["go"])) for u, s in zip(services, get("services")))
        h = h.replace('<div class="arrive" id="services"></div>', '<div class="arrive" id="services">%s</div>' % serv_html)
        faq_html = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(f["q"]), esc(f["a"])) for f in get("faq"))
        h = h.replace('<div class="faq" id="faq-list"></div>', '<div class="faq" id="faq-list">%s</div>' % faq_html)

        # partner places (labelled "Partner"; own pages in en/he/de, others link to the English page)
        pl_prefix = ("" if lang in RPL.UI and lang != "en" else root) + "places/" if lang in RPL.UI else root + "places/"
        pl_cards = "".join(
            '<a class="pl-card" href="%s%s/" rel="sponsored"><img src="%simg/places/%s-1.webp" alt="" loading="lazy" width="800" height="600"><span class="pl-c"><span class="pl-tag">%s</span><b>%s</b><small>%s · %s</small><small><bdi dir="ltr">%s</bdi></small></span></a>'
            % (pl_prefix, pl["slug"], root, pl["slug"], esc(get("pl_partner")), esc(pl["name"]), esc(get({"restaurant": "pl_rest", "bar": "pl_bar", "beach": "pl_beach", "multi": "pl_multi", "asian": "pl_asian"}[pl["kind"]])), esc(RPL.AREA[pl["area"]].get(lang, RPL.AREA[pl["area"]]["en"])),
               esc(pl["hours"].replace("-", "–"))) for pl in RPL.PLACES)
        car = RPL.CAR.get(lang, RPL.CAR["en"])   # MY WAY Rent a Car: opens our car-rental page (WhatsApp booking, no prices)
        pl_cards += ('<a class="pl-card" href="%scar-rental/" rel="sponsored"><img src="%simg/places/myway-1-s.webp" alt="" loading="lazy" width="640" height="480"><span class="pl-c"><span class="pl-tag">%s</span><b>MY WAY Rent a Car</b><small>%s · %s</small><small>%s</small></span></a>'
                     % ("" if lang == "en" or lang in RA.CAR_LANGS else root, root, esc(get("pl_partner")), esc(car[0]), esc(car[1]), esc(car[2].split(" · ")[0])))
        h = h.replace("  <!-- PARTNERS -->", '  <section class="section wrap" id="partners">\n    <div class="section-head"><div><h2>%s</h2><p>%s</p></div><a class="btn btn-line" href="places/">%s →</a></div>\n    <div class="pl-cards">%s</div>\n    %s\n  </section>'
                      % (esc(get("pl_title")), esc(get("pl_sub")), esc(RPL.ex(lang, "sec", "more")), pl_cards, RPL.biz_cta(lang, root).replace('class="pl-biz"', 'class="pl-biz pl-biz-home"')), 1)
        h = h.replace('<a href="places/" data-places-nav="1">Recommended</a>', '<a href="places/">%s</a>' % esc(RPL.ex(lang, "nav")), 1)

        # guides section + nav link
        if articles:
            sec = ('  <section class="section wrap" id="guides">\n    <div class="section-head"><div><h2>%s</h2><p>%s</p></div></div>\n    %s\n  </section>'
                   % (esc(get("guides_title")), esc(get("guides_sub")),
                      RA.guide_cards(articles_loc[lang], "guides/", root) if lang in articles_loc else RA.guide_cards(articles, root + "guides/", root)))
            h = h.replace("  <!-- GUIDES -->", sec + "\n<style>" + RA.ARTICLE_CSS + "</style>", 1)
            h = h.replace('<a href="guides/" data-guides-nav="1">Guides</a>', '<a href="%sguides/">%s</a>' % ("" if lang in articles_loc else root, esc(get("guides_nav"))), 1)
            if lang in RA.CAR_LANGS:   # and at its own car rental page
                h = h.replace('href="../car-rental/"', 'href="car-rental/"')
            if lang in articles_loc:   # point this language's home page at its own translated guides
                for slug in RA.LANG_SLUGS[lang]:
                    h = h.replace('href="../guides/%s/"' % slug, 'href="guides/%s/"' % slug)
                h = h.replace('href="../guides/"', 'href="guides/"')
        else:
            h = h.replace('<a href="guides/" data-guides-nav="1">Guides</a>', "", 1)

        # language links in the footer (crawlable, and useful for people)
        lang_links = " · ".join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (
            esc(root + ("" if c == "en" else c + "/")) or "./", HREFLANG.get(c, c), c, ' aria-current="true"' if c == lang else "", esc(n)) for c, n in LANGS)
        h = h.replace('    <p class="credits" id="credits"></p>', '    <p class="langs">%s</p>\n    <p class="credits" id="credits"></p>' % lang_links)

        # structured data
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": lang,
             "isPartOf": {"@type": "WebSite", "name": "Rhodes Travellers", "url": page_url(site, "en")},
             "primaryImageOfPage": site + "/img/hero-lindos-1600.jpg",
             "publisher": {"@type": "Organization", "name": "Rhodes Travellers", "url": page_url(site, "en"),
                           "logo": site + "/img/apple-touch-icon.png", "sameAs": [GROUP_URL]},
             "about": {"@type": "TouristDestination", "name": "Rhodes", "alternateName": ["Rodos", "Ρόδος"],
                       "geo": {"@type": "GeoCoordinates", "latitude": 36.17, "longitude": 27.92},
                       "containedInPlace": {"@type": "Country", "name": "Greece"},
                       "touristType": ["Beach holidays", "Culture and history", "Families", "Couples"]}},
            {"@type": "ItemList", "name": st("s030"), "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": t["t"], "description": t["d"]} for i, t in enumerate(get("tours"))]},
            {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
                {"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in get("faq")]}]}
        head_extra = ('<link rel="canonical" href="%s">\n%s\n<meta property="og:url" content="%s">\n<meta property="og:locale" content="%s">\n'
                      '<script type="application/ld+json">%s</script>\n' % (url, alternates, url, OG_LOCALE[lang],
                                                                          json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")))
        h = h.replace("</head>", head_extra + "</head>", 1)

        out_dir = RH_DIR if lang == "en" else os.path.join(RH_DIR, lang)
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(h)

    guide_urls = RA.build_articles(articles, css, site, RH_DIR) if articles else []
    for l, lst in articles_loc.items():
        guide_urls += RA.build_articles_loc(l, lst, css, site, RH_DIR)
    tour_path = os.path.join(RH_DIR, "guides", "rhodes-immersive-360", "index.html")
    with open(tour_path, encoding="utf-8") as fh:
        tour = fh.read()
    # Remove the disabled language picker generated before the tour's own picker was recognized.
    tour = re.sub(r'<label class="lang"><span class="sr" id="page-lang-label">.*?</label>(?=</header>)',
                  "", tour, count=1, flags=re.S)
    # Open stop 3 facing the mosque and derive the street-map pin from this panorama.
    tour = tour.replace(
        'https://www.google.com/maps/embed?pb=!4v1796318597338!6m8!1m7!'
        '1sCAoSF0NJSE0wb2dLRUlDQWdJRFo4YnF1a3dF!2m2!1d36.44424197643546!'
        '2d28.22476123129946!3f0!4f0!5f0", "x": 30, "y": 56',
        'https://www.google.com/maps/embed?pb=!4v1796418022952!6m8!1m7!'
        '1sCAoSHENJQUJJaEFEeWNLejZoTFNPbWY4REpVQUJmbXA.!2m2!1d36.44402277685182!'
        '2d28.22426649198691!3f38.24936721055235!4f15!5f0.4", "x": 25, "y": 59',
        1,
    )
    tour = add_mandraki_gallery(tour)
    tour = add_nikos_english_narration(tour)
    if 'id="tour-mobile-layout"' not in tour:
        tour = tour.replace("</head>", TOUR_MOBILE_LAYOUT + "</head>", 1)
    with open(tour_path, "w", encoding="utf-8") as fh:
        fh.write(tour)
    guide_urls.append(site + "/guides/rhodes-immersive-360/")
    guide_urls += RL.build_legal(css, site, SITE_DIR)
    guide_urls += RC.build_cars(css, site, SITE_DIR, os.path.join(ROOT_DIR, "templates"))
    guide_urls += RP.build_partner(css, site, SITE_DIR)
    guide_urls += RF.build_flights(css, site, SITE_DIR, os.path.join(ROOT_DIR, "cache"))
    guide_urls += RY.build_fly(css, site, SITE_DIR, os.path.join(ROOT_DIR, "cache"))
    guide_urls += RPL.build_places(css, site, SITE_DIR)
    # flight cards for the home page search (loaded only when the visitor presses Search)
    _today = os.path.join(ROOT_DIR, "cache", "rhodes_today.json")   # "Rhodes today" block on the home page
    if os.path.exists(_today):
        shutil.copyfile(_today, os.path.join(SITE_DIR, "rhodes-today.json"))
    _opt = os.path.join(ROOT_DIR, "cache", "rhodes_options.json")
    if os.path.exists(_opt):
        shutil.copyfile(_opt, os.path.join(SITE_DIR, "rhodes-flights.json"))

    # old /rhodes/... addresses -> new ones (keeps ?g=... group links working)
    def redirect(path, target_rel):
        d = os.path.join(SITE_DIR, "rhodes", path)
        up = "../" * (1 + (len(path.split("/")) if path else 0))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write('<!doctype html><html><head><meta charset="utf-8"><title>Rhodes Travellers</title>'
                     '<link rel="canonical" href="%s/%s"><meta name="robots" content="noindex">'
                     '<meta http-equiv="refresh" content="0; url=%s">'
                     '<script>location.replace("%s" + location.search + location.hash)</script></head>'
                     '<body><a href="%s">Rhodes Travellers</a></body></html>' % (site, target_rel.lstrip("./"), up + target_rel,
                                                                                 up + target_rel, up + target_rel))
    redirect("", "")
    for c, _ in LANGS[1:]:
        redirect(c, c + "/")
    redirect("guides", "guides/")
    for a in articles:
        redirect("guides/" + a["slug"], "guides/" + a["slug"] + "/")

    # sitemap with language alternates
    urls = []
    alt = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (HREFLANG.get(c, c), page_url(site, c)) for c, _ in LANGS)
    for c, _ in LANGS:
        urls.append("  <url>\n    <loc>%s</loc>%s\n    <changefreq>weekly</changefreq>\n  </url>" % (page_url(site, c), alt))
    urls += ["  <url>\n    <loc>%s</loc>\n    <changefreq>monthly</changefreq>\n  </url>" % u for u in guide_urls]
    urls.append("  <url>\n    <loc>%s/deals/</loc>\n    <changefreq>hourly</changefreq>\n  </url>" % site)
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                 'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n' % "\n".join(urls))

    # robots.txt (takes effect once the site sits at the root of its own domain)
    with open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % site)

    # llms.txt: a plain summary for AI assistants
    L = ["# Rhodes Travellers: trip planner for Rhodes, Greece", "",
         "> " + en["meta_desc"] + " Made by the Rhodes Travellers community on Facebook (127,000+ members). Free to use; some booking links are affiliate links.", "",
         "## Pages", ""]
    L += ["- [%s (%s)](%s)" % (json.load(open(os.path.join(I18N, c + ".json"), encoding="utf-8"))["meta_title"], n, page_url(site, c)) for c, n in LANGS]
    L += ["- [Cheap direct flights from Tel Aviv (Hebrew)](%s/deals/)" % site, "", "## What the guide covers", ""]
    L += ["- When to go: month-by-month weather, sea temperature and which trips run.",
          "- Flights to Rhodes from 38 cities in the UK, Europe, Israel and the US.",
          "- Things to do: " + "; ".join(t["t"] for t in en["tours"]) + ".",
          "- Island guide with an interactive map: " + "; ".join(p["n"] for p in en["places"].values()) + ".",
          "- Itineraries for 3, 5 and 7 days.",
          "- Where to stay: " + "; ".join("%s (%s)" % (a["n"], a["fit"].split(": ", 1)[-1]) for a in en["areas"]) + ".",
          "- Airport transfers and eSIM for Greece.", "", "## FAQ", ""]
    L += ["- **%s** %s" % (f["q"], f["a"]) for f in en["faq"]]
    if articles:
        L += ["", "## Guides (English)", ""] + ["- [%s](%s): %s" % (a["title"], site + "/guides/" + a["slug"] + "/", a["description"]) for a in articles]
    L += ["", "## Community and contact", "", "- [Rhodes Travellers on Facebook](%s)" % GROUP_URL, "- Advertising and business partnerships: info@rhodestravelers.com", ""]
    with open(os.path.join(SITE_DIR, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    add_missing_language_pickers(SITE_DIR, tpl, language_labels)
    import rhodes_img
    rhodes_img.optimize(SITE_DIR)
    ga = add_google_analytics(SITE_DIR, cfg.get("ga_measurement_id", ""))
    print("Google Analytics tag added to %d pages" % ga)
    print("Rhodes pages built: %d languages, sitemap.xml, robots.txt, llms.txt (%s)" % (len(LANGS), site))


def add_google_analytics(site_dir, ga_id):
    """Puts the Google Analytics tag right after <head> on every page of the site.
    Skips the old /rhodes/ redirect pages so a visit is not counted twice."""
    if not ga_id:
        return 0
    tag = ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>'
           '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}'
           "gtag('js',new Date());gtag('config','%s');</script>" % (ga_id, ga_id))
    n = 0
    skip = os.path.join(site_dir, "rhodes") + os.sep
    for root, _, files in os.walk(site_dir):
        if (root + os.sep).startswith(skip):
            continue
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            with open(p, encoding="utf-8") as fh:
                h = fh.read()
            if "googletagmanager.com/gtag/js" in h:
                continue
            h2, k = re.subn(r"(<head\b[^>]*>)", lambda m: m.group(1) + tag, h, count=1, flags=re.I)
            if k:
                with open(p, "w", encoding="utf-8") as fh:
                    fh.write(h2)
                n += 1
    return n


def add_mandraki_gallery(tour):
    """Add two licensed photo angles to the existing harbor scene."""
    if 'id="harbor-photo-prev"' in tour:
        return tour
    controls = """
    <style>
      #harbor-photo button{position:absolute;z-index:2;top:50%;transform:translateY(-50%);
        min-width:44px;min-height:44px;padding:.4rem;background:#071c2bea;font-size:1.4rem}
      #harbor-photo-prev{left:.55rem}
      #harbor-photo-next{right:.55rem}
    </style>
    <button id="harbor-photo-prev" type="button" aria-label="Previous photo">‹</button>
    <button id="harbor-photo-next" type="button" aria-label="Next photo">›</button>
    """
    tour = tour.replace("</figcaption></figure><iframe id=\"pano\"",
                        "</figcaption>" + controls + "</figure><iframe id=\"pano\"", 1)
    script = """
const harborFigure = byId('harbor-photo');
const harborImage = harborFigure.querySelector('img');
const harborCredit = harborFigure.querySelector('figcaption a');
const commonsFiles = 'https://commons.wikimedia.org/wiki/File:';
const commonsThumbs = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/';
const harborPhotos = [
  {src:harborImage.src, credit:harborCredit.href, author:harborCredit.textContent,
   en:'Mandraki Harbour waterfront', he:'נמל מנדרקי'},
  {src:commonsThumbs + '0/0b/Medieval_windmills_%289451874269%29.jpg/960px-Medieval_windmills_%289451874269%29.jpg',
   credit:commonsFiles + 'Medieval_windmills_%289451874269%29.jpg', author:'Jorge Láscar · CC BY 2.0',
   en:'The windmills of Mandraki', he:'טחנות הרוח של מנדרקי'},
  {src:commonsThumbs + '1/1a/FortAgiosNikolaosRhodes.jpg/960px-FortAgiosNikolaosRhodes.jpg',
   credit:commonsFiles + 'FortAgiosNikolaosRhodes.jpg', author:'Böhringer Friedrich · CC BY-SA 2.5',
   en:'Fort of Saint Nicholas', he:'מבצר ניקולאוס הקדוש'}
];
let harborPhoto = 0;
function showHarborPhoto(index) {
  harborPhoto = (index + harborPhotos.length) % harborPhotos.length;
  const photo = harborPhotos[harborPhoto];
  if (harborImage.src !== photo.src) harborImage.src = photo.src;
  harborImage.alt = lang === 'he' ? photo.he : photo.en;
  harborCredit.href = photo.credit;
  harborCredit.textContent = photo.author;
}
function labelHarborGallery() {
  const hebrew = lang === 'he';
  byId('harbor-photo-prev').setAttribute('aria-label', hebrew ? 'התמונה הקודמת' : 'Previous photo');
  byId('harbor-photo-next').setAttribute('aria-label', hebrew ? 'התמונה הבאה' : 'Next photo');
  showHarborPhoto(harborPhoto);
  return (hebrew ? 'תמונה ' : 'Photo ') + (harborPhoto + 1) + ' / ' + harborPhotos.length;
}
for (const [id, direction] of [['harbor-photo-prev', -1], ['harbor-photo-next', 1]]) {
  byId(id).onclick = () => {
    showHarborPhoto(harborPhoto + direction);
    setLabels();
  };
}
"""
    tour = tour.replace("function setLabels() {", script + "\nfunction setLabels() {", 1)
    tour = tour.replace("const harbor = stations[step].harbor;",
                        "const harbor = stations[step].harbor;\n"
                        "  const galleryStatus = labelHarborGallery();\n"
                        "  if (harbor && !audioFailed) byId('status').textContent = galleryStatus;", 1)
    tour = tour.replace("cc + ' · ' + drag;", "cc + ' · ' + (harbor ? galleryStatus : drag);", 1)
    tour = tour.replace("if (harbor) pano.removeAttribute('src');",
                        "if (harbor) {\n    showHarborPhoto(0);\n    pano.removeAttribute('src');\n  }", 1)
    return tour


def add_nikos_english_narration(tour):
    with open(os.path.join(ROOT_DIR, "templates", "nikos-tour-en.json"), encoding="utf-8") as fh:
        recordings = json.load(fh)

    def update_tracks(match):
        languages = json.loads(match[2])
        english = languages["en"]
        if len(recordings["stations"]) != len(english["captions"]):
            raise ValueError("English narration must cover every tour stop")
        english["audio"] = recordings["stations"]
        return match[1] + json.dumps(languages, ensure_ascii=False, separators=(",", ":"))

    def update_welcome(match):
        welcome = json.loads(match[1])
        welcome["en"] = "data:audio/mpeg;base64," + recordings["welcome"]
        return "const welcomeTracks = " + json.dumps(welcome, separators=(",", ":")) + ";"

    tour, tracks_updated = re.subn(r'(<script id="clips" type="application/json">)([^\n]+)(?=</script>)',
                                   update_tracks, tour, count=1)
    tour, welcome_updated = re.subn(r'const welcomeTracks = ({[^\n]+});', update_welcome, tour, count=1)
    if not tracks_updated or not welcome_updated:
        raise ValueError("English narration could not be attached to the tour")
    return tour.replace("function canNarrate() {\n", "function canNarrate() {\n  if (lang === 'en') return false;\n", 1)


TOUR_MOBILE_LAYOUT = """
<style id="tour-mobile-layout">
@media (max-width: 650px), (max-height: 520px) and (pointer: coarse) {
  #tour{height:auto;min-height:100dvh;overflow:visible;grid-template-rows:auto minmax(52dvh,1fr) auto}
  #tour:fullscreen{overflow:auto;max-height:100dvh}
  #tour > header,#tour > footer {
    padding-inline:max(.65rem,env(safe-area-inset-left),env(safe-area-inset-right));
  }
  #tour > header{display:grid;gap:.35rem;padding-top:max(.45rem,env(safe-area-inset-top))}
  #tour .brand small{font-size:.62rem}
  #tour .brand strong{font-size:clamp(1.1rem,5vw,1.4rem);margin-top:.12rem}
  #tour > header .controls{
    display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr) minmax(0,1fr) repeat(3,auto);
    gap:.25rem;width:100%
  }
  #tour > header .controls > *{min-height:44px;min-width:0;padding:.3rem;text-align:center;font-size:.75rem}
  #tour > header .controls > select{text-overflow:ellipsis}
  #cc,#mapToggle,#full{min-inline-size:36px}
  #intro h2{font-size:clamp(1.85rem,9vw,3rem);margin:.35rem 0 .65rem}
  #intro > div{padding-bottom:1.5rem}
  #intro button{min-height:44px}
  #tour > footer{
    grid-template-columns:minmax(0,1fr) auto;gap:.35rem .55rem;
    padding-bottom:max(.5rem,env(safe-area-inset-bottom))
  }
  #tour > footer h1{font-size:clamp(1rem,4.5vw,1.32rem);line-height:1.15}
  #tour > footer .controls{grid-column:2;grid-row:1;justify-content:end;max-width:44vw}
  #prev,#next,#route button{min-height:44px}
  #prev,#next{padding:.25rem .42rem;max-width:21vw;overflow-wrap:anywhere}
  #route{grid-column:1/-1;grid-row:2;min-width:0;gap:.4rem;overscroll-behavior-x:contain}
  #route button{font-size:.78rem;padding-inline:.65rem}
  #transport{grid-column:1/-1;grid-row:3;gap:.5rem}
  #seek{flex:1;width:auto;min-width:0;min-height:24px;margin:0}
  #offers{grid-column:1/-1;grid-row:4;justify-content:space-between;gap:.25rem .5rem}
  #offers > div{flex:1 1 7rem}
  #offers strong{font-size:.76rem}
  #activity{max-width:64%;line-height:1.2;min-height:36px;display:inline-flex;align-items:center}
  #narrator{bottom:1.3rem;padding:.35rem .55rem;gap:.15rem .4rem;max-width:none;
    grid-template-columns:32px minmax(0,1fr) auto;align-items:center}
  #narrator .captain-photo{width:30px;height:30px;grid-row:1}
  #narrator .welcome{grid-column:3;font-size:.67rem;max-width:44vw;margin:0;min-height:34px}
  #caption{grid-column:1/-1;line-height:1.35;font-size:.78rem;max-height:5.4em;
    overflow:auto;overscroll-behavior:contain;pointer-events:auto}
  #retry{inset:auto .55rem .2rem auto;min-width:36px;min-height:36px}
  #map{top:.45rem;width:min(285px,calc(100% - 1rem));z-index:4}
  #harbor-photo figcaption{max-width:calc(100% - 1rem);font-size:.7rem}
}
</style>
"""


def add_beach_trip_planner(page, lang, root, guide_slugs):
    hebrew = lang == "he"
    label_lang = "he" if hebrew else "en"
    cruise = "https://www.getyourguide.com/"
    beaches = (
        ("aqbay", "anthony-quinn-bay-beach-guide",
         cruise + "en-gb/faliraki-l121400/faliraki-boat-trip-to-anthony-quinn-the-caves-with-drinks-t390582/",
         ("Book the Faliraki snorkelling cruise", "להזמנת שיט שנורקל מפליראקי"),
         ("Start with a morning snorkel, then walk over to Ladiko.",
          "התחילו בשנורקל בבוקר והמשיכו ברגל לחוף לדיקו."), True),
        ("tsambika", "tsambika-beach-guide",
         cruise + "lindos-l46233/from-rhodes-city-full-day-boat-trip-to-lindos-t146745/",
         ("Book the Lindos cruise with swim stops", "להזמנת שיט ללינדוס עם עצירות שחייה"),
         ("Spend the morning on the sand, then head to Kolymbia for lunch.",
          "בלו את הבוקר על החול והמשיכו לארוחת צהריים בקולימביה."), True),
        ("prasonisi", "prasonisi-beach-guide",
         "https://www.kiteprasonisi.com/kitesurf-lessons-prasonisi-beginner",
         ("See beginner kitesurf lessons", "לשיעורי קייטסרף למתחילים"),
         ("Check the wind forecast, visit the sandbar and stop in Kattavia on the way back.",
          "בדקו את תחזית הרוח, בקרו בלשון החול ועצרו בקטאביה בדרך חזרה."), False),
    )
    guide_label = "למדריך החוף" if hebrew else "Read the beach guide"
    disclosure = "קישור שותפים" if hebrew else "Affiliate link"
    for image, slug, activity, labels, plans, affiliate in beaches:
        if slug not in guide_slugs:
            continue
        href = ("" if slug in RA.LANG_SLUGS.get(lang, ()) else root) + "guides/" + slug + "/"
        rel = "noopener"
        note = ""
        if affiliate:
            activity += "?" + urlencode({"partner_id": "UFE9XFV", "cmp": "beaches-home-" + lang + "-" + image})
            rel = "sponsored noopener"
            note = '<span class="beach-booking-disclosure">%s</span>' % esc(disclosure)
        actions = (
            '<div class="beach-actions" lang="%s"><p>%s</p><a href="%s">%s</a>'
            '<a class="beach-booking" href="%s" target="_blank" rel="%s">%s</a>%s</div>'
            % (label_lang, esc(plans[hebrew]), esc(href), esc(guide_label), esc(activity), rel, esc(labels[hebrew]), note)
        )
        pattern = r'(<article class="beach"><img src="(?:\.\./)?img/' + image + r'\.jpg"[^\n]*?</p>)(</div></article>)'
        page = re.sub(pattern, lambda m: m[1] + actions + m[2], page, count=1)

    if "best-beaches-in-rhodes" in guide_slugs:
        slug = "best-beaches-in-rhodes"
        prefix = "" if slug in RA.LANG_SLUGS.get(lang, ()) else root
        label = "השוו בין כל החופים ברודוס" if hebrew else "Compare more beaches in Rhodes"
        comparison = '<p class="beach-compare"><a href="%sguides/%s/" lang="%s">%s</a></p>' % (
            esc(prefix), slug, label_lang, esc(label))
        page = re.sub(r'(<section class="section wrap" id="beaches">.*?)(</section>)',
                      lambda m: m[1] + comparison + "\n  " + m[2], page, count=1, flags=re.S)

    styles = """<style>
      .beach .beach-actions{display:grid;gap:.4rem;padding:.65rem 0 0}
      .beach-actions a{min-height:44px;display:flex;align-items:center;justify-content:center;
        text-align:center;border:1px solid currentColor;border-radius:10px;padding:.45rem .65rem;
        line-height:1.25;font-size:.88rem;font-weight:650;text-decoration:none}
      .beach-actions .beach-booking{background:#0d5260;color:white;border-color:#0d5260}
      .beach-actions a:hover{text-decoration:underline}
      .beach-booking-disclosure{font-size:.73rem}
      .beach-compare{margin-block:1rem 0;font-weight:650}
    </style>"""
    return page.replace("</head>", styles + "</head>", 1)


if __name__ == "__main__":
    build()
