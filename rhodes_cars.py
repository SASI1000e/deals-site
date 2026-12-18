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

    from rhodes_office import make_office_assets, make_car_cuts, make_mobile_hero
    make_mobile_hero(os.path.join(site_dir, "media", "rental"))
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
        tr = dict({k: v for k, v in tr.items() if v}, **EXTRA_TR.get(l, {}))
        lurl = "%s/%s/car-rental/" % (site.rstrip("/"), l)
        hl = localize(h, l, tr, url, lurl).replace("</head>", alts + "</head>", 1)
        if office:
            hl = add_office(hl, "../" + ASSETS, l)
        d = os.path.join(site_dir, l, "car-rental")
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(hl)
        urls.append(lurl)
    # car-type pages (convertible, 7–9 seater, automatic) for the languages that have their texts
    from rhodes_car_types import build_car_types
    urls += build_car_types(site, site_dir, [("en", url)] + [(l, "%s/%s/car-rental/" % (site.rstrip("/"), l)) for l in langs])
    return urls


# ---------------- translated car rental pages: /<lang>/car-rental/ ----------------
CAR_LANGS = ("he", "de", "fr", "it", "es", "nl", "sv", "no", "da", "fi", "pl", "cs", "hu", "el")
FOOT_TXT = {"he": "השכרת הרכב ב-Rhodes Travellers מסופקת על ידי חברת ההשכרה המקומית MY WAY Rent a Car.",
            "de": "Die Autovermietung auf Rhodes Travellers bietet das lokale Unternehmen MY WAY Rent a Car an.",
            "fr": "La location de voitures sur Rhodes Travellers est assurée par l’entreprise locale MY WAY Rent a Car.",
            "it": "Il noleggio auto su Rhodes Travellers è offerto dall’azienda locale MY WAY Rent a Car.",
            "es": "El alquiler de coches en Rhodes Travellers lo ofrece la empresa local MY WAY Rent a Car.",
            "nl": "Autohuur op Rhodes Travellers wordt verzorgd door het lokale bedrijf MY WAY Rent a Car.",
            "sv": "Biluthyrningen på Rhodes Travellers sköts av det lokala företaget MY WAY Rent a Car.",
            "no": "Bilutleien på Rhodes Travellers leveres av det lokale selskapet MY WAY Rent a Car.",
            "da": "Biludlejningen på Rhodes Travellers leveres af det lokale firma MY WAY Rent a Car.",
            "fi": "Rhodes Travellersin autonvuokrauksesta vastaa paikallinen yritys MY WAY Rent a Car.",
            "pl": "Wynajem samochodów na Rhodes Travellers zapewnia lokalna firma MY WAY Rent a Car.",
            "cs": "Půjčovnu aut na Rhodes Travellers zajišťuje místní firma MY WAY Rent a Car.",
            "hu": "A Rhodes Travellers autóbérlését a helyi MY WAY Rent a Car cég biztosítja.",
            "el": "Την ενοικίαση αυτοκινήτων στο Rhodes Travellers παρέχει η τοπική εταιρεία MY WAY Rent a Car."}
