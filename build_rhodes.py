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
import rhodes_guide as RG
import rhodes_fly as RY
import rhodes_places as RPL
import rhodes_tours as RT
import rhodes_walk as RW
from urllib.parse import urlencode, quote

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.join(ROOT_DIR, "site")
RH_DIR = SITE_DIR  # the Rhodes guide is the site root
I18N = os.path.join(SITE_DIR, "i18n")

LANGS = [("en", "English"), ("de", "Deutsch"), ("fr", "Français"), ("it", "Italiano"), ("es", "Español"),
         ("nl", "Nederlands"), ("sv", "Svenska"), ("no", "Norsk"), ("da", "Dansk"), ("fi", "Suomi"),
         ("pl", "Polski"), ("cs", "Čeština"), ("hu", "Magyar"), ("el", "Ελληνικά"), ("he", "עברית")]
NAV_GUIDE_LABELS = {
    "en": ("Island map", "Travel guides"),
    "he": ("מפת האי", "מדריכי טיול"),
    "de": ("Inselkarte", "Reiseführer"),
    "fr": ("Carte de l’île", "Guides de voyage"),
    "it": ("Mappa dell’isola", "Guide di viaggio"),
    "es": ("Mapa de la isla", "Guías de viaje"),
    "nl": ("Kaart van het eiland", "Reisgidsen"),
    "sv": ("Ökarta", "Reseguider"),
    "no": ("Øykart", "Reiseguider"),
    "da": ("Økort", "Rejseguider"),
    "fi": ("Saaren kartta", "Matkaoppaat"),
    "pl": ("Mapa wyspy", "Przewodniki turystyczne"),
    "cs": ("Mapa ostrova", "Cestovní průvodce"),
    "hu": ("A sziget térképe", "Útikalauzok"),
    "el": ("Χάρτης του νησιού", "Ταξιδιωτικοί οδηγοί"),
}

HOTELS_LABEL = {   # short label for the menu, quick links and bottom bar (was "Where to stay"; the section heading keeps it)
    "en": "Hotels", "he": "מלונות", "el": "Ξενοδοχεία", "fr": "Hôtels", "de": "Hotels", "it": "Hotel", "es": "Hoteles", "nl": "Hotels",
    "pl": "Hotele", "cs": "Hotely", "hu": "Szállodák", "sv": "Hotell", "da": "Hoteller", "no": "Hoteller", "fi": "Hotellit"}


def relabel_hotels():
    """Set the s006 label in the deployed i18n files (the page also reads them in the browser)."""
    for f in os.listdir(I18N):
        lang = f[:-5]
        if not f.endswith(".json") or lang not in HOTELS_LABEL:
            continue
        path = os.path.join(I18N, f)
        d = json.load(open(path, encoding="utf-8"))
        if d.get("static", {}).get("s006") not in (None, HOTELS_LABEL[lang]):
            d["static"]["s006"] = HOTELS_LABEL[lang]
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(d, fh, ensure_ascii=False, indent=1)


HERO_TRUST = {   # trust line under the hero buttons
    "en": "127,000+ members in our Facebook group · Many tours with free cancellation",
    "he": "יותר מ־127,000 חברים בקבוצת הפייסבוק שלנו · הרבה סיורים עם ביטול חינם",
    "el": "Πάνω από 127.000 μέλη στην ομάδα μας στο Facebook · Πολλές εκδρομές με δωρεάν ακύρωση",
    "fr": "Plus de 127 000 membres dans notre groupe Facebook · Beaucoup d'excursions avec annulation gratuite",
    "de": "Über 127.000 Mitglieder in unserer Facebook-Gruppe · Viele Touren mit kostenloser Stornierung",
    "it": "Oltre 127.000 membri nel nostro gruppo Facebook · Molti tour con cancellazione gratuita",
    "es": "Más de 127.000 miembros en nuestro grupo de Facebook · Muchos tours con cancelación gratuita",
    "nl": "Meer dan 127.000 leden in onze Facebookgroep · Veel tours met gratis annuleren",
    "pl": "Ponad 127 000 członków w naszej grupie na Facebooku · Wiele wycieczek z bezpłatnym anulowaniem",
    "cs": "Přes 127 000 členů v naší skupině na Facebooku · Mnoho výletů se zrušením zdarma",
    "hu": "Több mint 127 000 tag a Facebook-csoportunkban · Sok túra ingyenes lemondással",
    "sv": "Över 127 000 medlemmar i vår Facebookgrupp · Många turer med gratis avbokning",
    "da": "Over 127.000 medlemmer i vores Facebookgruppe · Mange ture med gratis afbestilling",
    "no": "Over 127 000 medlemmer i Facebook-gruppen vår · Mange turer med gratis avbestilling",
    "fi": "Yli 127 000 jäsentä Facebook-ryhmässämme · Monilla retkillä ilmainen peruutus",
}
TRUST_SVG = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
             'stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/></svg>')