# words the MY WAY dictionary leaves in English (filters, car badges) and the short perk under the car
EXTRA_TR = {
    "he": {"Any": "הכל", "Automatic": "אוטומטי", "Manual": "ידני", "Gearbox": "תיבת הילוכים", "Hybrid": "היברידי",
           "Convertible": "גג נפתח", "Compact": "קומפקטי", "Diesel": "דיזל", "Petrol": "בנזין", "Estate": "סטיישן",
           "Reply on WhatsApp": "מענה אישי בוואטסאפ", "Get a quote on WhatsApp": "קבלת הצעת מחיר בוואטסאפ", "70+ Google reviews": "יותר מ־70 ביקורות בגוגל",
           "Price varies with the season and the number of rental days": "משתנה לפי עונת התיירות ומספר ימי ההשכרה",
           "Passengers": "נוסעים", "Transmission": "תיבת הילוכים", "Select": "בחירה", "Reviews": "ביקורות", "Rhodes Travellers guide": "המדריך של Rhodes Travellers", "Main": "ראשי", "Rhodes Travellers sections": "מדורי Rhodes Travellers", "A MY WAY Mercedes Vito outside the MY WAY office near Rhodes Airport": "מרצדס ויטו של MY WAY מול משרד MY WAY ליד שדה התעופה של רודוס", "A MY WAY Toyota C-HR delivered to a hotel in Rhodes": "טויוטה C-HR של MY WAY שנמסרה במלון ברודוס"},
    "de": {"Any": "Egal", "Automatic": "Automatik", "Manual": "Schaltgetriebe", "Gearbox": "Getriebe", "Hybrid": "Hybrid",
           "Convertible": "Cabrio", "Compact": "Kompakt", "Diesel": "Diesel", "Petrol": "Benzin", "Estate": "Kombi",
           "Reply on WhatsApp": "Persönliche Antwort per WhatsApp", "Get a quote on WhatsApp": "Angebot per WhatsApp anfragen", "70+ Google reviews": "70+ Google-Bewertungen",
           "Price varies with the season and the number of rental days": "Abhängig von Reisesaison und Mietdauer",
           "Passengers": "Personen", "Transmission": "Getriebe", "Select": "Auswählen", "Reviews": "Bewertungen", "Rhodes Travellers guide": "Rhodes Travellers Reiseführer", "Main": "Hauptmenü", "Rhodes Travellers sections": "Bereiche von Rhodes Travellers", "A MY WAY Mercedes Vito outside the MY WAY office near Rhodes Airport": "Ein Mercedes Vito von MY WAY vor dem MY WAY Büro am Flughafen Rhodos", "A MY WAY Toyota C-HR delivered to a hotel in Rhodes": "Ein Toyota C-HR von MY WAY, geliefert an ein Hotel auf Rhodos"},
}
LANGNOTE = {"he": " (Customer language: Hebrew)", "de": " (Customer language: German)",
            "fr": " (Customer language: French)",
            "it": " (Customer language: Italian)",
            "es": " (Customer language: Spanish)",
            "nl": " (Customer language: Dutch)",
            "sv": " (Customer language: Swedish)",
            "no": " (Customer language: Norwegian)",
            "da": " (Customer language: Danish)",
            "fi": " (Customer language: Finnish)",
            "pl": " (Customer language: Polish)",
            "cs": " (Customer language: Czech)",
            "hu": " (Customer language: Hungarian)",
            "el": " (Customer language: Greek)"}
# bar and footer words for car-page languages that have no translated guides (those come from rhodes_articles.LOC);
# taken from each language's own pages on the site
CAR_LOC = {
    "fr": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – page d’accueil", "fb": "Rhodes Travellers sur Facebook", "nav_aria": "Rubriques", "places_nav": "Recommandés",
           "nav": ("Préparer son voyage", "Guides", "Vols", "Escapades", "Location de voitures", "Activités"),
           "legal": ("À propos", "Confidentialité", "Conditions d’utilisation", "Accessibilité")},
    "it": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – pagina iniziale", "fb": "Rhodes Travellers su Facebook", "nav_aria": "Sezioni", "places_nav": "Consigliati",
           "nav": ("Organizza il viaggio", "Guide", "Voli", "Fughe", "Noleggio auto", "Cosa fare"),
           "legal": ("Chi siamo", "Privacy", "Condizioni d’uso", "Accessibilità")},
    "es": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – página de inicio", "fb": "Rhodes Travellers en Facebook", "nav_aria": "Secciones", "places_nav": "Recomendados",
           "nav": ("Planifica tu viaje", "Guías", "Vuelos", "Escapadas", "Alquiler de coches", "Qué hacer"),
           "legal": ("Quiénes somos", "Privacidad", "Condiciones de uso", "Accesibilidad")},
    "nl": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – startpagina", "fb": "Rhodes Travellers op Facebook", "nav_aria": "Rubrieken", "places_nav": "Aanbevolen",
           "nav": ("Reisplanner", "Gidsen", "Vluchten", "Uitjes", "Autohuur", "Wat te doen"),
           "legal": ("Over ons", "Privacy", "Gebruiksvoorwaarden", "Toegankelijkheid")},
    "sv": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – startsida", "fb": "Rhodes Travellers på Facebook", "nav_aria": "Avsnitt", "places_nav": "Rekommenderat",
           "nav": ("Reseplanerare", "Guider", "Flyg", "Kortresor", "Hyrbil", "Upplevelser"),
           "legal": ("Om oss", "Integritet", "Användarvillkor", "Tillgänglighet")},
    "no": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – forside", "fb": "Rhodes Travellers på Facebook", "nav_aria": "Seksjoner", "places_nav": "Anbefalt",
           "nav": ("Reiseplanlegger", "Guider", "Fly", "Kortferier", "Leiebil", "Opplevelser"),
           "legal": ("Om oss", "Personvern", "Bruksvilkår", "Tilgjengelighet")},
    "da": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – forside", "fb": "Rhodes Travellers på Facebook", "nav_aria": "Sektioner", "places_nav": "Anbefalet",
           "nav": ("Rejseplanlægger", "Guides", "Fly", "Kortferier", "Billeje", "Oplevelser"),
           "legal": ("Om os", "Privatliv", "Brugsvilkår", "Tilgængelighed")},
    "fi": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – etusivu", "fb": "Rhodes Travellers Facebookissa", "nav_aria": "Osiot", "places_nav": "Suositellut",
           "nav": ("Matkasuunnittelija", "Oppaat", "Lennot", "Pikalomat", "Autonvuokraus", "Tekemistä"),
           "legal": ("Tietoa meistä", "Tietosuoja", "Käyttöehdot", "Saavutettavuus")},
    "pl": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – strona główna", "fb": "Rhodes Travellers na Facebooku", "nav_aria": "Sekcje", "places_nav": "Polecane",
           "nav": ("Planer podróży", "Przewodniki", "Loty", "Wypady", "Wynajem samochodów", "Atrakcje"),
           "legal": ("O nas", "Prywatność", "Warunki korzystania", "Dostępność")},
    "cs": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – domovská stránka", "fb": "Rhodes Travellers na Facebooku", "nav_aria": "Sekce", "places_nav": "Doporučujeme",
           "nav": ("Plánovač cesty", "Průvodce", "Letenky", "Výlety", "Půjčovna aut", "Zážitky"),
           "legal": ("O nás", "Ochrana soukromí", "Podmínky použití", "Přístupnost")},
    "hu": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – kezdőlap", "fb": "Rhodes Travellers a Facebookon", "nav_aria": "Rovatok", "places_nav": "Ajánlott",
           "nav": ("Útitervező", "Útikalauzok", "Repülőjegyek", "Kiruccanások", "Autóbérlés", "Programok"),
           "legal": ("Rólunk", "Adatvédelem", "Felhasználási feltételek", "Akadálymentesség")},
    "el": {"dir": "ltr", "own_a11y": False, "brand_aria": "Rhodes Travellers – αρχική σελίδα", "fb": "Το Rhodes Travellers στο Facebook", "nav_aria": "Ενότητες", "places_nav": "Προτεινόμενα",
           "nav": ("Σχεδιασμός ταξιδιού", "Οδηγοί", "Πτήσεις", "Αποδράσεις", "Ενοικίαση αυτοκινήτου", "Δραστηριότητες"),
           "legal": ("Σχετικά", "Απόρρητο", "Όροι χρήσης", "Προσβασιμότητα")},
}