TOUR_HOME_LABELS = {
    "en": "Explore Rhodes in 360°",
    "he": "לגלות את רודוס ב־360°",
    "de": "Rhodos in 360° entdecken",
    "fr": "Explorer Rhodes à 360°",
    "it": "Esplora Rodi a 360°",
    "es": "Explora Rodas en 360°",
    "nl": "Verken Rhodos in 360°",
    "sv": "Utforska Rhodos i 360°",
    "no": "Utforsk Rhodos i 360°",
    "da": "Udforsk Rhodos i 360°",
    "fi": "Tutustu Rodokseen 360°",
    "pl": "Odkryj Rodos w 360°",
    "cs": "Prozkoumejte Rhodos v 360°",
    "hu": "Fedezd fel Rodoszt 360°-ban",
    "el": "Εξερευνήστε τη Ρόδο σε 360°",
}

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
ORIGINAL_TOUR_PRODUCTS = (
    'lindos-l46233/from-rhodes-city-full-day-boat-trip-to-lindos-t146745/',
    'rhodes-l409/rhodes-speedboat-trip-to-symi-with-free-time-to-explore-t432146/',
    'rhodes-town-l121405/rhodes-old-town-walking-tour-small-group-t505671/',
    'rhodes-l409/from-rhodes-3-hour-all-inclusive-sunset-cruise-t413722/',
    'lindos-l46233/rhodes-entry-to-lindos-acropolis-with-temple-of-athena-t426444/',
    'rhodes-l409/rhodes-safari-with-experienced-driver-south-pick-ups-t673612/',
    'rhodes-l409/rhodes-butterfly-valley-bus-trip-with-free-time-to-explore-t777948/',
    'rhodes-town-l121405/rhodes-ssi-discover-scuba-diving-with-photos-pickup-t1256536/',
    'rhodes-l409/rhodes-marmaris-day-trip-by-high-speed-boat-t124583/',
)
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
        if (relative.parts[0] == "rhodes"
                or relative.parts == ("guides", "lindos-immersive-360", "index.html")):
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
    relabel_hotels()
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
        map_label, guides_label = NAV_GUIDE_LABELS[lang]
        h = tpl.replace('<a href="#guide" data-i18n="s004">Island guide</a>',
                        '<a href="#guide">%s</a>' % esc(map_label), 1)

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
                   lambda m: m.group(1) + esc(st(m.group(3))).replace("Rhodes Travellers", "Rhodes&nbsp;Travellers") + m.group(5), h)
        h = re.sub(r'(<(\w+)\b[^>]*\sdata-k="(\w+)"[^>]*>)([^<]*)(</\2>)', lambda m: m.group(1) + esc(get(m.group(3))) + m.group(5), h)
        h = re.sub(r'alt="[^"]*" data-i18n-alt="(\w+)"', lambda m: 'alt="%s" data-i18n-alt="%s"' % (esc(st(m.group(1))), m.group(1)), h)
        h = re.sub(r'aria-label="[^"]*" data-i18n-aria="(\w+)"', lambda m: 'aria-label="%s" data-i18n-aria="%s"' % (esc(st(m.group(1))), m.group(1)), h)
        language_labels[lang] = get("lang_label")
        h = h.replace('<span class="sr" id="lang-label">Language</span>', '<span class="sr" id="lang-label">%s</span>' % esc(get("lang_label")))

        if lang == "he":
            h = h.replace('href="{ROOT}accessibility/">Accessibility</a>', 'href="accessibility/">הצהרת נגישות</a>', 1)
            h = h.replace('href="{ROOT}flights/" data-k="fly_guide"', 'href="guides/flights-to-rhodes/" data-k="fly_guide"', 1)
        # one button to the "Rhodes in 360°" section, where every tour has its own tile
        tour_cta = ('<a class="btn btn-ghost t360-cta" href="#tours-360"><img class="t360-cta-art" src="img/places/rhodes-360-strip.webp" alt="" '
                    'width="720" height="240" loading="lazy" decoding="async"><span>%s</span></a>' % esc(TOUR_HOME_LABELS[lang]))
        h = h.replace('<div class="ctas" style="margin-top:14px">',
                      '<p class="hero-trust">%s<span>%s</span></p><div class="ctas" style="margin-top:14px">' % (TRUST_SVG, esc(HERO_TRUST[lang])) + tour_cta, 1)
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
        featured = featured_booking_copy(get("tours"), lang)
        for i, (img, q, feature) in enumerate(TOURS):
            t = featured[i]
            booking = activity_booking_url(ORIGINAL_TOUR_PRODUCTS[i], lang, "featured", i + 1)
            cls = "tour" + (" feature" if feature else "") + ("" if img else " text")
            ph = '<div class="ph">%s</div>' % ('<img src="%simg/%s" alt="%s" loading="lazy">' % (root, img, esc(get("tour_alts")[i])) if img else "")
            tours_html.append('<a id="rhodes-tour-%d" class="%s" href="%s" target="_blank" rel="sponsored noopener">%s<h3 lang="%s">%s</h3><p lang="%s">%s</p><div class="meta"><span>%s</span></div><span class="go">%s</span></a>'
                              % (i + 1, cls, esc(booking), ph, t["lang"], esc(t["t"]), t["lang"], esc(t["d"]), esc(t["time"]), esc(get("see_tours_prices"))))
        h = h.replace('<div class="tours" id="tours"></div>', '<div class="tours" id="tours">%s<!-- EXTRA_TOURS --></div>' % "".join(tours_html))
        h = add_rhodes_activities(h, lang, root, url, site, get("see_tours_prices"), featured)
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

        h = h.replace("  <!-- FLIGHTS -->", RT.home_section(lang, root).replace('<div class="t360-map', RW.banner(lang, root) + '<div class="t360-map', 1) + "\n  <!-- FLIGHTS -->", 1)   # every 360° tour, under Things to do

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
            h = h.replace('<a href="guides/" data-guides-nav="1">Guides</a>', '<a href="%sguides/">%s</a>' % ("" if lang in articles_loc else root, esc(guides_label)), 1)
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
            # the site and who runs it, as items of their own: Google takes the site name from WebSite
            {"@type": "WebSite", "@id": site + "/#website", "name": "Rhodes Travellers", "alternateName": "rhodestravelers.com", "url": site + "/",
             "publisher": {"@id": site + "/#organization"}, "inLanguage": [HREFLANG.get(c, c) for c, _ in LANGS]},
            {"@type": "Organization", "@id": site + "/#organization", "name": "Rhodes Travellers", "url": site + "/",
             "logo": site + "/img/apple-touch-icon.png", "email": "info@rhodestravelers.com", "sameAs": [GROUP_URL]},
            {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": desc, "inLanguage": lang,
             "isPartOf": {"@id": site + "/#website"},
             "primaryImageOfPage": site + "/img/hero-lindos-1600.jpg",
             "publisher": {"@id": site + "/#organization"},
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
    for code in ["en", *articles_loc]:
        directory = RH_DIR if code == "en" else os.path.join(RH_DIR, code)
        guide_path = os.path.join(directory, "guides", "rhodes-old-town-guide", "index.html")
        if not os.path.isfile(guide_path):
            continue
        with open(guide_path, encoding="utf-8") as fh:
            guide = fh.read()
        tour_link = ('<p><a class="btn btn-line" href="/guides/rhodes-immersive-360/?lang=%s">%s</a></p>'
                     % (code, esc(TOUR_HOME_LABELS[code])))
        guide = guide.replace('<article class="prose">', '<article class="prose">\n' + tour_link, 1)
        with open(guide_path, "w", encoding="utf-8") as fh:
            fh.write(guide)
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
    if "stations.splice(4, " not in tour:
        tour = add_nikos_english_narration(tour)
    tour = add_tour_extra_stops(tour)
    tour = add_old_town_stops(tour)
    tour = add_old_town_stops(tour, HERITAGE_STOPS, HERITAGE_LABELS, "nikos-tour-en-heritage.json")
    tour = tour.replace(
        "let lang = Object.hasOwn(content, requestedLanguage) ? requestedLanguage : 'he';",
        "let lang = Object.hasOwn(content, requestedLanguage) ? requestedLanguage : 'en';",
        1,
    )
    tour = re.sub(r'<style id="tour-mobile-layout">.*?</style>\s*', "", tour, count=1, flags=re.S)
    tour = tour.replace("</head>", TOUR_MOBILE_LAYOUT + "</head>", 1)
    tour = tour.replace("</head>", "<style id=\"rhodes-ux-polish\">\n:root{--night:#0c2c49;--gold:#f0c985;--line:#ffffff30}body{font-family:Inter,system-ui,sans-serif;background:#0b2034}\n#tour{background:linear-gradient(155deg,#123b5a,#09233b)}header{background:#0d2f4cef;backdrop-filter:blur(14px);padding-inline:clamp(.8rem,3vw,2.6rem)}\n.brand strong{letter-spacing:-.035em}.brand small{letter-spacing:.13em}main{background:#082039}#tour-scene{overflow:hidden}\n#narrator{inset-inline-end:clamp(.7rem,2vw,1.5rem);inset-inline-start:auto;bottom:1rem;width:min(29rem,44vw);max-width:none;grid-template-columns:1fr;background:#092b46ed;border:1px solid #ffffff42;border-radius:1rem;padding:.8rem 1rem;box-shadow:0 16px 50px #00152866;backdrop-filter:blur(16px)}\n#narrator .captain-photo{display:none}#narrator strong{display:none}#caption{max-width:100%;line-height:1.58}\n#intro{background:linear-gradient(0deg,#08233ff5 3%,#08233fc7 25%,#08233f35 57%,transparent 92%)}#intro>div{max-width:44rem}#intro h2{letter-spacing:-.04em}\n#map{box-shadow:0 14px 40px #001a30aa;border-color:#ffffff44}footer{background:#092844;border-color:#ffffff26}\n#route button{transition:background .2s,transform .2s;min-height:42px}#route button:hover{transform:translateY(-1px)}#seek{accent-color:var(--gold)}\n@media(max-width:650px){#tour{min-height:100svh}header{background:#0d2f4c}#tour>header .controls{grid-template-columns:1fr 1fr 1fr;gap:.35rem}\n#tour>header .controls>*{min-height:44px;border-radius:12px}#narrator{width:auto;inset-inline:.6rem;bottom:.6rem;padding:.55rem .75rem;border-radius:.9rem}\n#caption{font-size:.95rem;max-width:100%;padding:0}#tour>footer{padding-inline:.7rem}#route button{min-height:42px}}\n@media(prefers-reduced-motion:reduce){#route button{transition:none}}\n</style>" + "</head>", 1)
    tour = style_heritage_tour(tour)
    if 'id="tour-scene"' not in tour:
        tour = re.sub(
            r'<main>\s*(.*?)(<div id="narrator"[^>]*>.*?</div>)\s*(<button id="retry".*?</button>)\s*</main>',
            lambda m: '<main><div id="tour-scene">' + m[1] + m[3] + '</div>' + m[2] + '</main>',
            tour, count=1, flags=re.S,
        )
    if 'id="lindos-tour-link"' not in tour:
        tour = tour.replace(
            '</a></small><strong>Rhodes Immersive 360°',
            '</a> · <a id="lindos-tour-link" href="/guides/lindos-immersive-360/">'
            'Lindos Immersive 360°</a></small><strong>Rhodes Immersive 360°',
            1,
        )
    with open(tour_path, "w", encoding="utf-8") as fh:
        fh.write(tour)
    polish_tour_pages(site)
    guide_urls.append(site + "/guides/rhodes-immersive-360/")   # Lindos comes back from RT.build_tours below

    def tour_gyg(query, slug, lang):   # GetYourGuide search in the visitor's language, tagged with the tour
        loc = GYG_LOC.get(lang)
        return ("https://www.getyourguide.com/" + (loc + "/" if loc else "") + "s/?"
                + urlencode({"q": query, "partner_id": "UFE9XFV", "cmp": slug + ("" if lang == "en" else "-" + lang)}))
    guide_urls += [site + "/" + u for u in RT.build_tours(RH_DIR, tour_gyg, RA.CAR_LANGS, LANGS)]
    guide_urls += [site + "/" + u for u in RW.build_walk(RH_DIR, tour_gyg, LANGS, AD_TXT)]
    guide_urls += RL.build_legal(css, site, SITE_DIR)
    guide_urls += RC.build_cars(css, site, SITE_DIR, os.path.join(ROOT_DIR, "templates"))
    guide_urls += RP.build_partner(css, site, SITE_DIR)
    guide_urls += RF.build_flights(css, site, SITE_DIR, os.path.join(ROOT_DIR, "cache"))
    guide_urls += RY.build_fly(css, site, SITE_DIR, os.path.join(ROOT_DIR, "cache"))
    guide_urls += RPL.build_places(css, site, SITE_DIR)
    guide_urls += RG.build_guide(css, site, SITE_DIR)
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

    # broken addresses Google found (links cut short on other sites, and old addresses from before this site):
    # each gets a small page that sends the visitor on to the page it most likely meant
    ALIASES = {"car-": "car-rental/", "guides/rhodes-": "guides/", "guides/lindos": "guides/lindos-guide/",
               "guides/symi-day-": "guides/symi-day-trip-from-rhodes/", "he/guides/rhodes-hotels-with-": "he/guides/rhodes-hotels-with-water-parks/",
               "img": "", "Hotel-Search": "", "search/results": "", "go/package/search/FlightHotel": "", "rhodes_gr": ""}
    for path, target in ALIASES.items():
        d = os.path.join(SITE_DIR, *path.split("/"))
        if os.path.exists(os.path.join(d, "index.html")):
            continue
        os.makedirs(d, exist_ok=True)
        to = "%s/%s" % (site, target)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write('<!doctype html><html><head><meta charset="utf-8"><title>Rhodes Travellers</title>'
                     '<link rel="canonical" href="%s"><meta name="robots" content="noindex">'
                     '<meta http-equiv="refresh" content="0; url=%s"><script>location.replace("%s")</script></head>'
                     '<body><a href="%s">Rhodes Travellers</a></body></html>' % (to, to, to, to))

    # sitemap with language alternates
    urls = []
    alt = "".join('\n    <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (HREFLANG.get(c, c), page_url(site, c)) for c, _ in LANGS)
    for c, _ in LANGS:
        urls.append("  <url>\n    <loc>%s</loc>%s\n    <changefreq>weekly</changefreq>\n  </url>" % (page_url(site, c), alt))
    # <lastmod> only where the real date of the last edit is known (the "updated" line of a guide)
    edited = {site + "/guides/%s/" % a["slug"]: a.get("updated", "") for a in articles}
    edited.update({"%s/%s/guides/%s/" % (site, l, a["slug"]): a.get("updated", "") for l, lst in articles_loc.items() for a in lst})
    urls += ["  <url>\n    <loc>%s</loc>%s\n    <changefreq>monthly</changefreq>\n  </url>"
             % (u, "\n    <lastmod>%s</lastmod>" % edited[u] if re.fullmatch(r"\d{4}-\d\d-\d\d", edited.get(u, "")) else "") for u in guide_urls]
    urls.append("  <url>\n    <loc>%s/deals/</loc>\n    <changefreq>hourly</changefreq>\n  </url>" % site)
    with open(os.path.join(SITE_DIR, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
                 'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n' % "\n".join(urls))

    # robots.txt (takes effect once the site sits at the root of its own domain)
    with open(os.path.join(SITE_DIR, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write("User-agent: *\nAllow: /\nDisallow: /fly/deals.json\nDisallow: /deals.json\n\nSitemap: %s/sitemap.xml\n" % site)

    # llms.txt: a plain summary for AI assistants
    L = ["# Rhodes Travellers: trip planner for Rhodes, Greece", "",
         "> " + en["meta_desc"] + " Made by the Rhodes Travellers community on Facebook (127,000+ members). Free to use; some booking links are affiliate links.", "",
         "## Pages", ""]
    L += ["- [%s (%s)](%s)" % (json.load(open(os.path.join(I18N, c + ".json"), encoding="utf-8"))["meta_title"], n, page_url(site, c)) for c, n in LANGS]
    L += ["- [Cheap direct flights from Tel Aviv (Hebrew)](%s/deals/)" % site, "", "## What the guide covers", ""]
    L += ["- When to go: month-by-month weather, sea temperature and which trips run.",
          "- Flights to Rhodes from 38 cities in the UK, Europe, Israel and the US.",
          "- [Things to do in Rhodes](%s#do): 39 experiences including beaches and boat trips, archaeology, family attractions and Greek cooking." % page_url(site, "en"),
          "- Island guide with an interactive map: " + "; ".join(p["n"] for p in en["places"].values()) + ".",
          "- Itineraries for 3, 5 and 7 days.",
          "- Where to stay: " + "; ".join("%s (%s)" % (a["n"], a["fit"].split(": ", 1)[-1]) for a in en["areas"]) + ".",
          "- Airport transfers and eSIM for Greece.", "", "## FAQ", ""]
    L += ["- **%s** %s" % (f["q"], f["a"]) for f in en["faq"]]
    if articles:
        L += ["", "## Guides (English)", "", "Most guides also exist in the other languages, at /<language code>/guides/<name>/.", ""]
        L += ["- [%s](%s): %s Updated %s." % (a["title"], site + "/guides/" + a["slug"] + "/", a["description"], a.get("updated", "")) for a in articles]
    with open(os.path.join(ROOT_DIR, "templates", "walk", "en.txt"), encoding="utf-8") as fh:
        walk_title, walk_desc = fh.read().splitlines()[:2]
    L += ["", "## Free virtual tours (in the browser, no app)", "", "- [%s](%s/guides/rhodes-walk/): %s" % (walk_title, site, walk_desc)]
    L += ["- [%s](%s)" % (t["title"]["en"], RT.tour_url(t["slug"], "en")) for t in RT.load_tours()]
    L += ["", "## Local services", "", "- [Car rental in Rhodes with MY WAY, a partner of this site](%s/car-rental/)" % site,
          "- [Recommended places: partner restaurants and bars](%s/places/)" % site]
    L += ["", "## Community and contact", "", "- [Rhodes Travellers on Facebook](%s)" % GROUP_URL, "- Advertising and business partnerships: info@rhodestravelers.com", ""]
    with open(os.path.join(SITE_DIR, "llms.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    add_missing_language_pickers(SITE_DIR, tpl, language_labels)
    import rhodes_img
    rhodes_img.optimize(SITE_DIR)
    make_360_strip(SITE_DIR)
    ga = add_google_analytics(SITE_DIR, cfg.get("ga_measurement_id", ""))
    print("Google Analytics tag and click tracking added to %d pages" % ga)
    print("Rhodes pages built: %d languages, sitemap.xml, robots.txt, llms.txt (%s)" % (len(LANGS), site))


# Clicks on booking and partner links, as Google Analytics events (one event name per partner),
# so the reports show which pages, tours and languages bring bookings. The page path comes with every event.
CLICK_TRACKER = (
    r'<script id="rt-clicks">(function(){function f(e){var a=e.target.closest&&e.target.closest("a[href]");'
    r'if(!a||typeof gtag!=="function")return;var h=a.href,n="",p;'
    r'if(/getyourguide\./.test(h))n="tour_click";'
    r'else if(/wa\.me\/306996846590|whatsapp\.com\/send\?phone=306996846590/.test(h))n="car_whatsapp";'
    r'else if(/tp\.media\/r\?/.test(h)){p=(h.match(/[?&]p=(\d+)/)||[])[1];'
    r'n=p==="8645"?"hotel_click":p==="8919"?"transfer_click":p==="8310"?"esim_click":/[?&]campaign_id=1(&|$)/.test(h)||p==="647"?"flight_click":"partner_click";}'
    r'else if(/aviasales\.|kiwi\.com|skyscanner\./.test(h))n="flight_click";'
    r'else if(/booking\.com/.test(h))n="hotel_click";'
    r'if(!n)return;var s=a.closest("[id]");'
    r'gtag("event",n,{link_url:h.slice(0,300),placement:s?s.id:"",page_lang:document.documentElement.lang||"",'
    r'link_text:(a.textContent||"").replace(/\s+/g," ").trim().slice(0,80)});}'
    r'document.addEventListener("click",f,true);document.addEventListener("auxclick",f,true);})();</script>')


def make_360_strip(site_dir):
    """A light 720x240 band of the illustrated 360° cover, for the 360° button in the phone cover."""
    src = os.path.join(site_dir, "img", "places", "rhodes-360-cover-s.webp")
    dst = os.path.join(site_dir, "img", "places", "rhodes-360-strip.webp")
    if os.path.exists(dst) or not os.path.exists(src):
        return
    try:
        from PIL import Image
        im = Image.open(src).convert("RGB")
        w, h = im.size
        band = im.crop((0, int(h * .22), w, int(h * .22) + w // 3)).resize((720, 240), Image.LANCZOS)
        band.save(dst, "WEBP", quality=72, method=6)
        print("360 strip: %d KB" % (os.path.getsize(dst) // 1024))
    except Exception as e:
        print("360 strip: skipped (%s)" % e)


SHARE_TAG = '<script src="/share.js?v=1" defer></script>'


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
            add = ("" if "googletagmanager.com/gtag/js" in h else tag) + ("" if 'id="rt-clicks"' in h else CLICK_TRACKER)
            # share buttons (guides, places, 360° tours, car rental, the 360° tiles on the home page)
            if "/share.js" not in h and (os.sep + "embed" + os.sep) not in (p + os.sep) and "</body>" in h:
                h = h.replace("</body>", SHARE_TAG + "</body>", 1)
                if not add:
                    with open(p, "w", encoding="utf-8") as fh:
                        fh.write(h)
                    continue
            if not add:
                continue
            h2, k = re.subn(r"(<head\b[^>]*>)", lambda m: m.group(1) + add, h, count=1, flags=re.I)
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


# --- 360 tour pages: light pages (media in files), share tags, and Lindos tied into the site ---
TOUR_PAGES = {
    "rhodes-immersive-360": {
        "title": "Rhodes Immersive 360° – Old Town virtual tour with Kapetan Nikos",
        "desc": "Walk Rhodes Old Town in 13 real 360° panoramas, from d'Amboise Gate and the Street of the Knights to Mandraki and Elli Beach, narrated by Kapetan Nikos.",
        "image": "img/knights.jpg"},
    "lindos-immersive-360": {
        "title": "Lindos Immersive 360° – virtual tour of Lindos, Rhodes",
        "desc": "Explore Lindos in seven real 360° panoramas: St Paul's Bay, the village, the Church of Panagia, the Acropolis and the beaches, with an English audio guide.",
        "image": "img/lindos.jpg"},
}
MEDIA_EXT = {"audio/mpeg": "mp3", "image/webp": "webp", "image/jpeg": "jpg", "image/png": "png"}


def externalize_media(page, out_dir, url_dir):
    """Move base64 recordings and pictures out of the page into files that load only when needed."""
    import base64
    import hashlib

    def save(b64, ext):
        data = base64.b64decode(b64)
        name = hashlib.sha1(data).hexdigest()[:12] + "." + ext
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, name)
        if not os.path.exists(path):
            with open(path, "wb") as fh:
                fh.write(data)
        return url_dir + name

    page = re.sub(r"data:(audio/mpeg|image/webp|image/jpeg|image/png);base64,([A-Za-z0-9+/=]+)",
                  lambda m: save(m[2], MEDIA_EXT[m[1]]), page)

    def bare(m):   # narration clips kept as bare base64 (the player adds the data: prefix itself)
        import base64 as b
        head = b.b64decode(m[1][:16] + "=" * (-len(m[1][:16]) % 4))
        return '"' + save(m[1], "mp3") + '"' if head[:3] == b"ID3" or head[:1] == b"\xff" else m[0]
    page, n = re.subn(r'"([A-Za-z0-9+/]{400,}={0,2})"', bare, page)
    old = "audio.src = 'data:audio/mpeg;base64,' + selected.audio[step]"
    if old in page:
        page = page.replace(old, "audio.src = selected.audio[step]")
    elif n and "data:audio/mpeg;base64,' +" in page:
        raise ValueError("tour player still expects base64 clips")
    return page


OLDTOWN_OFFERS = [   # one GetYourGuide search per Old Town stop, in tour order
    "Rhodes Old Town walking tour", "Palace of the Grand Master Rhodes", "Rhodes Old Town walking tour", "Rhodes Old Town walking tour",
    "Archaeological Museum of Rhodes", "Street of the Knights Rhodes", "Rhodes Old Town food tour", "Rhodes Old Town food tour",
    "Rhodes Old Town history tour", "Rhodes Jewish heritage tour", "Rhodes Old Town walking tour", "Rhodes Mandraki cruises", "Rhodes boat trip"]
AD_TXT = {"en": "Affiliate link", "he": "קישור שותפים", "el": "Σύνδεσμος συνεργάτη", "fr": "Lien affilié", "de": "Affiliate-Link", "it": "Link di affiliazione",
          "es": "Enlace de afiliado", "nl": "Affiliatelink", "pl": "Link partnerski", "cs": "Partnerský odkaz", "hu": "Partnerlink", "sv": "Affiliatelänk",
          "da": "Affiliatelink", "no": "Affiliatelenke", "fi": "Kumppanilinkki"}


def oldtown_offers(page):
    """The Old Town offer box: a search that fits each stop, in the visitor's language (it was Hebrew/English only)."""
    data = {"q": OLDTOWN_OFFERS, "loc": GYG_LOC, "ad": AD_TXT, "txt": {k: v[:2] for k, v in RT.OFFER_TXT.items()}}
    js = ("<script id=\"rt-offers\">window.RTO=(function(D){var t=function(l){return D.txt[l]||D.txt.en};return{"
          "title:function(l,s){return t(l)[1].replace('{stop}',s)},btn:function(l){return t(l)[0]+' \u2197'},ad:function(l){return D.ad[l]||D.ad.en},"
          "url:function(l,i){var q=D.q[i]||D.q[0],c='rhodes-immersive-360-s'+(i+1)+(l==='en'?'':'-'+l),lo=D.loc[l];"
          "return 'https://www.getyourguide.com/'+(lo?lo+'/':'')+'s/?'+new URLSearchParams({q:q,partner_id:'UFE9XFV',cmp:c})}}})(%s);</script>"
          % json.dumps(data, ensure_ascii=False))
    subs = [(r"byId\('offerTitle'\)\.textContent = harbor\s*\?\s*\([^;]*?\)\s*:\s*\([^;]*?\);", "byId('offerTitle').textContent = RTO.title(lang, selected.titles[step]);"),
            (r"byId\('adLabel'\)\.textContent = hebrew \? '[^']*' : 'Affiliate link';", "byId('adLabel').textContent = RTO.ad(lang);"),
            (r"byId\('activity'\)\.textContent = harbor \? \([^;]*?\) : \([^;]*?\);", "byId('activity').textContent = RTO.btn(lang);"),
            (r"byId\('activity'\)\.href = 'https://www\.getyourguide\.com/' \+ \(hebrew \? 'he-il/' : ''\) \+ 's/\?' \+ new URLSearchParams\(\{[^}]*\}\);",
             "byId('activity').href = RTO.url(lang, step);")]
    for pat, new in subs:
        page, n = re.subn(pat, lambda m: new, page, count=1)
        if not n:   # the player changed: leave its own offer as it was
            print("Old Town offers: pattern not found, skipped")
            return page
    return page.replace("</head>", js + "\n</head>", 1)


def shrink_sprites(page, out_dir, url_dir):
    """A small round photo cut from a big picture (CSS background-size + position) gets its own tiny file:
    the Old Town tour drew Kapetan Nikos at 46 px from a 1536 px picture of about 250 KB."""
    try:
        from PIL import Image
    except ImportError:   # Pillow missing: keep the big picture, the page still works
        return page

    def cut(m):
        ew, eh, src, px, py, bw = int(m[2]), int(m[3]), m[4], float(m[5]), float(m[6]), int(m[7])
        path = os.path.join(out_dir, os.path.basename(src))
        if not os.path.exists(path):
            return m[0]
        im = Image.open(path)
        sc = bw / im.width
        ox, oy = (ew - bw) * px / 100, (eh - im.height * sc) * py / 100
        box = (round(-ox / sc), round(-oy / sc), round((ew - ox) / sc), round((eh - oy) / sc))
        name = os.path.splitext(os.path.basename(src))[0] + "-%d.webp" % ew
        im.convert("RGBA").crop(box).resize((ew * 2, eh * 2), Image.LANCZOS).save(os.path.join(out_dir, name), "WEBP", quality=85)
        return m[1] + "url(%s%s) center/cover no-repeat" % (url_dir, name)
    return re.sub(r"(width:(\d+)px;height:(\d+)px;[^}]*?)url\((/guides/[\w-]+/media/\w+\.webp)\) ([\d.]+)% ([\d.]+)% / (\d+)px auto no-repeat", cut, page)


def share_tags(page, site, slug):
    meta = TOUR_PAGES[slug]
    url = "%s/guides/%s/" % (site, slug)
    tags = []
    if 'name="description"' not in page:
        tags.append('<meta name="description" content="%s">' % esc(meta["desc"]))
    if 'rel="canonical"' not in page:
        tags.append('<link rel="canonical" href="%s">' % url)
    if 'property="og:image"' not in page:
        tags += ['<meta property="og:type" content="website">', '<meta property="og:site_name" content="Rhodes Travellers">',
                 '<meta property="og:title" content="%s">' % esc(meta["title"]), '<meta property="og:description" content="%s">' % esc(meta["desc"]),
                 '<meta property="og:url" content="%s">' % url, '<meta property="og:image" content="%s/%s">' % (site, meta["image"]),
                 '<meta name="twitter:card" content="summary_large_image">', '<link rel="icon" href="/img/favicon-64.png">']
    return page.replace("</head>", "\n".join(tags) + "\n</head>", 1) if tags else page


LINDOS_TOP = """<header class="rt-top"><a class="rt-home" href="/"><img src="/img/logo-160.webp" alt="" width="32" height="32">Rhodes Travellers</a>
<nav aria-label="Rhodes Travellers"><a href="/guides/rhodes-immersive-360/">Old Town 360°</a><a href="/guides/lindos-guide/">Lindos guide</a><a href="/car-rental/">Rent a car</a><a href="/guides/">Guides</a></nav></header>
<div class="rt-title"><h1>Lindos Immersive 360°</h1></div>"""

LINDOS_CSS = """<style id="rt-lindos-site">
.rt-top{display:flex;align-items:center;justify-content:space-between;gap:.5rem 1rem;flex-wrap:wrap;background:#0d2f4c;color:#fff;padding:.55rem clamp(.8rem,3vw,3rem);border:0}
.rt-top a{color:#fff;text-decoration:none;font-weight:650;font-size:.9rem}.rt-home{display:flex;align-items:center;gap:.5rem;font-size:1rem!important}.rt-home img{border-radius:50%}
.rt-top nav{display:flex;gap:.25rem .9rem;flex-wrap:wrap}.rt-top nav a{opacity:.88}.rt-top nav a:hover{opacity:1;text-decoration:underline}
.rt-title{padding:.7rem clamp(.8rem,3vw,3rem) .2rem;max-width:1440px;margin:auto}
.rt-book{max-width:1440px;margin:1.2rem auto 0;padding:0 clamp(.7rem,2vw,1.2rem)}.rt-book h2{margin-bottom:.3rem}.rt-book>p{margin:.1rem 0 .8rem;color:#4d6573}
.rt-book ul{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:.7rem}
.rt-book a{display:flex;flex-direction:column;gap:.2rem;height:100%;padding:.9rem 1rem;border:1px solid var(--line);border-radius:1rem;background:var(--light);text-decoration:none;color:var(--ink)}
.rt-book a:hover{border-color:var(--sea);box-shadow:0 6px 20px #0c304518}.rt-book b{font-size:1.02rem}.rt-book small{color:#4d6573}.rt-book i{font-style:normal;font-weight:700;font-size:.72rem;letter-spacing:.04em;text-transform:uppercase;color:var(--sea)}
@media(max-width:650px){.rt-top nav{width:100%;justify-content:space-between}.rt-title h1{font-size:1.35rem}.rt-book{padding:0 .7rem}}
</style>"""


def lindos_booking(site):
    sub = "lindos-360"
    gyg = lambda q: "https://www.getyourguide.com/s/?" + urlencode({"q": q, "partner_id": "UFE9XFV", "cmp": sub})
    hotels = tp(EXPEDIA, "https://www.expedia.com/Hotel-Search?" + urlencode({"destination": "Lindos, Rhodes, Greece", "adults": "2"}), sub)
    cards = [("Boat trip", "Rhodes Town to Lindos by boat", "A day on the water with swim stops on the east coast.", gyg("Rhodes boat trip to Lindos"), True),
             ("Guided tour", "Lindos and the Acropolis with a guide", "Skip the guesswork: transport, the village and the Acropolis in one day.", gyg("Lindos Acropolis guided tour"), True),
             ("Stay", "Hotels in Lindos", "Wake up under the Acropolis and have the beaches before the day crowds.", hotels, True),
             ("Car rental", "Rent a car with MY WAY", "Free delivery, many cars with no deposit. Book on WhatsApp.", "/car-rental/", False),
             ("Guide", "Lindos guide: parking, beaches, timing", "When to go, where to park and what to skip.", "/guides/lindos-guide/", False)]
    lis = "".join('<li><a href="%s"%s><i>%s</i><b>%s</b><small>%s</small></a></li>'
                  % (esc(u), ' target="_blank" rel="sponsored noopener"' if ext else "", esc(k), esc(t), esc(d)) for k, t, d, u, ext in cards)
    more = "".join('<li><a class="rt-more" href="/guides/%s/" data-t="%s"><b>%s</b></a></li>'
                   % (t["slug"], esc(json.dumps(t["title"], ensure_ascii=False)), esc(t["title"]["en"])) for t in RT.load_tours())
    return ('<section class="rt-book" aria-labelledby="rt-book-h"><h2 id="rt-book-h">Plan your day in Lindos</h2>'
            '<p>Seen enough on screen? These are the ways our group members get there.</p><ul>%s</ul></section>\n' % lis
            + ('<section class="rt-book rt-more-tours" aria-labelledby="rt-more-h"><h2 id="rt-more-h">More 360° tours</h2><ul>%s</ul></section>\n' % more if more else ""))


LINDOS_I18N_JS = r"""<script>
(function(){   // pick the tour language (?lang=xx) and put its names, stories and recordings into the stops
  var I=JSON.parse(document.getElementById('tour-i18n').textContent);
  var q=new URLSearchParams(location.search).get('lang'), L=I[q]?q:'en';
  window.TOUR_LANG=L; window.UI=Object.assign({},I.en.ui,I[L].ui);
  var el=document.getElementById('stops'), st=JSON.parse(el.textContent);
  st.forEach(function(s,i){var t=(I[L].stops||[])[i]||{}; s.name=t.name||s.name; s.tag=t.tag||s.tag; s.story=t.story||s.story; s.audio=t.audio||'';});
  el.textContent=JSON.stringify(st);
  document.documentElement.lang=L; document.documentElement.dir=L==='he'?'rtl':'ltr';
})();
</script>
"""

LINDOS_LABELS_JS = r"""<script>
(function(){   // translate the page around the player and offer the language picker
  var I=JSON.parse(document.getElementById('tour-i18n').textContent), L=window.TOUR_LANG, U=window.UI, $=function(s){return document.querySelector(s)};
  function txt(sel,v){var e=$(sel);if(e&&v)e.textContent=v;}
  txt('.scene-label',U.drag); txt('#listen',U.listen); txt('#map-button',U.map); txt('#full',U.full); txt('#prev',U.prev); txt('#next',U.next); txt('#by',U.by); txt('#source',U.open);
  var ps=$('#prev-scene'),ns=$('#next-scene'); if(ps)ps.setAttribute('aria-label',U.prevStop); if(ns)ns.setAttribute('aria-label',U.nextStop);
  if(L==='he'){if(ps)ps.textContent='→';if(ns)ns.textContent='←';}
  var nav=document.querySelectorAll('.rt-top nav a'), nk=['oldTown','lindosGuide','car','guides'], links=I[L].links||{};
  nav.forEach(function(a,i){if(U[nk[i]])a.textContent=U[nk[i]]; if(links[nk[i]])a.href=links[nk[i]];});
  if(nav[0])nav[0].href='/guides/rhodes-immersive-360/?lang='+L;
  var ft=document.querySelectorAll('footer a'); if(ft[0])ft[0].href='/guides/rhodes-immersive-360/?lang='+L; if(ft[1]&&U.visitor)ft[1].textContent=U.visitor; if(ft[2]&&U.about)ft[2].textContent=U.about;
  txt('#rt-book-h',U.bookH); txt('.rt-book>p',U.bookP);
  document.querySelectorAll('.rt-book:not(.rt-more-tours) li').forEach(function(li,i){var c=(U.cards||[])[i];if(!c)return;li.querySelector('i').textContent=c[0];li.querySelector('b').textContent=c[1];li.querySelector('small').textContent=c[2];});
  var car=document.querySelector('.rt-book:not(.rt-more-tours) li:nth-child(4) a'); if(car&&links.car)car.href=links.car;
  if(U.more)txt('#rt-more-h',U.more);
  document.querySelectorAll('a.rt-more').forEach(function(a){try{var t=JSON.parse(a.getAttribute('data-t'));if(t[L])a.firstChild.textContent=t[L];}catch(e){} a.href=a.getAttribute('href').split('?')[0]+'?lang='+L;});
  var gd=document.querySelector('.rt-book:not(.rt-more-tours) li:nth-child(5) a'); if(gd&&links.lindosGuide)gd.href=links.lindosGuide;
  var box=$('.rt-title'); if(!box)return;
  var sel=document.createElement('select'); sel.className='rt-lang'; sel.setAttribute('aria-label',U.lang);
  Object.keys(I).forEach(function(c){var o=document.createElement('option');o.value=c;o.lang=c;o.textContent=I[c].name;if(c===L)o.selected=true;sel.appendChild(o);});
  sel.onchange=function(){var u=new URL(location.href);u.searchParams.set('lang',sel.value);location.href=u.toString();};
  box.appendChild(sel);
})();
</script>
"""


def lindos_languages(page):
    """Lindos tour in every site language: names, stories, labels, a picker (recordings come from make_voices.py)."""
    if 'id="tour-i18n"' in page:
        return page
    with open(os.path.join(ROOT_DIR, "templates", "lindos-tour-i18n.json"), encoding="utf-8") as fh:
        texts = json.load(fh)
    stops = json.loads(re.search(r'<script id="stops" type="application/json">(.*?)</script>', page, re.S)[1])
    with open(os.path.join(ROOT_DIR, "templates", "tours", "_ui.json"), encoding="utf-8") as fh:
        more_label = json.load(fh)
    data = {}
    for code, _ in LANGS:
        t = texts.get(code)
        if not t:
            continue
        if code == "en":
            rows = [{"name": s["name"], "tag": s["tag"], "story": s["story"], "audio": s.get("audio")} for s in stops]
        elif code == "he":
            rows = [{"name": n, "tag": g, "story": s.get("he", ""), "audio": None} for (n, g), s in zip(t["stops"], stops)]
        else:
            rows = [{"name": n, "tag": g, "story": x, "audio": None} for n, g, x in t["stops"]]
        links = {}
        if code != "en" and os.path.isfile(os.path.join(RH_DIR, code, "guides", "lindos-guide", "index.html")):
            links["lindosGuide"] = "/%s/guides/lindos-guide/" % code
        if code != "en" and code in RA.CAR_LANGS:
            links["car"] = "/%s/car-rental/" % code
        if code != "en" and os.path.isfile(os.path.join(RH_DIR, code, "guides", "index.html")):
            links["guides"] = "/%s/guides/" % code
        ui = dict(t["ui"], more=more_label.get(code, more_label["en"])["more"])
        data[code] = {"name": t["name"], "ui": ui, "stops": rows, "links": links}
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = page.replace('<details><summary lang="he">', '<details hidden><summary lang="he">', 1)
    page = page.replace('<small>Panorama by <span id="credit">', '<small><span id="by">Panorama by</span> <span id="credit">', 1)
    page = page.replace("</head>", "<style>.rt-title{display:flex;align-items:center;justify-content:space-between;gap:.6rem}"
                        ".rt-lang{font:inherit;font-size:.9rem;padding:.45rem .7rem;border:1px solid var(--line);border-radius:100px;background:var(--light);color:var(--ink);cursor:pointer}</style></head>", 1)
    main = page.index("<script>\nconst byId")
    page = page[:main] + '<script id="tour-i18n" type="application/json">' + blob + "</script>\n" + LINDOS_I18N_JS + page[main:]
    for old, new in [("'▶ Listen to Nikos'", "UI.listen"), ("'❚❚ Pause'", "UI.pause"),
                     ("'Audio is unavailable. You can read the narration above.'", "UI.noAudio"),
                     ("'Exit fullscreen' : 'Fullscreen'", "UI.exitFull : UI.full")]:
        if old not in page:
            raise ValueError("Lindos player text not found: " + old)
        page = page.replace(old, new)
    return page.replace("</body>", LINDOS_LABELS_JS + "</body>", 1)


def polish_tour_pages(site):
    for slug in TOUR_PAGES:
        folder = os.path.join(RH_DIR, "guides", slug)
        path = os.path.join(folder, "index.html")
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as fh:
            page = fh.read()
        if slug == "rhodes-immersive-360":   # English is the default language now (the player switches it if needed)
            page = page.replace('<html lang="he" dir="rtl">', '<html lang="en" dir="ltr">', 1)
            page = page.replace("<title>Rhodes Immersive 360°</title>",   # the words people search for
                                "<title>Rhodes Old Town 360°: Virtual Tour with Free Audio Guide | Rhodes Travellers</title>", 1)
            # the first stop opens facing d'Amboise Gate (the entrance to the Old Town), not the moat
            page = page.replace("!2d28.22283875415959!3f0!4f0!5f0", "!2d28.22283875415959!3f102!4f10!5f0.4", 1)
            if 'id="rt-offers"' not in page:
                page = oldtown_offers(page)
            if 'id="rt-ui2"' not in page:   # compact header, a player bar under the panorama and a numbered stops strip
                with open(os.path.join(ROOT_DIR, "templates", "oldtown-ui.css"), encoding="utf-8") as fh:
                    page = page.replace("</head>", '<style id="rt-ui2">' + fh.read() + "</style>\n</head>", 1)
                with open(os.path.join(ROOT_DIR, "templates", "oldtown-ui.js"), encoding="utf-8") as fh:
                    page = page.replace("</body>", '<script id="rt-ui2-js">' + fh.read() + "</script>\n</body>", 1)
            if 'id="rt-walk"' not in page:   # stops on the panorama and a short walk between them, like the other 360 tours
                with open(os.path.join(ROOT_DIR, "templates", "oldtown-walk.css"), encoding="utf-8") as fh:
                    page = page.replace("</head>", '<style id="rt-walk">' + fh.read() + "</style>\n</head>", 1)
                walk_txt = json.dumps({k: [v[3], v[4]] for k, v in RT.PLAYER_TXT.items()}, ensure_ascii=False)
                with open(os.path.join(ROOT_DIR, "templates", "oldtown-walk.js"), encoding="utf-8") as fh:
                    page = page.replace("</body>", '<script id="rt-walk-js">' + fh.read().replace("__WALK_TXT__", walk_txt) + "</script>\n</body>", 1)
            if 'id="rt-embed"' not in page:   # ?embed=1: the tour inside other sites (see /embed/), links open a new tab
                page = page.replace("</head>", '<script id="rt-embed">if(/[?&]embed=1/.test(location.search)){document.documentElement.classList.add("rt-embed");'
                                    'document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a");if(a&&a.href){a.target="_blank";a.rel="noopener";}},true);}</script>'
                                    '<style>html.rt-embed #tour>footer{display:none!important}</style>\n</head>', 1)
            if 'id="rt-more"' not in page:   # a "More 360° tours" panel: every other tour, from the header and the footer
                with open(os.path.join(ROOT_DIR, "templates", "tours", "_ui.json"), encoding="utf-8") as fh:
                    more_ui = json.load(fh)
                more = {"tours": [RW.more_tile()] + [{"slug": t["slug"], "title": t["title"], "n": len(t["stops"]),
                                   "c": RT.HOME_THEME.get(t["slug"], ("#0B2A4A", "#1B6C9E"))} for t in RT.load_tours()],
                        "ui": {k: [v["more"], RT.HOME_TXT.get(k, RT.HOME_TXT["en"])[2]] for k, v in more_ui.items()}}
                with open(os.path.join(ROOT_DIR, "templates", "oldtown-more.css"), encoding="utf-8") as fh:
                    page = page.replace("</head>", '<style id="rt-more">' + fh.read() + "</style>\n</head>", 1)
                with open(os.path.join(ROOT_DIR, "templates", "oldtown-more.js"), encoding="utf-8") as fh:
                    page = page.replace("</body>", '<script id="rt-more-js">' + fh.read().replace("__MORE__", json.dumps(more, ensure_ascii=False)) + "</script>\n</body>", 1)
            if 'id="lindos-lang-link"' not in page:   # the Lindos tour opens in the language picked here
                page = page.replace("</body>", '<script id="lindos-lang-link">(function(){var p=document.getElementById("language"),a=document.getElementById("lindos-tour-link");'
                                    'if(!p||!a)return;function f(){a.href=(p.value==="en"?"":"/"+p.value)+"/guides/lindos-immersive-360/"}p.addEventListener("change",f);setTimeout(f,0)})();</script>\n</body>', 1)
        if slug == "lindos-immersive-360":
            page = page.replace("| Rhodes Travelers", "| Rhodes Travellers")
            if 'class="rt-top"' not in page:
                page = re.sub(r'<header><h1>Lindos Immersive 360°</h1><a href="https://rhodestravelers.com/">Rhodes Travel+ers</a></header>',
                              lambda m: LINDOS_TOP, page, count=1)
                page = page.replace("</head>", LINDOS_CSS + "</head>", 1)
                page = page.replace("<footer>", lindos_booking(site) + "<footer>", 1)

            def stops(m):   # open on the real photo sphere above St Paul's Bay, not the road behind it
                data = json.loads(m[2])
                first = data[0]
                if first.get("pano") == "xPqbhfddC1oqLy9izh2ysg":
                    first.update({"pano": "CAoSF0NJSE0wb2dLRUlDQWdJRE9wXzNRbFFF", "lat": 36.0871048, "lon": 28.088309, "heading": 20,
                                  "credit": "Erik · Google Maps",
                                  "embed": "https://www.google.com/maps/embed?pb=!6m8!1m7!1sCAoSF0NJSE0wb2dLRUlDQWdJRE9wXzNRbFFF!2m2!1d36.0871048!2d28.088309!3f20!4f-18!5f0.4"})
                return m[1] + json.dumps(data, ensure_ascii=False) + m[3]
            page = re.sub(r'(<script id="stops" type="application/json">)(.*?)(</script>)', stops, page, count=1, flags=re.S)
            page = lindos_languages(page)
        page = share_tags(page, site, slug)
        page = externalize_media(page, os.path.join(folder, "media"), "/guides/%s/media/" % slug)
        page = shrink_sprites(page, os.path.join(folder, "media"), "/guides/%s/media/" % slug)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(page)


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
#tour-scene{display:contents}
@media (max-width: 650px), (max-height: 520px) and (pointer: coarse) {
  #tour{height:auto;min-height:100dvh;overflow:visible;grid-template-rows:auto minmax(0,1fr) auto}
  #tour > main{display:flex;flex-direction:column}
  #tour-scene{display:block;position:relative;flex:1 0 auto;min-height:58dvh}
  #intro .captain-photo{display:none}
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
  #narrator{position:static;width:auto;max-width:none;margin:0;padding:.4rem .65rem;
    grid-template-columns:minmax(0,1fr) auto;gap:.2rem .5rem;align-items:center;
    border-radius:0;border-width:1px 0 0;pointer-events:auto;backdrop-filter:none}
  #narrator .captain-photo{display:none}
  #narrator .welcome{grid-column:2;font-size:.72rem;max-width:50vw;margin:0;min-height:34px}
  #caption{grid-column:1/-1;line-height:1.4;font-size:.85rem}
  #retry{inset:auto .55rem .2rem auto;min-width:36px;min-height:36px}
  #map{top:.45rem;width:min(285px,calc(100% - 1rem));z-index:4}
  #harbor-photo figcaption{max-width:calc(100% - 1rem);font-size:.7rem}
}
</style>
"""


# Each row starts with the language code. Descriptions follow the order of the
# seven additional beaches and the three featured beach cards.
BEACH_LABELS = {row[0]: row[1:] for row in (line.split("|") for line in """
en|10 recommended beaches in Rhodes|More beaches to explore|Directions|Beach guide|Affiliate link|Compare more beaches|Faliraki snorkelling cruise|Lindos cruise with swim stops|Beginner kitesurf lessons
he|10 חופים מומלצים ברודוס|עוד חופים שכדאי להכיר|ניווט לחוף|למדריך החוף|קישור שותפים|השוו בין חופי רודוס|שיט שנורקל מפליראקי|שיט ללינדוס עם עצירות שחייה|שיעורי קייטסרף למתחילים
de|10 empfehlenswerte Strände auf Rhodos|Weitere Strände entdecken|Route|Strandführer|Partnerlink|Weitere Strände vergleichen|Schnorchelfahrt ab Faliraki|Bootsfahrt nach Lindos mit Badestopps|Kitesurfkurse für Anfänger
fr|10 plages à découvrir à Rhodes|D’autres plages à découvrir|Itinéraire|Guide de la plage|Lien affilié|Comparer les plages|Sortie snorkeling depuis Faliraki|Croisière à Lindos avec baignades|Cours de kitesurf pour débutants
it|10 spiagge consigliate a Rodi|Altre spiagge da scoprire|Indicazioni|Guida alla spiaggia|Link di affiliazione|Confronta le spiagge|Snorkeling in barca da Faliraki|Crociera a Lindos con soste per nuotare|Lezioni di kitesurf per principianti
es|10 playas recomendadas en Rodas|Más playas para descubrir|Cómo llegar|Guía de la playa|Enlace de afiliado|Compara más playas|Crucero de snorkel desde Faliraki|Crucero a Lindos con paradas para nadar|Clases de kitesurf para principiantes
el|10 προτεινόμενες παραλίες στη Ρόδο|Περισσότερες παραλίες για εξερεύνηση|Οδηγίες|Οδηγός παραλίας|Σύνδεσμος συνεργάτη|Συγκρίνετε τις παραλίες|Κρουαζιέρα για σνόρκελινγκ από το Φαληράκι|Κρουαζιέρα στη Λίνδο με στάσεις για μπάνιο|Μαθήματα kitesurf για αρχάριους
nl|10 aanbevolen stranden op Rhodos|Meer stranden om te ontdekken|Route|Strandgids|Partnerlink|Vergelijk meer stranden|Snorkeltocht vanuit Faliraki|Boottocht naar Lindos met zwemstops|Kitesurflessen voor beginners
sv|10 rekommenderade stränder på Rhodos|Fler stränder att upptäcka|Vägbeskrivning|Strandguide|Annonslänk|Jämför fler stränder|Snorkeltur från Faliraki|Båttur till Lindos med badstopp|Kitesurflektioner för nybörjare
da|10 anbefalede strande på Rhodos|Flere strande at opdage|Rutevejledning|Strandguide|Partnerlink|Sammenlign flere strande|Snorkeltur fra Faliraki|Bådtur til Lindos med badestop|Kitesurflektioner for begyndere
no|10 anbefalte strender på Rhodos|Flere strender å utforske|Veibeskrivelse|Strandguide|Annonselenke|Sammenlign flere strender|Snorkletur fra Faliraki|Båttur til Lindos med badestopp|Kitesurfkurs for nybegynnere
fi|10 suositeltua rantaa Rodoksella|Lisää rantoja tutustuttavaksi|Reittiohjeet|Rantaopas|Kumppanilinkki|Vertaile saaren rantoja|Snorklausretki Falirakista|Risteily Lindokseen uintipysähdyksin|Leijalautailutunteja aloittelijoille
pl|10 polecanych plaż na Rodos|Odkryj kolejne plaże|Dojazd|Przewodnik po plaży|Link partnerski|Porównaj plaże|Rejs ze snorkelingiem z Faliraki|Rejs do Lindos z przerwami na kąpiel|Lekcje kitesurfingu dla początkujących
cs|10 doporučených pláží na Rhodu|Objevte další pláže|Trasa|Průvodce pláží|Partnerský odkaz|Porovnejte další pláže|Plavba se šnorchlováním z Faliraki|Plavba do Lindosu se zastávkami na koupání|Lekce kitesurfingu pro začátečníky
hu|10 ajánlott strand Rodoszon|Fedezz fel további strandokat|Útvonal|Strandkalauz|Partnerlink|Hasonlítsd össze a strandokat|Sznorkeltúra Falirakiból|Hajóút Lindoszba fürdőmegállókkal|Kitesurfórák kezdőknek
""".strip().splitlines())}
BEACH_DESCRIPTIONS = {row[0]: row[1:] for row in (line.split("|") for line in """
en|A city beach near the Aquarium for a swim between sightseeing stops.|A long resort beach for cafés, sunbeds and water sports.|A small cove near Anthony Quinn Bay, with sand and rocks.|A rocky cove and historic spa complex for swimming and architecture.|A sheltered-looking bay below Lindos with two small beaches. Space is limited in summer.|A sheltered sandy beach near Haraki, good for a family outing.|A long beach with pebbles and sand. The seabed can drop away quickly.|Start with a morning snorkel, then walk over to Ladiko.|Spend the morning on the sand, then head to Kolymbia for lunch.|Check the wind, visit the sandbar and stop in Kattavia on the way back.
he|חוף עירוני ליד האקווריום, להפסקת שחייה בין ביקורים בעיר.|חוף נופש ארוך עם בתי קפה, מיטות שיזוף וספורט ימי.|מפרץ קטן ליד אנתוני קווין, עם חול וסלעים.|מפרץ סלעי לצד מתחם המרחצאות ההיסטורי, לשחייה ולביקור במבנים.|מפרץ קטן מתחת ללינדוס עם שני חופים. בקיץ המקום מוגבל.|חוף חולי ומוגן ליד חראקי, שמתאים ליום עם המשפחה.|חוף ארוך עם חלוקים וחול. עומק המים יכול לגדול במהירות.|התחילו בשנורקל בבוקר והמשיכו ברגל לחוף לדיקו.|בלו את הבוקר על החול והמשיכו לארוחת צהריים בקולימביה.|בדקו את תחזית הרוח, בקרו בלשון החול ועצרו בקטאביה בדרך חזרה.
de|Stadtstrand am Aquarium für eine Badepause beim Stadtbummel.|Langer Ferienstrand mit Cafés, Liegen und Wassersport.|Kleine Bucht bei Anthony Quinn mit Sand und Felsen.|Felsbucht mit historischer Therme für Badegäste und Architekturfans.|Kleine Bucht unterhalb von Lindos mit zwei Stränden. Im Sommer ist der Platz knapp.|Geschützter Sandstrand bei Haraki für einen Familienausflug.|Langer Strand mit Kies und Sand. Das Wasser kann schnell tief werden.|Morgens schnorcheln und anschließend nach Ladiko spazieren.|Den Vormittag am Sandstrand verbringen und in Kolymbia zu Mittag essen.|Wind prüfen, die Sandbank besuchen und auf dem Rückweg in Kattavia halten.
fr|Plage urbaine près de l’aquarium pour une baignade entre deux visites.|Longue plage animée avec cafés, transats et sports nautiques.|Petite crique de sable et de rochers près de la baie Anthony Quinn.|Crique rocheuse et thermes historiques, pour se baigner et découvrir le lieu.|Petite baie sous Lindos avec deux plages. La place est limitée en été.|Plage de sable abritée près de Haraki, adaptée aux familles.|Longue plage de galets et de sable. L’eau peut devenir vite profonde.|Faites du snorkeling le matin, puis rejoignez Ladiko à pied.|Passez la matinée sur le sable, puis déjeunez à Kolymbia.|Vérifiez le vent, visitez le banc de sable et arrêtez-vous à Kattavia au retour.
it|Spiaggia cittadina vicino all’acquario per una nuotata tra una visita e l’altra.|Lunga spiaggia turistica con bar, lettini e sport acquatici.|Piccola baia di sabbia e rocce vicino ad Anthony Quinn.|Baia rocciosa con terme storiche, ideale per nuotare e ammirare l’architettura.|Piccola baia sotto Lindos con due spiagge. In estate lo spazio è limitato.|Spiaggia sabbiosa riparata vicino ad Haraki, adatta a una gita in famiglia.|Lunga spiaggia di sabbia e ciottoli. L’acqua può diventare presto profonda.|Fai snorkeling al mattino e prosegui a piedi verso Ladiko.|Passa la mattina sulla sabbia e pranza a Kolymbia.|Controlla il vento, visita la lingua di sabbia e fermati a Kattavia al ritorno.
es|Playa urbana junto al acuario para bañarse entre visitas.|Playa turística larga con cafeterías, tumbonas y deportes acuáticos.|Cala pequeña de arena y rocas cerca de la bahía de Anthony Quinn.|Cala rocosa con termas históricas para nadar y admirar la arquitectura.|Pequeña bahía bajo Lindos con dos playas. En verano hay poco espacio.|Playa de arena resguardada cerca de Haraki, ideal para una salida familiar.|Playa larga de arena y guijarros. El fondo puede descender rápidamente.|Haz snorkel por la mañana y sigue a pie hasta Ladiko.|Pasa la mañana en la arena y ve a comer a Kolymbia.|Consulta el viento, visita la lengua de arena y para en Kattavia al regreso.
el|Παραλία της πόλης κοντά στο ενυδρείο για μια βουτιά ανάμεσα στις επισκέψεις.|Μεγάλη οργανωμένη παραλία με καφέ, ξαπλώστρες και θαλάσσια σπορ.|Μικρός όρμος με άμμο και βράχια δίπλα στον κόλπο Άντονι Κουίν.|Βραχώδης όρμος με ιστορικά λουτρά για μπάνιο και αρχιτεκτονική.|Μικρός κόλπος κάτω από τη Λίνδο με δύο παραλίες. Το καλοκαίρι ο χώρος είναι περιορισμένος.|Προφυλαγμένη αμμώδης παραλία κοντά στο Χαράκι για οικογενειακή εκδρομή.|Μεγάλη παραλία με βότσαλα και άμμο. Τα νερά μπορεί να βαθαίνουν απότομα.|Κάντε σνόρκελινγκ το πρωί και συνεχίστε με τα πόδια στο Λαδικό.|Περάστε το πρωί στην άμμο και πηγαίνετε για φαγητό στα Κολύμπια.|Ελέγξτε τον άνεμο, δείτε τη λωρίδα άμμου και σταματήστε στην Κατταβιά στην επιστροφή.
nl|Stadsstrand bij het aquarium voor een duik tussen bezienswaardigheden door.|Lang toeristenstrand met cafés, ligbedden en watersport.|Kleine baai met zand en rotsen vlak bij Anthony Quinn Bay.|Rotsachtige baai bij de historische thermen, voor zwemmen en architectuur.|Kleine baai onder Lindos met twee stranden. In de zomer is de ruimte beperkt.|Beschut zandstrand bij Haraki, geschikt voor gezinnen.|Lang strand met kiezels en zand. Het kan snel diep worden.|Snorkel in de ochtend en wandel daarna naar Ladiko.|Breng de ochtend op het zand door en lunch in Kolymbia.|Controleer de wind, bezoek de zandbank en stop op de terugweg in Kattavia.
sv|Stadsstrand nära akvariet för ett dopp mellan sevärdheterna.|Lång semesterstrand med kaféer, solstolar och vattensporter.|Liten vik med sand och klippor nära Anthony Quinn Bay.|Klippig vik vid de historiska baden med bad och arkitektur.|Liten vik nedanför Lindos med två stränder. På sommaren är det ont om plats.|Skyddad sandstrand nära Haraki, bra för familjeutflykter.|Lång strand med klappersten och sand. Det kan snabbt bli djupt.|Snorkla på morgonen och gå sedan till Ladiko.|Tillbringa förmiddagen på sanden och ät lunch i Kolymbia.|Kontrollera vinden, besök sandbanken och stanna i Kattavia på hemvägen.
da|Bystrand ved akvariet til en dukkert mellem seværdighederne.|Lang feriestrand med caféer, liggestole og vandsport.|Lille bugt med sand og klipper nær Anthony Quinn Bay.|Klippebugt ved de historiske bade, hvor du kan svømme og se arkitekturen.|Lille bugt under Lindos med to strande. Om sommeren er der begrænset plads.|Beskyttet sandstrand nær Haraki, velegnet til en familietur.|Lang strand med småsten og sand. Vandet kan hurtigt blive dybt.|Snorkl om morgenen, og gå derefter til Ladiko.|Tilbring formiddagen på sandet, og spis frokost i Kolymbia.|Tjek vinden, besøg sandbanken, og gør stop i Kattavia på hjemvejen.
no|Bystrand nær akvariet for en dukkert mellom severdighetene.|Lang feriestrand med kafeer, solsenger og vannsport.|Liten bukt med sand og klipper nær Anthony Quinn Bay.|Klippebukt ved de historiske badene for svømming og arkitektur.|Liten bukt nedenfor Lindos med to strender. Det er begrenset plass om sommeren.|Skjermet sandstrand nær Haraki, fin for familieturer.|Lang strand med småstein og sand. Det kan raskt bli dypt.|Snorkle om morgenen og gå deretter til Ladiko.|Tilbring formiddagen på sandstranden og spis lunsj i Kolymbia.|Sjekk vinden, besøk sandbanken og stopp i Kattavia på hjemveien.
fi|Kaupunkiranta akvaarion lähellä, sopiva uintitauolle nähtävyyksien välissä.|Pitkä lomaranta, jolla on kahviloita, aurinkotuoleja ja vesiurheilua.|Pieni hiekka- ja kalliolahti Anthony Quinnin lahden vieressä.|Kallioinen poukama ja historiallinen kylpylä, jossa yhdistyvät uinti ja arkkitehtuuri.|Pieni lahti Lindoksen alapuolella ja kaksi rantaa. Kesällä tilaa on vähän.|Suojaisa hiekkaranta lähellä Harakia, hyvä valinta perheelle.|Pitkä pikkukivi- ja hiekkaranta. Vesi voi syventyä nopeasti.|Snorklaa aamulla ja kävele sitten Ladikoon.|Vietä aamupäivä hiekkarannalla ja lounasta Kolymbiassa.|Tarkista tuuli, käy hiekkasärkällä ja pysähdy paluumatkalla Kattaviassa.
pl|Miejska plaża przy akwarium na kąpiel między zwiedzaniem.|Długa plaża kurortowa z kawiarniami, leżakami i sportami wodnymi.|Mała zatoka z piaskiem i skałami obok zatoki Anthony’ego Quinna.|Skalista zatoka i zabytkowe termy, idealne na kąpiel i zwiedzanie.|Mała zatoka pod Lindos z dwiema plażami. Latem jest mało miejsca.|Osłonięta piaszczysta plaża koło Haraki, dobra na rodzinny wypad.|Długa plaża z kamykami i piaskiem. Dno może szybko opadać.|Rano ponurkuj z maską, a potem przejdź pieszo do Ladiko.|Spędź poranek na piasku, a na obiad pojedź do Kolymbii.|Sprawdź wiatr, odwiedź mierzeję i w drodze powrotnej zatrzymaj się w Kattavii.
cs|Městská pláž u akvária nabízí koupání mezi návštěvami památek.|Dlouhá pláž s kavárnami, lehátky a vodními sporty.|Malá písčito-skalnatá zátoka u zátoky Anthonyho Quinna.|Skalnatá zátoka a historické lázně pro koupání i obdivování architektury.|Malá zátoka pod Lindosem se dvěma plážemi. V létě je tu málo místa.|Chráněná písečná pláž u Haraki vhodná pro rodinný výlet.|Dlouhá oblázková a písečná pláž. Dno může rychle klesat.|Ráno si zašnorchlujte a pak dojděte pěšky do Ladika.|Stravte dopoledne na písku a poobědvejte v Kolymbii.|Zkontrolujte vítr, navštivte písečnou kosu a cestou zpět se zastavte v Kattavii.
hu|Városi strand az akvárium mellett, egy gyors fürdőzésre a városnézés közben.|Hosszú üdülőstrand kávézókkal, napágyakkal és vízi sportokkal.|Kis homokos-sziklás öböl az Anthony Quinn-öböl mellett.|Sziklás öböl történelmi fürdővel, úszáshoz és az építészet felfedezéséhez.|Kis öböl Lindosz alatt két stranddal. Nyáron kevés a hely.|Védett homokos strand Haraki közelében, családi kirándulásra.|Hosszú, kavicsos-homokos strand. A víz hamar mélyülhet.|Reggel sznorkelezz, majd sétálj át Ladikóba.|Töltsd a délelőttöt a homokos parton, majd ebédelj Kolymbiában.|Ellenőrizd a szelet, nézd meg a homokpadot, majd hazafelé állj meg Kattaviában.
""".strip().splitlines())}


def beach_directions(name, label):
    url = "https://www.google.com/maps/dir/?" + urlencode({"api": 1, "destination": name + ", Rhodes"})
    return '<a class="beach-directions" href="%s" target="_blank" rel="noopener">%s</a>' % (esc(url), esc(label))


BEACH_DIRECTORY_LABELS = {row[0]: row[1:] for row in (line.split("|") for line in """
en|10 best beaches in Rhodes|All beaches in Rhodes|List source
he|10 החופים הטובים ביותר ברודוס|כל החופים ברודוס|מקור הרשימה
de|Die 10 besten Strände auf Rhodos|Alle Strände auf Rhodos|Quelle der Liste
fr|Les 10 meilleures plages de Rhodes|Toutes les plages de Rhodes|Source de la liste
it|Le 10 migliori spiagge di Rodi|Tutte le spiagge di Rodi|Fonte dell’elenco
es|Las 10 mejores playas de Rodas|Todas las playas de Rodas|Fuente de la lista
el|Οι 10 καλύτερες παραλίες της Ρόδου|Όλες οι παραλίες της Ρόδου|Πηγή της λίστας
nl|De 10 beste stranden op Rhodos|Alle stranden op Rhodos|Bron van de lijst
sv|De 10 bästa stränderna på Rhodos|Alla stränder på Rhodos|Källa för listan
da|De 10 bedste strande på Rhodos|Alle strande på Rhodos|Kilde til listen
no|De 10 beste strendene på Rhodos|Alle strender på Rhodos|Kilde for listen
fi|Rodoksen 10 parasta rantaa|Kaikki Rodoksen rannat|Luettelon lähde
pl|10 najlepszych plaż na Rodos|Wszystkie plaże na Rodos|Źródło listy
cs|10 nejlepších pláží na Rhodu|Všechny pláže na Rhodu|Zdroj seznamu
hu|Rodosz 10 legjobb strandja|Rodosz összes strandja|A lista forrása
""".strip().splitlines())}

# Use the international place name for navigation and local forms where applicable.
RHODES_BEACH_DIRECTORY = tuple(line.split("|") for line in """
Afandou Beach|אפאנדו|Αφάντου
Agathi Beach|אגאתי|Αγάθη
Anthony Quinn Bay|מפרץ אנתוני קווין|Άντονι Κουίν
Asklipio Beach|אסקליפיו|Ασκληπιείο
Faliraki Beach|פליראקי|Φαληράκι
Fourni Beach|פורני|Φούρνοι
Gennadi Beach|גנאדי|Γεννάδι
Glyfada Beach|גליפאדה|Γλυφάδα
Glystra Beach|גליסטרה|Γλύστρα
Gournes Beach|גורנס|Γούρνες
Haraki Beach|חראקי|Χαράκι
Ialyssos Beach|יאליסוס|Ιαλυσός
Ixia Beach|איקסיה|Ιξιά
Kalathos Beach|קלאתוס|Κάλαθος
Kallithea Springs|קליתאה|Καλλιθέα
Katsouni Beach|קטסוני|Κατσούνι
Kiotari Beach|קיוטארי|Κιοτάρι
Kolymbia Beach|קולימביה|Κολύμπια
Ladiko Beach|לדיקו|Λαδικό
Lardos Beach|לארדוס|Λάρδος
Lindos Beach|חוף לינדוס|Παραλία Λίνδου
Pefki Beach|פפקי|Πεύκοι
Prasonisi Beach|פראסוניסי|Πρασονήσι
Elli Beach|אלי|Έλλη
St Paul's Bay|מפרץ סנט פול|Άγιος Παύλος
Stegna Beach|סטגנה|Στεγνά
Traganou Beach|טראגאנו|Τραγανού
Tsambika Beach|צמביקה|Τσαμπίκα
Vagies Beach|ואייס|Βαγιές
Vlycha Beach|וליכה|Βλυχά
""".strip().splitlines())


DIRECTORY_PHOTOS = {
    'Fourni Beach': ('4/41', 'FourniApolakkias.jpg', None, 'Sylva-ae', 'by-sa/4.0'),
    'Gennadi Beach': ('1/11', 'Παραλία_Γενναδίου.jpg', None, 'ElenaDAF', 'by-sa/4.0'),
    'Glystra Beach': ('7/78', 'Glystra_Beach,_September_2023,_Rhodes_(01).jpg', None, 'Jana Sekyrová', 'by-sa/4.0'),
    'Haraki Beach': ('b/b9', 'Haraki,_Rhodes.JPG', None, 'Faceofjoe', 'by-sa/3.0'),
    'Ialyssos Beach': ('1/18', 'Ialyssos_tengerpartja_-_Beach_of_Ialyssos_-_panoramio.jpg', None, 'El Nino', 'by-sa/3.0'),
    'Ixia Beach': ('0/08', 'Ixia_beach_Rhodes_Greece_1.jpg', None, 'Norbert Nagel, Mörfelden-Walldorf, Germany', 'by-sa/3.0'),
    'Kalathos Beach': ('0/03', 'Beach_atrium03.JPG', None, 'User:Piotrus', 'by-sa/3.0'),
    'Kiotari Beach': ('f/f5', 'Rhodes_-_Kiotari-01.jpg', None, 'Wayne77', 'by-sa/4.0'),
    'Kolymbia Beach': ('4/4f', 'Rhodos_Kolymbia_Beach_R01.jpg', None, 'Marc Ryckaert ( MJJR )', 'by/3.0'),
    'Lardos Beach': ('3/3e', 'Lardos_Beach_01.jpg', None, 'Xxlstier', 'by-sa/4.0'),
    'Pefki Beach': ('3/30', 'Pefkos_Overlook_2022-2.jpg', None, 'Melvilor', 'by-sa/4.0'),
    'Stegna Beach': ('8/8c', 'Stegna_beach._Rhodes,_Greece.jpg', None, 'Ввласенко', 'by-sa/3.0'),
    'Vlycha Beach': ('4/40', 'Vlycha_Beach_in_Vlycha_Bay_Rhodes_30_August_2017.jpg', None, 'Pjotr Mahhonin', 'by-sa/4.0'),
}

def beach_directory(lang, map_label, root):
    _, directory_label, source_label = BEACH_DIRECTORY_LABELS[lang]
    name_index = {"he": 1, "el": 2}.get(lang, 0)
    featured_names = ("Elli Beach", "Faliraki Beach", "Ladiko Beach", "Kallithea Springs",
                      "St Paul's Bay", "Agathi Beach", "Afandou Beach")
    photos = dict(zip(featured_names, BEACH_CARD_PHOTOS, strict=True))
    photos.update({
        name: ("", file, None, "", "")
        for name, file in (("Anthony Quinn Bay", "aqbay-800.webp"),
                           ("Tsambika Beach", "tsambika-800.webp"),
                           ("Prasonisi Beach", "prasonisi-800.webp"),
                           ("Lindos Beach", "lindos-800.webp"))
    })
    items = []
    for names in RHODES_BEACH_DIRECTORY:
        name = names[name_index]
        key = names[0]
        if key in DIRECTORY_PHOTOS:
            image, credit = beach_card_image(DIRECTORY_PHOTOS[key], name, root, 330)
        elif key in photos:
            image, credit = beach_card_image(photos[key], name, root)
        else:
            image, credit = "", ""
        items.append(
            '<li>%s<div><strong>%s</strong>%s%s</div></li>'
            % (image, esc(name), beach_directions(key, map_label), credit)
        )
    return (
        '<details id="beach-directory"><summary>%s (%d)</summary>'
        '<ul>%s</ul><p class="beach-directory-source"><a href="https://site.rhodes.gr/tourist-guide/beaches/?lang=en" '
        'target="_blank" rel="noopener">%s</a></p></details>'
        % (esc(directory_label), len(RHODES_BEACH_DIRECTORY), "".join(items), esc(source_label))
    )


BEACH_CARD_PHOTOS = (
    ("7/7e", "Elli_Beach_in_Rhodes.jpg", 535, "Burkhard Mücke", "by-sa/4.0"),
    ("8/8f", "Rhodos,_Faliraki,_beach_-_panoramio.jpg", 720, "vitsoft", "by/3.0"),
    ("4/4d", "Ladiko_beach._Rhodes,_Greece.jpg", 374, "Volodymyr Vlasenko", "by-sa/3.0"),
    ("", "kallithea-800.webp", 0, "", ""),
    ("2/2f", "StPauls_Bay_Lindos.jpg", 639, "Saffron Blaze", "by-sa/3.0"),
    ("e/e2", "Agathe_Beach,_Rhodos_Mai_2016.JPG", 720, "Kritzolina", "by-sa/4.0"),
    ("7/7b", "Afandou_Beach.jpg", 721, "User: Hombre at Wikivoyage Shared", "by-sa/3.0"),
)


def beach_card_image(photo, name, root, width=960):
    folder, filename, height, author, license_path = photo
    if not folder:
        return '<img src="%simg/%s" loading="lazy" decoding="async" alt="%s">' % (
            esc(root), esc(filename), esc(name)), ""
    file_url = quote(filename)
    image = 'https://thumb.wikimedia.org/wikipedia/commons/thumb/%s/%s/%dpx-%s' % (
        folder, file_url, width, file_url)
    source = "https://commons.wikimedia.org/wiki/File:" + file_url
    license_url = "https://creativecommons.org/licenses/" + license_path + "/"
    license_label = "CC " + license_path.upper().replace("/", " ")
    credit = (
        '<small class="beach-photo-credit"><a href="%s" target="_blank" rel="noopener">%s</a>'
        ' · <a href="%s" target="_blank" rel="noopener">%s</a></small>'
        % (esc(source), esc(author), esc(license_url), esc(license_label))
    )
    dimensions = ' width="%d" height="%d"' % (width, height) if height else ""
    return '<img src="%s"%s loading="lazy" decoding="async" alt="%s">' % (
        esc(image), dimensions, esc(name)), credit


def add_more_beaches(page, lang, root, labels, descriptions):
    _, _, map_label, *_ = labels
    title = BEACH_DIRECTORY_LABELS[lang][0]
    beaches = (
        ("Elli Beach", "חוף אלי", "Παραλία Έλλη"),
        ("Faliraki Beach", "חוף פליראקי", "Παραλία Φαληράκι"),
        ("Ladiko Beach", "חוף לדיקו", "Παραλία Λαδικό"),
        ("Kallithea Springs", "מעיינות קליתאה", "Πηγές Καλλιθέας"),
        ("St Paul’s Bay", "מפרץ סנט פול", "Κόλπος Αγίου Παύλου"),
        ("Agathi Beach", "חוף אגאתי", "Παραλία Αγάθη"),
        ("Afandou Beach", "חוף אפאנדו", "Παραλία Αφάντου"),
    )
    name_index = {"he": 1, "el": 2}.get(lang, 0)
    cards = []
    for names, description, photo in zip(beaches, descriptions, BEACH_CARD_PHOTOS, strict=True):
        name = names[name_index]
        image, credit = beach_card_image(photo, name, root)
        cards.append(
            '<article class="beach beach-extra">%s<div><h3>%s</h3><p>%s</p>%s%s</div></article>'
            % (image, esc(name), esc(description), beach_directions(names[0], map_label), credit)
        )

    def expand_section(match):
        body = re.sub(r'<h2[^>]*>.*?</h2>', '<h2>%s</h2>' % esc(title), match[2], count=1)
        grid_end = body.rfind("</div>")
        return (match[1] + body[:grid_end] + "".join(cards) + body[grid_end:]
                + beach_directory(lang, map_label, root) + match[3])

    return re.sub(r'(<section class="section wrap" id="beaches">)(.*?)(</section>)',
                  expand_section, page, count=1, flags=re.S)


def add_beach_trip_planner(page, lang, root, guide_slugs):
    labels = BEACH_LABELS[lang]
    descriptions = BEACH_DESCRIPTIONS[lang]
    _, _, map_label, guide_label, disclosure, compare_label, *activity_labels = labels
    cruise = "https://www.getyourguide.com/"
    beaches = (
        ("aqbay", "anthony-quinn-bay-beach-guide", "Anthony Quinn Bay",
         cruise + "en-gb/faliraki-l121400/faliraki-boat-trip-to-anthony-quinn-the-caves-with-drinks-t390582/", True),
        ("tsambika", "tsambika-beach-guide", "Tsambika Beach",
         cruise + "lindos-l46233/from-rhodes-city-full-day-boat-trip-to-lindos-t146745/", True),
        ("prasonisi", "prasonisi-beach-guide", "Prasonisi Beach",
         "https://www.kiteprasonisi.com/kitesurf-lessons-prasonisi-beginner", False),
    )
    for beach, activity_label, plan in zip(beaches, activity_labels, descriptions[7:], strict=True):
        image, slug, name, activity, affiliate = beach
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
            '<div class="beach-actions"><p>%s</p><a href="%s">%s</a>%s'
            '<a class="beach-booking" href="%s" target="_blank" rel="%s">%s</a>%s</div>'
            % (esc(plan), esc(href), esc(guide_label), beach_directions(name, map_label),
               esc(activity), rel, esc(activity_label), note)
        )
        pattern = r'(<article class="beach"><img src="(?:\.\./)?img/' + image + r'\.jpg"[^\n]*?</p>)(</div></article>)'
        page = re.sub(pattern, lambda m: m[1] + actions + m[2], page, count=1)

    page = add_more_beaches(page, lang, root, labels, descriptions[:7])

    if "best-beaches-in-rhodes" in guide_slugs:
        slug = "best-beaches-in-rhodes"
        prefix = "" if slug in RA.LANG_SLUGS.get(lang, ()) else root
        comparison = '<p class="beach-compare"><a href="%sguides/%s/">%s</a></p>' % (
            esc(prefix), slug, esc(compare_label))
        page = re.sub(r'(<section class="section wrap" id="beaches">.*?)(</section>)',
                      lambda m: m[1] + comparison + "\n  " + m[2], page, count=1, flags=re.S)

    styles = """<style>
      #beaches .beach img{display:block;height:auto;max-height:none;aspect-ratio:16/10}
      .beach .beach-actions{display:flex;align-items:center;flex-wrap:wrap;gap:.25rem .8rem;padding:.65rem 0 0}
      .beach-actions p{flex-basis:100%}
      .beach-actions a,.beach-extra .beach-directions{min-height:44px;display:inline-flex;align-items:center;
        color:var(--sea);font-weight:650;text-underline-offset:.2em}
      .beach-actions .beach-booking{background:var(--sea-tint);border-radius:999px;padding:.4rem .8rem}
      .beach-booking-disclosure,.beach .beach-photo-credit{font-size:.73rem;color:var(--muted)}
      .beach-photo-credit{display:block;font-weight:400}
      .beach-photo-credit a{color:inherit}
      #beach-directory{margin-block:1.4rem 0;border:1px solid currentColor;border-radius:12px;padding:.2rem .85rem}
      #beach-directory summary{cursor:pointer;font-weight:700;padding-block:.7rem}
      #beach-directory ul{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,16rem),1fr));
        gap:.15rem 1.25rem;padding:0;margin:.35rem 0}
      #beach-directory li{display:flex;align-items:flex-start;gap:.65rem;padding-block:.6rem;border-block-end:1px solid var(--line)}
      #beach-directory li img{width:76px;height:58px;object-fit:cover;border-radius:8px;flex:none}
      #beach-directory li div{min-width:0}
      #beach-directory .beach-directions{display:flex;align-items:center;min-height:36px;color:var(--sea)}
      #beach-directory .beach-photo-credit,.beach-directory-source{font-size:.72rem;color:var(--muted)}
      .beach-compare{margin-block:1rem 0;font-weight:650}
    </style>"""
    return page.replace("</head>", styles + "</head>", 1)


# Product pages are used where a specific experience was verified. The remaining
# links lead to the relevant Rhodes attraction or activity category.
RHODES_EXTRA_ACTIVITIES = (
    ('rhodes-l409/rhodes-stand-up-paddleboard-and-snorkeling-tour-t112099/', 'Paddleboard and snorkel by a sea cave', 'סאפ ושנורקל ליד מערה ימית', 'water', 'aqbay', 'Anthony Quinn Bay', 'מפרץ אנתוני קווין', 'Paddle along the coast, then stop to snorkel near a sea cave.', 'חתרו לאורך החוף ועצרו לשנורקל ליד מערה ימית.'),
    ('rhodes-l409/marmaris-half-day-sea-kayak-east-coast-of-rhodes-t71947/', 'Pirates Route sea kayaking tour', 'מסלול הפיראטים בקיאק ימי', 'water nature', 'kallithea', 'Kallithea coast', 'חוף קליתאה', 'Join a guided paddle along Rhodes’s east coast.', 'צאו לחתירה מודרכת לאורך החוף המזרחי של רודוס.'),
    ('rhodes-town-l121405/traganou-beach-yamaha-jet-ski-rental-t560412/', 'Jet ski rental at Traganou Beach', 'השכרת אופנוע ים בחוף טראגאנו', 'water', 'tsambika', 'Tsambika Beach', 'חוף צמביקה', 'Rent a Yamaha jet ski and get a briefing before you head out.', 'שכרו אופנוע ים של ימאהה וקבלו תדריך לפני היציאה.'),
    ('haraki-l160515/lindos-full-day-sailing-cruise-with-lunch-drinks-t1392372/', 'Full-day sailing cruise from Lindos', 'יום הפלגה מלינדוס', 'water daytrip', 'lindos', 'Lindos Bay', 'מפרץ לינדוס', 'Spend the day sailing with lunch and drinks included.', 'צאו ליום הפלגה הכולל ארוחת צהריים ושתייה.'),
    ('en-gb/dodecanese-l32326/rhodes-town-fishing-boat-trip-with-fish-meal-and-swim-stops-t460121/', 'Fishing boat trip with a meal and swim stops', 'שיט דיג עם ארוחה ועצירות שחייה', 'water', 'mandraki', 'Mandraki Harbour', 'נמל מנדרקי', 'Leave Rhodes Town on a fishing boat with a meal and stops to swim.', 'צאו מעיר רודוס בסירת דיג עם ארוחה ועצירות לשחייה.'),
    ('en-gb/faliraki-l121400/faliraki-boat-trip-to-anthony-quinn-the-caves-with-drinks-t390582/', 'Swim at Anthony Quinn Bay and the sea caves', 'שחייה במפרץ אנתוני קווין ובמערות הים', 'water', 'aqbay', 'Anthony Quinn Bay', 'מפרץ אנתוני קווין', 'Sail from Faliraki to Anthony Quinn Bay and the nearby sea caves.', 'צאו מפליראקי למפרץ אנתוני קווין ולמערות הים הסמוכות.'),
    ('lindos-l46233/rhodes-cruise-to-chalki-island-alimia-bay-dolphin-spot-t447664/', 'Chalki and Alimia Bay cruise', 'שיט לחאלקי ולמפרץ אלימיה', 'water nature', 'prasonisi', 'Prasonisi coastline', 'חוף פראסוניסי', 'Cruise to Chalki and Alimia Bay. Dolphin sightings depend on conditions.', 'הפליגו לחאלקי ולמפרץ אלימיה. תצפיות על דולפינים תלויות בתנאים.'),
    ('faliraki-l121400/rhodes-yacht-experience-swimming-cruise-including-transfer-t1218452/', 'Faliraki swimming cruise with transfer', 'שיט לשחייה מפליראקי עם הסעה', 'water nature', 'kallithea', 'Rocky Rhodes coastline', 'החוף הסלעי של רודוס', 'Join a yacht cruise with swim stops and check the transfer pickup options.', 'צאו לשיט עם עצירות לשחייה ובדקו את אפשרויות האיסוף.'),
    ('lindos-l46233/lindos-all-inclusive-3-hours-swimming-cruise-t627773/', 'Swim and snorkel cruise from Lindos or Pefkos', 'שיט שחייה ושנורקל מלינדוס או מפפקוס', 'water', 'stpaul', 'St Paul’s Bay', 'מפרץ סנט פול', 'Check the departure options for this swim and snorkel cruise.', 'בדקו את אפשרויות היציאה לשיט עם שחייה ושנורקל.'),
    ('rhodes-l409/rhodes-town-submarine-cruise-with-underwater-views-t157197/', 'Glass-bottom submarine cruise', 'שיט בצוללת תצפית עם רצפת זכוכית', 'water', 'elli', 'Elli Beach', 'חוף אלי', 'See the underwater scenery from the boat’s viewing area.', 'צפו בנוף התת־ימי דרך חלונות התצפית של הסירה.'),
    ('en-gb/kremasti-l175903/kremasti-rhodes-4x4-polaris-buggy-off-road-tour-t291850/', 'Off-road buggy tour from Kremasti', 'טיול באגי בשטח מקרמסטי', 'nature', 'prasonisi', 'Southern Rhodes coast', 'החוף הדרומי של רודוס', 'Head out from Kremasti on a guided off-road buggy route.', 'צאו מקרמסטי למסלול באגי מודרך בשטח.'),
    ('en-au/kremasti-l175903/rhodes-unforgettable-horseback-adventures-t697142/', 'Seaside horseback riding', 'רכיבה על סוסים ליד הים', 'nature', 'tsambika', 'Tsambika coast', 'חוף צמביקה', 'Check ride options near Kremasti and the requirements for novice riders.', 'בדקו אפשרויות רכיבה ליד קרמסטי ואת התנאים לרוכבים מתחילים.'),
    ('monolithos-l169644/monolithos-small-group-hike-and-sunset-at-monolithos-castle-t405430/', 'Sunset hike at Monolithos Castle', 'טיול הליכה בשקיעה במבצר מונוליתוס', 'nature', 'petaloudes', 'Valley of the Butterflies', 'עמק הפרפרים', 'Walk with a small group and enjoy the sunset from the area around the castle.', 'צאו להליכה בקבוצה קטנה וצפו בשקיעה באזור המבצר.'),
    ('lindos-l46233/lindos-experience-and-7-springs-with-escort-t418800/', 'Seven Springs and Lindos by bus', 'שבעת המעיינות ולינדוס באוטובוס', 'nature daytrip', 'springs', 'Seven Springs', 'שבעת המעיינות', 'Combine the wooded Seven Springs valley and time in Lindos on one bus trip.', 'שלבו את עמק שבעת המעיינות ואת לינדוס ביום טיול באוטובוס.'),
    ('rhodes-town-l121405/rhodes-nature-exploration-somellier-led-wine-tasting-tour-t1303006/', 'Filerimos, Butterfly Valley and wine tasting', 'פילרימוס, עמק הפרפרים וטעימות יין', 'nature history', 'walls', 'Stone walls in Rhodes', 'חומות האבן ברודוס', 'Visit Filerimos Hill and the Butterfly Valley on a tour with a wine tasting.', 'שלבו ביקור בגבעת פילרימוס ובעמק הפרפרים עם טעימות יין.'),
    ('embonas-l182414/rhodes-north-safari-hidden-paths-scenic-flavors-t439887/', 'North Rhodes safari and local flavours', 'ספארי בצפון רודוס עם טעימות מקומיות', 'nature daytrip', 'prasonisi', 'Prasonisi sandbar', 'לשון החול בפראסוניסי', 'Explore northern Rhodes on a guided safari with stops for local flavours.', 'גלו את צפון רודוס בספארי מודרך עם עצירות לטעימות מקומיות.'),
    ('rhodes-town-l121405/rhodes-palace-of-the-grand-master-ticket-and-audio-guide-t427057/', 'Grand Master’s Palace ticket with audio tour', 'כרטיס לארמון ראש מסדר האבירים עם הדרכה קולית', 'history', 'palace', 'Palace of the Grand Master', 'ארמון ראש מסדר האבירים', 'Visit the medieval palace with an electronic ticket and an audio tour.', 'בקרו בארמון מימי הביניים עם כרטיס דיגיטלי והדרכה קולית.'),
    ('rhodes-l409/guided-walking-tour-of-the-medieval-town-of-rhodes-t1351341/', 'Guided walk through the medieval city', 'סיור רגלי מודרך בעיר העתיקה', 'history family', 'knights', 'Street of the Knights', 'רחוב האבירים', 'Explore the medieval town on foot with a guide.', 'טיילו ברגל בעיר העתיקה עם מדריך.'),
    ('rhodes-l409/private-filerimos-hill-ancient-kamiros-kritinia-castle-to-t599410/', 'Private tour of Ancient Kamiros, Filerimos and Kritinia', 'סיור פרטי בקאמירוס, פילרימוס ומבצר קריטיניה', 'history daytrip', 'kamiros', 'Ancient Kamiros', 'קאמירוס העתיקה', 'Visit three historic sites on one private tour.', 'בקרו בשלושה אתרים היסטוריים באותו סיור פרטי.'),
    ('rhodes-town-l121405/rhodes-acropolis-kallithea-springs-and-old-town-tour-t1348573/', 'Rhodes Acropolis, Kallithea and Old Town tour', 'האקרופוליס של רודוס, קליתאה והעיר העתיקה', 'history', 'acropolis', 'Ancient columns on Rhodes', 'עמודים עתיקים ברודוס', 'Combine the Acropolis of Rhodes Town, Kallithea Springs and the Old Town.', 'שלבו את האקרופוליס של העיר רודוס, מעיינות קליתאה והעיר העתיקה.'),
    ('rhodes-town-l121405/rhodes-hop-on-hop-off-sightseeing-bus-tour-t289735/', 'Hop-on hop-off sightseeing bus in Rhodes Town', 'אוטובוס תיירים עם עלייה וירידה בתחנות בעיר רודוס', 'history family', 'knights', 'Street of the Knights', 'רחוב האבירים', 'Explore Rhodes Town by sightseeing bus with multilingual commentary.', 'טיילו בעיר רודוס באוטובוס תיירים עם הסברים בכמה שפות.'),
    ('rhodes-town-l121405/from-rhodes-cityevening-bus-trip-to-lindos-t552750/', 'Evening bus trip to Lindos', 'טיול ערב באוטובוס ללינדוס', 'history', 'lindos', 'Lindos Bay', 'מפרץ לינדוס', 'Visit Lindos in the evening and enjoy free time in the village.', 'בקרו בלינדוס בערב וקבלו זמן חופשי בכפר.'),
    ('epano-kalamonas-l190037/rhodes-farm-and-aquarium-tour-with-entry-tickets-included-t1330341/', 'Rhodes farm and aquarium tour with entry', 'סיור בחוות החיות ובאקווריום עם כרטיסי כניסה', 'family', 'aquarium', 'Rhodes Aquarium', 'האקווריום של רודוס', 'Visit the farm and aquarium on a single outing with entry tickets included.', 'בקרו בחווה ובאקווריום באותו טיול, עם כרטיסי כניסה כלולים.'),
    ('rhodes-l409/rhodes-farma-of-rhodes-petting-zoo-round-trip-bus-transfer-t1167326/', 'Round-trip bus transfer to Farma of Rhodes', 'הסעה הלוך ושוב לפארק החיות Farma of Rhodes', 'family nature', 'petaloudes', 'Wooded inland Rhodes', 'רודוס הירוקה', 'Book the ride to and from the animal park. Check entry pricing separately.', 'הזמינו הסעה לפארק החיות ובחזרה. בדקו בנפרד את מחיר הכניסה.'),
    ('faliraki-l121400/faliraki-hands-on-greek-cooking-class-with-a-local-host-t1163314/', 'Hands-on Greek cooking class in Faliraki', 'סדנת בישול יווני מעשית בפליראקי', 'food family', 'knights', 'Rhodes Old Town', 'העיר העתיקה של רודוס', 'Prepare Greek dishes with a local host in Faliraki.', 'הכינו מנות יווניות עם מארח מקומי בפליראקי.'),
    ('rhodes-l409/rhodes-island-round-tour-with-wine-olive-oil-honey-tasting-t1044296/', 'Island tour with wine, olive oil and honey tastings', 'סיור באי עם טעימות יין, שמן זית ודבש', 'food', 'lindos', 'Lindos village and bay', 'לינדוס והמפרץ', 'Tour Rhodes and sample three local products along the way.', 'טיילו ברודוס וטעמו שלושה מוצרים מקומיים לאורך המסלול.'),
    ('rhodes-l409/rhodes-boat-party-cruise-with-live-dj-t236117/', 'Faliraki boat party with a live DJ', 'מסיבת שיט מפליראקי עם די־ג׳יי', 'food', 'tsambika', 'East coast of Rhodes', 'החוף המזרחי של רודוס', 'Join a boat party departing from Faliraki.', 'הצטרפו למסיבת שיט שיוצאת מפליראקי.'),
    ('rhodes-town-l121405/rhodes-town-outdoor-yoga-at-grand-master-s-garden-t1003134/', 'Outdoor yoga at the Grand Master’s Garden', 'יוגה בחוץ בגן ראש מסדר האבירים', 'nature', 'walls', 'Rhodes Old Town walls', 'חומות העיר העתיקה של רודוס', 'Join an outdoor yoga session in Rhodes Town.', 'השתתפו בשיעור יוגה באוויר הפתוח בעיר רודוס.'),
    ('rhodes-l409/rhodes-explore-the-medieval-city-and-moat-on-trikkes-t276467/', 'New and medieval Rhodes on an electric Trikke', 'רודוס החדשה והעתיקה ברכב טרייק חשמלי', 'daytrip history', 'mandraki', 'Rhodes harbour', 'נמל רודוס', 'Explore the city and its medieval moat on a guided electric Trikke tour.', 'גלו את העיר ואת החפיר מימי הביניים בסיור מודרך על טרייק חשמלי.'),
    ('rhodes-l409/rhodes-old-town-harbour-private-photoshoot-t1332117/', 'Private Old Town and harbour photoshoot', 'סשן צילום פרטי בעיר העתיקה ובנמל', 'history family', 'mandraki', 'Mandraki Harbour', 'נמל מנדרקי', 'Book a private photographer for a session around Rhodes Old Town and the harbour.', 'הזמינו צילום פרטי בעיר העתיקה ובנמל רודוס.'),
)


ACTIVITY_PHOTOS = {
    "stpaul": BEACH_CARD_PHOTOS[4],
    "elli": BEACH_CARD_PHOTOS[0],
    "springs": ("2/2a", "Epta_Piges.jpg", 720, "Freak-Line-Community", "by-sa/4.0"),
    "palace": ("3/3b", "Rhodos,_Grand_Master_Palace.jpg", 489, "Georg Karl Ell", "by-sa/4.0"),
    "museum": ("5/5d", "Archaeological_Museum_of_Rhodes_(exterior)_01.jpg", 720, "Bernard Gagnon", "by-sa/4.0"),
    "kamiros": ("1/15", "Rhodes_-_Kamiros.jpg", 617, "roger4336", "by-sa/2.0"),
    "aquarium": ("0/0b", "Ph.Rhodes-Aquarium.jpg", 639, "Thanasis Christodoulou", "by-sa/4.0"),
}
ACTIVITY_FILTER_LABELS = dict(zip(
    (lang for lang, _ in LANGS),
    (
        ("Food & nightlife", "Family"), ("Essen & Nachtleben", "Familie"),
        ("Cuisine et sorties", "Famille"), ("Cibo e vita notturna", "Famiglia"),
        ("Gastronomía y vida nocturna", "Familia"), ("Eten en uitgaan", "Gezin"),
        ("Mat och nattliv", "Familj"), ("Mat og uteliv", "Familie"),
        ("Mad og natteliv", "Familie"), ("Ruoka ja yöelämä", "Perheet"),
        ("Jedzenie i życie nocne", "Rodzina"), ("Jídlo a noční život", "Rodiny"),
        ("Ételek és éjszakai élet", "Család"), ("Φαγητό και νυχτερινή ζωή", "Οικογένεια"),
        ("אוכל וחיי לילה", "משפחות"),
    ), strict=True,
))


def activity_booking_url(path, lang, group, index):
    if not re.fullmatch(r"(?:[a-z]{2}-[a-z]{2}/)?[a-z0-9-]+/[a-z0-9-]+-t[0-9]+/", path):
        raise ValueError(f"Expected a GetYourGuide product URL: {path}")
    return "https://www.getyourguide.com/" + path + "?" + urlencode({
        "partner_id": "UFE9XFV", "cmp": f"rhodes-{group}-{lang}-{index:02d}"
    })


def featured_booking_copy(tours, lang):
    """Match the featured descriptions to the specific products being sold."""
    copies = [dict(tour, lang=lang) for tour in tours]
    specific = {
        1: ("Speedboat day trip to Symi", "טיול יום בסירת מנוע מהירה לסימי",
            "Take a speedboat from Rhodes and spend free time exploring Symi.", "צאו בסירה מהירה מרודוס וקבלו זמן חופשי לטייל בסימי.", "Day trip", "טיול יום"),
        4: ("Lindos Acropolis entry ticket", "כרטיס כניסה לאקרופוליס של לינדוס",
            "Book admission to the Acropolis of Lindos, with an optional audio guide.", "הזמינו כניסה לאקרופוליס של לינדוס עם אפשרות למדריך קולי.", "Timed entry", "כניסה לפי שעה"),
        5: ("Rhodes safari with a driver", "ספארי ברודוס עם נהג",
            "Explore Rhodes by 4×4 with an experienced driver and pickup from selected southern resorts.", "צאו לטיול שטח עם נהג מנוסה ואיסוף מאזורי נופש נבחרים בדרום האי.", "Day trip", "טיול יום"),
        7: ("Introductory scuba dive with photos", "צלילת היכרות עם צילומים",
            "Try scuba diving with an instructor and check the pickup options.", "התנסו בצלילה עם מדריך ובדקו את אפשרויות האיסוף.", "Beginners", "למתחילים"),
    }
    for i, (en, he, desc_en, desc_he, time_en, time_he) in specific.items():
        copies[i] = (dict(t=he, d=desc_he, time=time_he, lang="he") if lang == "he"
                     else dict(t=en, d=desc_en, time=time_en, lang="en"))
    return copies


def add_rhodes_activities(page, lang, root, url, site, booking_label, originals):
    from urllib.parse import urljoin

    hebrew = lang == "he"
    text_lang = "he" if hebrew else "en"
    title = "פעילויות ואטרקציות ברודוס" if hebrew else "Things to do in Rhodes"
    cards, credits = [], {}
    entries = [
        {"@type": "ListItem", "position": i, "name": tour["t"], "url": f"{url}#rhodes-tour-{i}"}
        for i, tour in enumerate(originals, 1)
    ]
    for i, (path, en, he, categories, photo_key, alt_en, alt_he, desc_en, desc_he) in enumerate(RHODES_EXTRA_ACTIVITIES, 1):
        name, description, alt = (he, desc_he, alt_he) if hebrew else (en, desc_en, alt_en)
        href = activity_booking_url(path, lang, "activities", i)
        photo = ACTIVITY_PHOTOS.get(photo_key) or ("", photo_key + "-800.webp", None, "", "")
        image, credit = beach_card_image(photo, alt, root)
        if credit:
            credits[photo_key] = credit
        card_id = f"rhodes-activity-{i}"
        cards.append(
            '<a class="tour" id="%s" data-activity="%s" href="%s" target="_blank" rel="sponsored noopener">'
            '<div class="ph" lang="%s">%s</div><h3 lang="%s">%s</h3><p lang="%s">%s</p><span class="go">%s</span></a>'
            % (card_id, esc(categories), esc(href), text_lang, image, text_lang, esc(name),
               text_lang, esc(description), esc(booking_label))
        )
        src = html.unescape(re.search(r'src="([^"]+)"', image)[1])
        entries.append({"@type": "ListItem", "position": len(entries)+1,
                        "item": {"@type": "Thing", "name": name, "description": description,
                                 "url": f"{url}#{card_id}", "image": urljoin(site + "/", src)}})
    page = page.replace("<!-- EXTRA_TOURS -->", "".join(cards), 1)
    buttons = "".join(
        '<button class="chip" aria-pressed="false" data-f="%s">%s</button>' % (category, esc(label))
        for category, label in zip(("food", "family"), ACTIVITY_FILTER_LABELS[lang], strict=True)
    )
    page = re.sub(r'(<div class="chips" id="tour-filter"[^>]*>.*?)(</div>)',
                  lambda m: m[1] + buttons + m[2], page, count=1, flags=re.S)
    page = page.replace('    function renderTours() {', """    var featuredBookings = Array.from(toursBox.querySelectorAll('a[id^="rhodes-tour-"]')).map(function (card) {
      var title = card.querySelector('h3');
      return {href: card.href, t: title.textContent, lang: title.lang,
        d: card.querySelector('p').textContent, time: card.querySelector('.meta span').textContent};
    });
    function renderTours() {""", 1)
    page = page.replace('tt = get("tours")[i];', 'tt = featuredBookings[i];', 1)
    page = page.replace('        a.href = gyg(x.q);', '        a.href = tt.href;', 1)
    page = page.replace('        a.appendChild(el("h3", null, tt.t));\n        a.appendChild(el("p", null, tt.d));',
                        """        var tourTitle = el("h3", null, tt.t);
        var tourDescription = el("p", null, tt.d);
        tourTitle.lang = tourDescription.lang = tt.lang;
        a.appendChild(tourTitle);
        a.appendChild(tourDescription);""", 1)
    page = page.replace('      toursBox.textContent = "";', '''      var extraTours = toursBox.querySelectorAll("[data-activity]");
      toursBox.querySelectorAll(".tour:not([data-activity])").forEach(function (card) { card.remove(); });
      extraTours.forEach(function (card) {
        card.hidden = filter !== "all" && !card.dataset.activity.split(" ").includes(filter);
      });''', 1)
    page = page.replace('        toursBox.appendChild(a);', '''        a.id = "rhodes-tour-" + (i + 1);
        toursBox.insertBefore(a, extraTours[0] || null);''', 1)
    page = page.replace('      filter = b.dataset.f;', '      filter = b.dataset.f;\n      toursBox.scrollLeft = 0;', 1)
    schema = json.dumps({"@context": "https://schema.org", "@type": "ItemList",
                         "name": title, "url": url + "#do", "numberOfItems": len(entries),
                         "itemListElement": entries}, ensure_ascii=False).replace("</", "<\\/")
    page = page.replace("</head>", '<script type="application/ld+json">' + schema + '</script></head>', 1)
    credit_label = "קרדיטים לצילומים" if hebrew else "Photo credits"
    disclosure = "קישורי שותפים" if hebrew else "Affiliate links"
    notes = ('<p class="activity-disclosure" lang="%s">%s</p><details class="activity-credits" lang="%s">'
             '<summary>%s</summary>%s</details>' %
             (text_lang, esc(disclosure), text_lang, esc(credit_label), "".join(credits.values())))
    page = re.sub(r'(<section class="section wrap" id="do">.*?)(</section>)',
                  lambda m: m[1] + notes + m[2], page, count=1, flags=re.S)
    style = """<style>
      #tours [data-activity] img{display:block}
      #tours [data-activity]{scroll-margin-top:75px}
      .activity-disclosure,.activity-credits{color:var(--muted);font-size:.8rem;margin:.65rem 0 0}
      .activity-credits a{color:inherit}
      .activity-credits summary{cursor:pointer}
      main > #do,main > #flights{min-height:0;justify-content:flex-start}
      main > #flights{padding-block-start:clamp(24px,4vw,40px)}
    </style>"""
    return page.replace("</head>", style + "</head>", 1)


TOUR_EXTRA_LABELS = {row[0]: row[1:] for row in (line.split("|") for line in """
en|Street of the Knights|Welcome to the Street of the Knights. Look up at the stone facades and arched doorways. This cobbled street leads uphill towards the Palace of the Grand Master.|Elli Beach|We're at Elli Beach, where Rhodes Town meets the sea. Turn towards the water for the view, then look along the shore towards the aquarium. This is the last stop on our tour.
he|רחוב האבירים|ברוכים הבאים לרחוב האבירים. הביטו בחזיתות האבן ובפתחים המקושתים. הרחוב המרוצף עולה לכיוון ארמון ראש מסדר האבירים.|חוף אלי|הגענו לחוף אלי, במקום שבו העיר רודוס פוגשת את הים. הסתובבו לכיוון המים, ואז הביטו לאורך החוף לכיוון האקווריום. זו התחנה האחרונה בסיור שלנו.
el|Οδός των Ιπποτών|Καλώς ήρθατε στην Οδό των Ιπποτών. Κοιτάξτε τις πέτρινες προσόψεις και τις τοξωτές εισόδους. Ο λιθόστρωτος δρόμος ανηφορίζει προς το Παλάτι του Μεγάλου Μαγίστρου.|Παραλία Έλλη|Βρισκόμαστε στην παραλία Έλλη, εκεί όπου η πόλη της Ρόδου συναντά τη θάλασσα. Στρέψτε το βλέμμα προς το νερό και έπειτα κατά μήκος της ακτής προς το ενυδρείο. Αυτή είναι η τελευταία μας στάση.
fr|Rue des Chevaliers|Bienvenue dans la rue des Chevaliers. Levez les yeux vers les façades en pierre et les portes voûtées. Cette rue pavée monte vers le palais du Grand Maître.|Plage Elli|Nous voici à la plage Elli, là où la ville de Rhodes rejoint la mer. Regardez vers l’eau, puis suivez le rivage du regard en direction de l’aquarium. C’est notre dernière étape.
de|Ritterstraße|Willkommen in der Ritterstraße. Schauen Sie zu den steinernen Fassaden und den Torbögen hinauf. Die gepflasterte Straße führt bergauf zum Großmeisterpalast.|Elli-Strand|Wir sind am Elli-Strand, wo die Stadt Rhodos ans Meer grenzt. Blicken Sie aufs Wasser und dann am Ufer entlang in Richtung Aquarium. Das ist unser letzter Halt.
it|Via dei Cavalieri|Benvenuti in Via dei Cavalieri. Alzate lo sguardo verso le facciate in pietra e i portali ad arco. La strada lastricata sale verso il Palazzo del Gran Maestro.|Spiaggia di Elli|Siamo alla spiaggia di Elli, dove la città di Rodi incontra il mare. Guardate l’acqua, poi seguite con lo sguardo la costa verso l’acquario. È l’ultima tappa del tour.
es|Calle de los Caballeros|Bienvenidos a la calle de los Caballeros. Mirad las fachadas de piedra y las puertas arqueadas. Esta calle empedrada sube hacia el Palacio del Gran Maestre.|Playa de Elli|Estamos en la playa de Elli, donde la ciudad de Rodas se encuentra con el mar. Mirad hacia el agua y después seguid la costa con la vista hacia el acuario. Es la última parada del recorrido.
nl|Ridderstraat|Welkom in de Ridderstraat. Kijk omhoog naar de stenen gevels en de gebogen deuropeningen. Deze geplaveide straat loopt omhoog naar het Paleis van de Grootmeester.|Ellistrand|We zijn op het Ellistrand, waar Rhodos-stad aan zee ligt. Kijk eerst uit over het water en dan langs de kust richting het aquarium. Dit is onze laatste halte.
pl|Ulica Rycerzy|Witamy na ulicy Rycerzy. Spójrz na kamienne fasady i łukowate portale. Brukowana ulica prowadzi pod górę do Pałacu Wielkich Mistrzów.|Plaża Elli|Jesteśmy na plaży Elli, gdzie miasto Rodos styka się z morzem. Spójrz na wodę, a potem wzdłuż brzegu w stronę akwarium. To ostatni przystanek wycieczki.
cs|Ulice rytířů|Vítejte v ulici rytířů. Podívejte se na kamenné fasády a klenuté vchody. Dlážděná ulice stoupá k paláci velmistra.|Pláž Elli|Jsme na pláži Elli, kde město Rhodos sahá až k moři. Podívejte se na vodu a potom podél pobřeží směrem k akváriu. Tady naše prohlídka končí.
hu|A Lovagok utcája|Üdv a Lovagok utcájában! Nézd meg a kőhomlokzatokat és a boltíves kapukat. A macskaköves utca felfelé vezet a Nagymesteri palotához.|Elli strand|Az Elli strandon vagyunk, ahol Rodosz városa a tengerhez ér. Nézz a víz felé, majd kövesd a partot a tekinteteddel az akvárium irányába. Ez a túránk utolsó állomása.
sv|Riddargatan|Välkommen till Riddargatan. Titta upp på stenfasaderna och de välvda portarna. Den stenlagda gatan leder upp till stormästarens palats.|Elli-stranden|Vi är på Elli-stranden, där staden Rhodos möter havet. Titta ut över vattnet och följ sedan stranden med blicken mot akvariet. Det här är vårt sista stopp.
da|Riddergaden|Velkommen til Riddergaden. Se op på stenfacaderne og de buede døråbninger. Den brostensbelagte gade fører op til stormesterens palads.|Elli-stranden|Vi er på Elli-stranden, hvor Rhodos by møder havet. Kig ud over vandet og derefter langs kysten mod akvariet. Det er turens sidste stop.
no|Riddergaten|Velkommen til Riddergaten. Se opp på steinfasadene og de buede inngangene. Den brosteinsbelagte gaten går opp til stormesterens palass.|Elli-stranden|Vi er på Elli-stranden, der Rhodos by møter havet. Se ut over vannet og deretter langs kysten mot akvariet. Dette er siste stopp på turen.
fi|Ritarikatu|Tervetuloa Ritarikadulle. Katso kivisiä julkisivuja ja kaarevia oviaukkoja. Mukulakivikatu nousee kohti suurmestarin palatsia.|Ellin ranta|Olemme Ellin rannalla, jossa Rodoksen kaupunki kohtaa meren. Katso ensin merelle ja sitten rantaa pitkin kohti akvaariota. Tämä on kierroksen viimeinen pysähdys.
""".strip().splitlines())}


TOUR_EXTRA_STOPS = (
    {"embed": "https://www.google.com/maps/embed?pb=!4v1796480324060!6m8!1m7!"
              "1sCAoSFkNJSE0wb2dLRUlDQWdJQ0c4ZXpoUWc.!2m2!1d36.44504408077889!"
              "2d28.22628292056324!3f104!4f4!5f0.4", "x": 51, "y": 39},
    {"embed": "https://www.google.com/maps/embed?pb=!4v1796480330473!6m8!1m7!"
              "1sCAoSFkNJSE0wb2dLRUlDQWdJREU1ODJSYWc.!2m2!1d36.45501319118404!"
              "2d28.22184721052604!3f40!4f1!5f0.4", "x": 10, "y": 5, "coast": True},
)


def add_tour_extra_stops(tour):
    if "stations.splice(4, " in tour:
        return tour.replace("stations.splice(4, {", "stations.splice(4, 0, {", 1)
    with open(os.path.join(ROOT_DIR, "templates", "nikos-tour-en-extra.json"), encoding="utf-8") as fh:
        english_audio = json.load(fh)
    if len(english_audio) != len(TOUR_EXTRA_STOPS) or not all(english_audio):
        raise ValueError("English recordings must cover both new tour stops")

    def extend_clips(match):
        languages = json.loads(match[2])
        for lang, clips in languages.items():
            knights, knights_caption, elli, elli_caption = TOUR_EXTRA_LABELS[lang]
            clips["titles"].insert(4, knights)
            clips["titles"].append(elli)
            clips["captions"].insert(4, knights_caption)
            clips["captions"].append(elli_caption)
            clips["audio"].insert(4, english_audio[0] if lang == "en" else None)
            clips["audio"].append(english_audio[1] if lang == "en" else None)
        return match[1] + json.dumps(languages, ensure_ascii=False, separators=(",", ":"))

    tour, changed = re.subn(r'(<script id="clips" type="application/json">)([^\n]+)(?=</script>)',
                            extend_clips, tour, count=1)
    if not changed:
        raise ValueError("Tour captions were not found")
    definitions = (
        "\nstations.splice(4, 0, " + json.dumps(TOUR_EXTRA_STOPS[0]) + ");\n"
        + "stations.push(" + json.dumps(TOUR_EXTRA_STOPS[1]) + ");"
    )
    tour, changed = re.subn(r"^stations\.push\([^\n]+harbor:true\}\);$",
                            lambda m: m[0] + definitions, tour, count=1, flags=re.M)
    if not changed:
        raise ValueError("The Mandraki station was not found")
    return tour


OLD_TOWN_EXTRA_LABELS = {row[0]: row[1:] for row in (line.split("|") for line in """
en|Hippocrates Square|This is Hippocrates Square. Look for the fountain and the stone staircase. Socrates Street leads from here into the heart of the Old Town.|Marine Gate|We're outside the Marine Gate. Look up at the round towers framing the arch. Walk through the gate and you'll be back near Hippocrates Square.
he|כיכר היפוקרטס|זו כיכר היפוקרטס. חפשו את המזרקה ואת מדרגות האבן. רחוב סוקרטס יוצא מכאן אל לב העיר העתיקה.|שער הים|אנחנו מחוץ לשער הים. הביטו במגדלים העגולים שמשני צדי הקשת. מעבר בשער יחזיר אתכם לאזור כיכר היפוקרטס.
el|Πλατεία Ιπποκράτους|Αυτή είναι η πλατεία Ιπποκράτους. Αναζητήστε το σιντριβάνι και την πέτρινη σκάλα. Η οδός Σωκράτους οδηγεί από εδώ στην καρδιά της Παλιάς Πόλης.|Θαλασσινή Πύλη|Είμαστε έξω από τη Θαλασσινή Πύλη. Κοιτάξτε τους στρογγυλούς πύργους γύρω από την αψίδα. Περνώντας την πύλη, θα βρεθείτε ξανά κοντά στην πλατεία Ιπποκράτους.
fr|Place Hippocrate|Voici la place Hippocrate. Repérez la fontaine et l’escalier en pierre. La rue Socrate mène d’ici au cœur de la vieille ville.|Porte Marine|Nous sommes devant la porte Marine. Levez les yeux vers les tours rondes qui encadrent l’arche. En passant sous la porte, vous retrouverez les abords de la place Hippocrate.
de|Hippokratesplatz|Das ist der Hippokratesplatz. Suchen Sie den Brunnen und die Steintreppe. Von hier führt die Sokratesstraße ins Herz der Altstadt.|Meerestor|Wir stehen vor dem Meerestor. Blicken Sie zu den runden Türmen neben dem Torbogen hinauf. Durch das Tor gelangen Sie wieder in die Nähe des Hippokratesplatzes.
it|Piazza Ippocrate|Questa è piazza Ippocrate. Cercate la fontana e la scalinata in pietra. Da qui, via Socrate conduce nel cuore della città vecchia.|Porta Marina|Siamo davanti a Porta Marina. Alzate lo sguardo verso le torri rotonde ai lati dell’arco. Attraversando la porta tornerete nei pressi di piazza Ippocrate.
es|Plaza de Hipócrates|Esta es la plaza de Hipócrates. Buscad la fuente y la escalera de piedra. Desde aquí, la calle Sócrates lleva al corazón del casco antiguo.|Puerta Marina|Estamos frente a la Puerta Marina. Mirad las torres redondas que enmarcan el arco. Al cruzar la puerta volveréis a las inmediaciones de la plaza de Hipócrates.
nl|Hippocratesplein|Dit is het Hippocratesplein. Zoek de fontein en de stenen trap. Vanaf hier loopt de Sokratesstraat naar het hart van de oude stad.|Zeepoort|We staan voor de Zeepoort. Kijk omhoog naar de ronde torens naast de boog. Als je door de poort loopt, kom je weer in de buurt van het Hippocratesplein.
pl|Plac Hipokratesa|To plac Hipokratesa. Poszukaj fontanny i kamiennych schodów. Ulica Sokratesa prowadzi stąd do serca starego miasta.|Brama Morska|Jesteśmy przed Bramą Morską. Spójrz na okrągłe wieże po obu stronach łuku. Przechodząc przez bramę, wrócisz w okolice placu Hipokratesa.
cs|Hippokratovo náměstí|Toto je Hippokratovo náměstí. Najděte fontánu a kamenné schodiště. Sokratova ulice odtud vede do srdce starého města.|Mořská brána|Stojíme před Mořskou bránou. Podívejte se na kulaté věže kolem oblouku. Když branou projdete, vrátíte se do blízkosti Hippokratova náměstí.
hu|Hippokratész tér|Ez a Hippokratész tér. Keresd meg a szökőkutat és a kőlépcsőt. Innen vezet a Szókratész utca az óváros szívébe.|Tengeri kapu|A Tengeri kapu előtt állunk. Nézz fel a boltívet közrefogó kerek tornyokra. A kapun át visszajutsz a Hippokratész tér közelébe.
sv|Hippokratestorget|Det här är Hippokratestorget. Leta efter fontänen och stentrappan. Sokratesgatan leder härifrån in i hjärtat av gamla stan.|Havsporten|Vi står utanför Havsporten. Titta upp på de runda tornen som ramar in valvet. Genom porten kommer du tillbaka till området vid Hippokratestorget.
da|Hippokratespladsen|Dette er Hippokratespladsen. Find springvandet og stentrappen. Sokratesgaden fører herfra ind i hjertet af den gamle by.|Havporten|Vi står uden for Havporten. Kig op på de runde tårne omkring buen. Går du gennem porten, kommer du tilbage i nærheden af Hippokratespladsen.
no|Hippokratesplassen|Dette er Hippokratesplassen. Se etter fontenen og steintrappen. Sokratesgaten går herfra inn i hjertet av gamlebyen.|Sjøporten|Vi står utenfor Sjøporten. Se opp på de runde tårnene som rammer inn buen. Går du gjennom porten, kommer du tilbake i nærheten av Hippokratesplassen.
fi|Hippokrateen aukio|Tämä on Hippokrateen aukio. Etsi suihkulähde ja kiviportaat. Sokrateenkatu johtaa täältä vanhankaupungin sydämeen.|Meriportti|Olemme Meriportin ulkopuolella. Katso kaarta reunustavia pyöreitä torneja. Kun kuljet portista, palaat Hippokrateen aukion lähelle.
""".strip().splitlines())}


OLD_TOWN_EXTRA_STOPS = (
    (6, {"embed": "https://www.google.com/maps/embed?pb=!4v1796494962998!6m8!1m7!"
                  "1sCAoSFkNJSE0wb2dLRUlDQWdJRDJqNE9DTmc.!2m2!1d36.44368578225175!"
                  "2d28.22835313522087!3f240!4f0!5f0.4", "x": 72, "y": 72}),
    (8, {"embed": "https://www.google.com/maps/embed?pb=!4v1796494971029!6m8!1m7!"
                  "1sCAoSF0NJSE0wb2dLRUlDQWdJQ2U0YTNDNEFF!2m2!1d36.44411629258061!"
                  "2d28.22842157975559!3f193!4f10!5f0.4", "x": 75, "y": 59}),
)


def add_old_town_stops(tour, stops=OLD_TOWN_EXTRA_STOPS, translations=OLD_TOWN_EXTRA_LABELS,
                       audio_file="nikos-tour-en-old-town.json"):
    if f"stations.splice({stops[0][0]}, 0, " in tour:
        return tour
    with open(os.path.join(ROOT_DIR, "templates", audio_file), encoding="utf-8") as fh:
        recordings = json.load(fh)
    if len(recordings) != len(stops) or not all(recordings):
        raise ValueError("English narration is missing for the new Old Town stops")

    def extend_clips(match):
        languages = json.loads(match[2])
        for lang, clips in languages.items():
            labels = translations[lang]
            for i, (index, _) in enumerate(stops):
                title, caption = labels[i * 2:i * 2 + 2]
                clips["titles"].insert(index, title)
                clips["captions"].insert(index, caption)
                clips["audio"].insert(index, recordings[i] if lang == "en" else None)
        return match[1] + json.dumps(languages, ensure_ascii=False, separators=(",", ":"))

    tour, changed = re.subn(r'(<script id="clips" type="application/json">)([^\n]+)(?=</script>)',
                            extend_clips, tour, count=1)
    marker = "const content = JSON.parse(document.getElementById('clips').textContent);"
    if not changed or marker not in tour:
        raise ValueError("The immersive tour clip markup was not found")
    stations = "".join(f"stations.splice({index}, 0, {json.dumps(station)});\n"
                       for index, station in stops)
    return tour.replace(marker, stations + marker, 1)


HERITAGE_STOPS = (
    (3, {"embed": "https://www.google.com/maps/embed?pb=!4v1796495562413!6m8!1m7!"
                  "1sCAoSFkNJSE0wb2dLRUlDQWdJRDRvN1NGZUE.!2m2!1d36.44425269257358!"
                  "2d28.22386643388628!3f20!4f9!5f0.4", "x": 18, "y": 52}),
    (9, {"embed": "https://www.google.com/maps/embed?pb=!4v1796495573716!6m8!1m7!"
                  "1sCAoSF0NJSE0wb2dLRUlDQWdJQzR3TDd3cGdF!2m2!1d36.44285248790266!"
                  "2d28.22980465324002!3f262!4f0!5f0.4", "x": 81, "y": 88}),
)
HERITAGE_LABELS = {row[0]: row[1:] for row in (line.split("|") for line in """
en|Roloi Clock Tower|We are looking out from the Roloi Clock Tower. The dome and minaret mark the Suleiman Mosque we saw from street level. Turn slowly to see how the rooflines fit around the lanes below. If you visit in person, the tower viewpoint is reached by stairs.|Square of the Jewish Martyrs|This is the Square of the Jewish Martyrs in the old Jewish Quarter. Look for the seahorse fountain, then look around the square for the memorial to the Jewish residents deported during the Holocaust. Nearby lanes lead to the Kahal Shalom Synagogue.
he|מגדל השעון רולוי|אנחנו צופים על העיר ממגדל השעון רולוי. הכיפה והמינרט שייכים למסגד סולימאן, שראינו מגובה הרחוב. הסתובבו לאט כדי לראות איך הגגות מקיפים את הסמטאות. בביקור במקום עולים לתצפית במדרגות.|כיכר חללי היהודים|זו כיכר חללי היהודים שברובע היהודי העתיק. חפשו את מזרקת סוסוני הים ואת האנדרטה ליהודי רודוס שגורשו בשואה. בסמטאות הסמוכות נמצא בית הכנסת קהל שלום.
el|Πύργος του Ρολογιού|Από τον πύργο Ρολόι βλέπουμε τον τρούλο και τον μιναρέ του τζαμιού Σουλεϊμάν. Κοιτάξτε τις στέγες πάνω από τα σοκάκια. Η πρόσβαση στο σημείο θέας γίνεται με σκάλα.|Πλατεία Εβραίων Μαρτύρων|Αναζητήστε το σιντριβάνι με τους ιππόκαμπους και το μνημείο των Εβραίων της Ρόδου που εκτοπίστηκαν στο Ολοκαύτωμα. Η συναγωγή Καχάλ Σαλόμ βρίσκεται κοντά.
fr|Tour de l’Horloge Roloi|Du haut de la tour, repérez le dôme et le minaret de la mosquée de Soliman. Regardez les toits au-dessus des ruelles. On accède au belvédère par des escaliers.|Place des Martyrs juifs|Repérez la fontaine aux hippocampes et le mémorial des Juifs de Rhodes déportés pendant la Shoah. La synagogue Kahal Shalom se trouve à proximité.
de|Uhrturm Roloi|Vom Uhrturm aus sehen Sie die Kuppel und das Minarett der Süleyman-Moschee. Blicken Sie über die Dächer und Gassen. Zur Aussicht führt eine Treppe.|Platz der jüdischen Märtyrer|Suchen Sie den Seepferdchenbrunnen und das Denkmal für die im Holocaust deportierten Juden von Rhodos. Die Kahal-Shalom-Synagoge liegt in der Nähe.
it|Torre dell’orologio Roloi|Dalla torre si vedono la cupola e il minareto della moschea di Solimano. Osservate i tetti sopra i vicoli. Al punto panoramico si sale per le scale.|Piazza dei Martiri Ebrei|Cercate la fontana dei cavallucci marini e il memoriale degli ebrei di Rodi deportati durante la Shoah. La sinagoga Kahal Shalom è nelle vicinanze.
es|Torre del Reloj Roloi|Desde la torre se ven la cúpula y el minarete de la mezquita de Solimán. Mira los tejados por encima de las callejuelas. Al mirador se sube por escaleras.|Plaza de los Mártires Judíos|Busca la fuente de los caballitos de mar y el monumento a los judíos de Rodas deportados durante el Holocausto. La sinagoga Kahal Shalom está cerca.
nl|Klokkentoren Roloi|Vanuit de toren zie je de koepel en minaret van de Süleymanmoskee. Bekijk de daken boven de steegjes. Het uitzichtpunt is bereikbaar via een trap.|Plein van de Joodse Martelaren|Zoek de zeepaardjesfontein en het monument voor de Joodse inwoners van Rhodos die tijdens de Holocaust zijn gedeporteerd. De Kahal Shalom-synagoge ligt vlakbij.
pl|Wieża zegarowa Roloi|Z wieży widać kopułę i minaret meczetu Sulejmana. Przyjrzyj się dachom nad uliczkami. Na punkt widokowy prowadzą schody.|Plac Żydowskich Męczenników|Poszukaj fontanny z konikami morskimi i pomnika Żydów z Rodos deportowanych podczas Zagłady. Niedaleko znajduje się synagoga Kahal Szalom.
cs|Hodinová věž Roloi|Z věže uvidíte kupoli a minaret Sulejmanovy mešity. Rozhlédněte se po střechách nad uličkami. Na vyhlídku vedou schody.|Náměstí židovských mučedníků|Najděte fontánu s mořskými koníky a památník Židů z Rhodu deportovaných za holokaustu. Nedaleko stojí synagoga Kahal Šalom.
hu|Roloi óratorony|A toronyból látszik a Szulejmán-mecset kupolája és minaretje. Nézz körbe a sikátorok fölötti háztetőkön. A kilátóhoz lépcsők vezetnek.|A zsidó mártírok tere|Keresd meg a csikóhalas szökőkutat és a holokauszt idején deportált rodoszi zsidók emlékművét. A Kahal Salom zsinagóga a közelben található.
sv|Klocktornet Roloi|Från tornet ser du kupolen och minareten på Suleimanmoskén. Se ut över taken ovanför gränderna. Utsiktsplatsen nås via en trappa.|Judiska martyrernas torg|Leta efter sjöhästfontänen och minnesmärket över judarna från Rhodos som deporterades under Förintelsen. Kahal Shalom-synagogan ligger i närheten.
da|Klokketårnet Roloi|Fra tårnet kan du se kuplen og minareten på Suleimanmoskéen. Se ud over tagene og gyderne. Udsigten nås ad en trappe.|De Jødiske Martyrers Plads|Find søhestefontænen og mindesmærket for de jøder fra Rhodos, der blev deporteret under Holocaust. Kahal Shalom-synagogen ligger i nærheden.
no|Klokketårnet Roloi|Fra tårnet ser du kuppelen og minareten til Suleiman-moskeen. Se ut over takene og smugene. Du kommer til utsiktspunktet via en trapp.|De jødiske martyrenes plass|Se etter sjøhestfontenen og minnesmerket over jødene fra Rhodos som ble deportert under Holocaust. Kahal Shalom-synagogen ligger like ved.
fi|Roloin kellotorni|Tornista näkyvät Suleimanin moskeijan kupoli ja minareetti. Katsele kattoja ja kujia. Näköalapaikalle noustaan portaita.|Juutalaisten marttyyrien aukio|Etsi merihevossuihkulähde ja holokaustin aikana karkotettujen Rodoksen juutalaisten muistomerkki. Kahal Shalomin synagoga on lähellä.
""".strip().splitlines())}


def style_heritage_tour(tour):
    if 'id="tour-aegean-theme"' in tour:
        return tour
    theme = """
<style id="tour-aegean-theme">
#tour{--line:#b5cccf;--gold:#f1cd8a;background:#f7f1e5}
#tour>header{background:#102f46;color:#fff;border-bottom:1px solid #84bfca;box-shadow:none}
#tour .brand strong{font-family:Georgia,serif;font-weight:500}
#tour .brand a{color:#c8e8eb}
#tour>header .controls>*{background:#1c4860;color:#fff;border-color:#85b6c1}
#tour>header .controls button[aria-pressed=true]{background:#d8edeb;color:#102f46}
#tour>main{background:#102f46}
#intro{background:linear-gradient(0deg,#082c46f2 4%,#082c46bb 34%,transparent 85%)}
#intro #start{background:#f1cd8a;color:#142f43}
#tour>footer{color:#15384d;background:#f7f1e5;border-top:1px solid #b5cccf}
#tour footer h1{font-family:Georgia,serif;font-weight:500}
#tour #counter,#tour #status,#tour #timer{color:#34566b}
#tour footer button{background:#eef5f2;color:#15384d;border-color:#a0bfc3}
#tour #next:not(:disabled),#tour #route button[aria-current=true]{background:#1c5b70;color:#fff;border-color:#1c5b70;outline:none}
#tour #activity{background:#1c5b70;color:#fff}
#tour #route{gap:.45rem;scrollbar-color:#759ba5 transparent}
#tour #route button{scroll-margin-inline:.5rem}
#tour #route button:focus-visible,#tour>footer .controls button:focus-visible{outline:2px solid #15556d}
#tour .route-progress{width:100%;height:4px;display:block;margin:.3rem 0 .25rem;accent-color:#1c5b70}
#tour #seek{accent-color:#1c5b70}
#tour #offers small{color:#34566b}
#tour #narrator{background:#0e344be8;border-color:#86bacb}
@media(max-width:650px){
  #tour .route-progress{max-width:12rem}
  #tour #narrator{background:#103b52;color:#fff}
  #tour #route button{min-height:44px}
}
</style>
"""
    tour = tour.replace("</head>", theme + "</head>", 1)
    tour = tour.replace('<h1 id="title"></h1>', '<h1 id="title"></h1>'
                        '<progress id="route-progress" class="route-progress" aria-labelledby="counter"></progress>', 1)
    marker = "  byId('counter').textContent = (step + 1) + ' / ' + stations.length;"
    return tour.replace(marker, marker + """
  byId('route-progress').max = stations.length;
  byId('route-progress').value = step + 1;""", 1)


if __name__ == "__main__":
    build()