def localize(h, lang, tr, en_url, url):
    """The English car page (one folder deep) -> /<lang>/car-rental/ (two folders deep), translated with tr."""
    import html as _h
    from rhodes_articles import LOC
    L = LOC[lang] if lang in LOC else CAR_LOC[lang]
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
#cars .cf-item{top:70%!important;width:min(46%,580px)!important}
#cars .cf-item img{filter:drop-shadow(0 16px 16px rgba(0,0,0,.35))}
@media (min-width:901px) and (max-width:1199px){#cars .cf-item{top:66%!important}}
#cars .st-nav{background:rgba(255,255,255,.85);backdrop-filter:blur(10px);border-color:rgba(255,255,255,.7)}
#cars .st-count{background:rgba(255,255,255,.88);backdrop-filter:blur(8px)}
#cars .st-info{padding:12px 22px 16px!important;border-top:0}
@media (max-width:900px){
 #cars .show{border-radius:22px}
 #cars .stage{height:360px!important}
 #cars .scene{--sw:max(100cqw,178.1cqh);--cx:.47;--ty:-.06}
 #cars .cf-item{top:69%!important;width:92%!important}
 #cars .st-info{padding:12px 14px 16px!important}
}
@media (prefers-reduced-motion:reduce){#cars .scene{animation:none}}
</style>"""

def add_office(h, media, lang):
    """Put the office photo behind the car picker. media = path to media/rental/."""
    def scene(cls):
        return ('<div class="scene%s" aria-hidden="true"><img class="bg" src="%soffice-front.webp" srcset="%soffice-front-s.webp 1100w, %soffice-front.webp 2000w" '
                'sizes="(max-width:900px) 600px, 1200px" alt="" decoding="async">'
                '</div>') % ((cls,) + (media,) * 3)
    a = '<div class="stage cf" id="stage">'
    if h.count(a) != 1:
        return h
    h = h.replace(a, a + '<div class="tint" aria-hidden="true"></div>', 1)   # showroom backdrop, no office photo
    h = h.replace("</head>", OFFICE_CSS + "</head>", 1)
    # the type / gearbox filters move onto the photo, so the section is shorter
    m = re.search(r'\n\s*<div class="pick">.*?</div></div>\s*</div>', h, re.S)
    tint = '<div class="tint" aria-hidden="true"></div>'
    if m and h.count(tint) == 1:
        pick = m.group(0).strip().replace('<div class="pick">', '<div class="pick on-cover">', 1)
        h = h[:m.start()] + h[m.end():]
        h = h.replace(tint, tint + pick, 1)
        h = h.replace("</head>", COVER_PICK_CSS + "</head>", 1)
    h = h.replace("</head>", SHOWROOM_CSS + "</head>", 1)
    h = h.replace("</body>", NAME_NEAR_JS + "</body>", 1)
    h = h.replace('<a href="#cars">', '<a href="#show">')   # lands on the showroom, which fits one screen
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
@media (min-width:901px){#cars .pick.on-cover{flex-wrap:wrap;justify-content:center;row-gap:2px}#cars .on-cover .chips{flex-wrap:wrap;justify-content:center}}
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
}
</style>"""


# ---------------- showroom: blue-white studio behind the cars, the car in focus, all in one screen ----------------
SHOWROOM_CSS = """<style id="showroom">
#cars .stage .tint{display:none!important}
#cars .stage{background:
 radial-gradient(ellipse 34% 46% at 50% 58%,rgba(255,255,255,.55),rgba(170,205,250,.25) 45%,rgba(255,255,255,0) 72%),
 radial-gradient(ellipse 55% 20% at 50% 86%,rgba(255,255,255,.95),rgba(255,255,255,0) 70%),
 linear-gradient(180deg,#0c3477 0%,#1a54ad 30%,#5f95df 54%,#cddff6 63%,#eef4fc 64%,#ffffff 100%)!important}
#cars .stage::before{content:'';position:absolute;inset:0;left:0;right:0;bottom:auto;height:auto;pointer-events:none;z-index:0;border-radius:0;
 background:repeating-linear-gradient(90deg,rgba(255,255,255,0) 0 11%,rgba(255,255,255,.10) 11% 11.4%);
 -webkit-mask:linear-gradient(180deg,#000 0 62%,transparent 62%);mask:linear-gradient(180deg,#000 0 62%,transparent 62%)}
#cars .stage::after{content:'';position:absolute;left:0;right:0;top:62%;bottom:auto;height:2px;border:0;border-radius:0;box-shadow:none;z-index:0;background:linear-gradient(90deg,transparent,rgba(255,255,255,.9),transparent)}
#cars .cf-item img{-webkit-box-reflect:below -6px linear-gradient(transparent 72%,rgba(255,255,255,.28))}
#cars .cf-item.side{opacity:.38!important;filter:blur(2.2px) saturate(.45) brightness(1.08)!important;scale:.86}
#cars .cf-item.side .cf-name{display:none!important}
#cars .thumbs{display:none!important}
#cars .cf-item:not(.side)::after{content:'';position:absolute;left:8%;right:8%;bottom:2%;height:9%;border-radius:50%;background:radial-gradient(ellipse at center,rgba(6,27,57,.38),rgba(6,27,57,0) 70%);z-index:-1;filter:blur(4px)}
#cars .cf-item:not(.side) .cf-name{opacity:1!important;visibility:visible!important;position:absolute!important;top:calc(var(--e,0) * 100% - 52px);left:50%!important;right:auto!important;transform:translateX(-50%)!important;background:none!important;border:0!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important;padding:0!important;color:#fff!important;font-size:2.1rem;font-weight:800;letter-spacing:-.01em;white-space:nowrap;text-shadow:0 2px 18px rgba(6,27,57,.35);text-align:center;pointer-events:none}
#cars .cf-item.side:not([style*="z-index: 8"]){opacity:0!important;pointer-events:none!important}
#cars .st-nav:focus:not(:focus-visible){outline:none!important;box-shadow:none!important;border-color:rgba(255,255,255,.7)!important}
@media (min-width:901px){
 #cars .pick.on-cover{flex-wrap:nowrap!important;gap:4px;padding:4px;border-radius:999px;background:rgba(255,255,255,.72);border:1px solid rgba(255,255,255,.8);box-shadow:0 12px 30px -14px rgba(6,27,57,.55),inset 0 1px 0 rgba(255,255,255,.9);max-width:calc(100% - 120px);top:16px}
 #cars .on-cover .chips{flex-wrap:nowrap!important;gap:0}
 #cars .on-cover .chips button{padding:7px 12px;font-size:.8rem;font-weight:700;border-radius:999px;color:#123a72;line-height:1.2;transition:background .2s,color .2s}
 #cars .on-cover .chips button:hover{background:rgba(31,95,191,.1)}
 #cars .on-cover .chips button[aria-pressed=true]{background:linear-gradient(180deg,#2a6fd6,#1550b0);color:#fff;box-shadow:0 4px 10px -4px rgba(21,80,176,.7)}
 #cars .on-cover .pick-row+.pick-row{border-inline-start:1px solid rgba(18,58,114,.18);padding-inline-start:4px;margin-inline-start:2px}
 #cars .stage{height:clamp(380px,calc(100svh - 322px),580px)!important}
 #cars .cf-item{top:65%!important;width:min(46%,580px,calc((100svh - 305px) * 1.05))!important}
 #cars .cf-item:not(.side) .cf-name{top:calc(var(--e,0) * 100% - 50px);font-size:clamp(1.5rem,calc((100svh - 305px) * .0042),2.1rem)}
}
@media (max-width:1199px) and (min-width:901px){#cars .on-cover .chips button{padding:6px 9px;font-size:.74rem}#cars .pick.on-cover,#cars .on-cover .chips{flex-wrap:wrap!important;justify-content:center}#cars .pick.on-cover{border-radius:18px}#cars .cf-item:not(.side) .cf-name{top:calc(var(--e,0) * 100% - 42px);font-size:1.45rem}}
@media (min-width:1200px){html[lang=el] #cars .on-cover .chips button{padding:7px 8px;font-size:.72rem}}
@media (max-width:900px){
 #cars .on-cover .chips button[aria-pressed=true]{background:linear-gradient(180deg,#2a6fd6,#1550b0);color:#fff}
 #cars .cf-item:not(.side) .cf-name{top:calc(var(--e,0) * 100% - 34px);font-size:1.15rem}
}
</style>"""


# the car pictures sit at the bottom of a 16:10 box, so a wide car leaves empty space on top:
# --e = that empty share, so the name above the car sits right over its roof
NAME_NEAR_JS = """<script>
(function(){var st=document.getElementById("stage");if(!st)return;
function set(){st.querySelectorAll(".cf-item").forEach(function(it){var im=it.querySelector("img"),n=it.querySelector(".cf-name");if(!im||!n)return;
 var f=function(){var r=im.naturalHeight/im.naturalWidth;if(r)n.style.setProperty("--e",Math.max(0,1-1.6*r).toFixed(3));};
 f();if(!n.dataset.e){n.dataset.e=1;im.addEventListener("load",f);}});}
set();new MutationObserver(set).observe(st,{childList:true});})();
</script>
"""

# ---------------- easier to ask for a price: perks by the buttons, a quote bar on phones ----------------
PERKS = ('<a class="si-rate" href="#reviews"><span class="si-stars" aria-hidden="true">★★★★★</span><b>4.8</b><span>70+ Google reviews</span></a>'
         '<ul class="si-perks"><li>Unlimited km</li><li>Free delivery</li><li>Reply on WhatsApp</li></ul>')
QUOTE_CSS = """<style id="quote-help">
.si-perks{list-style:none;margin:0 0 10px;padding:0;display:flex;flex-wrap:wrap;gap:4px 14px;font-size:.8rem;font-weight:700;color:#0b6b3a}
.si-perks li{display:flex;align-items:center;gap:5px;white-space:nowrap}
.si-perks li::before{content:"";width:14px;height:14px;flex-shrink:0;border-radius:50%;background:#16a34a url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12.5l4 4 8-9' fill='none' stroke='%23fff' stroke-width='3.2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/10px no-repeat}
.si-rate{display:inline-flex;align-items:center;gap:6px;margin:0 0 6px;font-size:.8rem;font-weight:700;color:#061b39;text-decoration:none}
.si-rate .si-stars{color:#f5a623;letter-spacing:1px;font-size:.85rem}
.si-rate b{font-weight:800}
.si-rate span:last-child{color:#5b6b80;text-decoration:underline;text-decoration-color:#c3d0e0;text-underline-offset:3px}
.si-rate:hover span:last-child{color:#0b4fb3}
@media (max-width:900px){
 #cars .sec-head .lead{display:none}
 #cars .sec-head{margin-bottom:12px}
 #cars .sec-head h2{margin-bottom:0}
 #cars .si-rate{justify-content:center;width:100%}
}
@media (min-width:901px){#cars .si-rate{margin:0}}
#cars .car-actions .btn.wa{padding:13px 24px;font-size:.98rem;box-shadow:0 10px 24px -10px rgba(22,128,61,.6)}
@media (max-width:900px){#cars .car-actions{display:flex}#cars .car-actions .btn.wa{flex:1;justify-content:center}}
#cars .cf-item .cf-name{transition:opacity .3s}
#cars .cf-item:not(.side) .cf-name{opacity:0;visibility:hidden}
@media (max-width:900px){
 #cars .st-info .st-specs{display:flex!important;flex-wrap:wrap;justify-content:center;gap:6px 16px;margin:4px 0 0}
 #cars .st-info .st-specs li{background:none;border:0;padding:0;border-radius:0;font-size:.82rem;gap:6px;flex:0 0 auto;white-space:nowrap}
 #cars .st-info .st-specs svg{width:17px;height:17px}
}
.top nav a{white-space:nowrap}
@media (max-width:1399px){.top nav{gap:16px}.top nav a:last-child{display:none}}
.price-why{display:block;margin-top:2px;font-size:.72rem;font-weight:600;color:#5b6b80;line-height:1.35}
@media (min-width:901px){
 #cars .st-info .si-c{flex-direction:column;align-items:center;gap:7px}
 #cars .si-perks{margin:0;justify-content:center;gap:2px 10px;font-size:.72rem;max-width:300px}
 #cars .si-perks li::before{width:12px;height:12px;background-size:8px}
}
@media (max-width:900px){
 #cars .st-info .si-c{order:1}
 #cars .st-info .st-specs{order:2}
 #cars .si-perks{justify-content:center}
  background:linear-gradient(135deg,#ffffff 0%,#eef5fe 50%,#d3e4fa 100%);box-shadow:0 12px 34px -8px rgba(6,27,57,.45);border:1px solid #c3d9f6;
  transform:translateY(140%);visibility:hidden;transition:transform .3s ease,visibility 0s .3s}
}
</style>"""
def add_quote_help(h):
    """Three short perks by the quote button, and the button right under the car name on phones."""
    n = h.count('<div class="si-c"><div class="car-actions">') + h.count('<div class=\\"si-c\\"><div class=\\"car-actions\\">')
    if not n:
        return h
    h = h.replace('<div class="si-c"><div class="car-actions">', '<div class="si-c">' + PERKS + '<div class="car-actions">')
    h = h.replace('<div class=\\"si-c\\"><div class=\\"car-actions\\">', '<div class=\\"si-c\\">' + PERKS.replace('"', '\\"') + '<div class=\\"car-actions\\">')
    # one button per car: the quote is asked for on WhatsApp, with the car already in the message
    h = re.sub(r'<button type="button" class="btn primary choose">Get a quote</button>(<a class="btn wa" [^>]*>)(<svg.*?</svg>)WhatsApp</a>',
               r'\1\2Get a quote on WhatsApp</a>', h)
    h = re.sub(r'<button type=\\"button\\" class=\\"btn primary choose\\">Get a quote<\\/button>(<a class=\\"btn wa\\" [^>]*>)(<svg.*?<\\/svg>)WhatsApp<\\/a>',
               r'\1\2Get a quote on WhatsApp<\\/a>', h)
    # why there is no fixed price, right under "Price on request"
    why = "Price varies with the season and the number of rental days"
    h = h.replace('<div class="price ask">Price on request</div>', '<div class="price ask">Price on request<small class="price-why">' + why + '</small></div>')
    h = h.replace('<div class=\\"price ask\\">Price on request<\\/div>', '<div class=\\"price ask\\">Price on request<small class=\\"price-why\\">' + why + '<\\/small><\\/div>')
    h = h.replace("</head>", QUOTE_CSS + "</head>", 1)
    return h
