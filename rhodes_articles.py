"""Renders the English Rhodes guide articles (templates/articles/*.md) into static pages.

Used by build_rhodes.py. Plain standard library: a small Markdown subset, booking
boxes ([[tours: ...]] etc.), Article/FAQ/Breadcrumb structured data.
"""
import html, json, os, re
from urllib.parse import urlencode

GROUP_URL = "https://www.facebook.com/groups/691281086357454"
FB_ICON = '<svg viewBox="0 0 24 24" width="34" height="34" aria-hidden="true" style="stroke:none"><circle cx="12" cy="12" r="11.4" fill="#fff" style="stroke:none"/><path fill="#0866FF" style="stroke:none" d="M24 12.07C24 5.41 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.04V9.41c0-3.02 1.8-4.7 4.54-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.5c-1.5 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.5h-2.8V24C19.62 23.1 24 18.1 24 12.07"/></svg>'
FB_SVG = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M24 12.07C24 5.41 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.04V9.41c0-3.02 1.8-4.7 4.54-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.5c-1.5 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.5h-2.8V24C19.62 23.1 24 18.1 24 12.07"/></svg>')
PHOTO_CREDITS = {
    "lindos.jpg": ("Ввласенко", "CC BY-SA 3.0", "Lindos._View_of_the_Acropolis_and_town_from_the_north-east._Rhodes,_Greece.jpg"),
    "acropolis.jpg": ("Bernard Gagnon", "CC BY-SA 3.0", "Acropolis_of_Lindos_02.jpg"),
    "symi.jpg": ("Jebulon", "CC0", "Symi_houses_Greece.jpg"),
    "knights.jpg": ("Julian Lupyan", "CC0", "Street_of_the_Knights,_Medieval_City_of_Rhodes,_Greece.jpg"),
    "aqbay.jpg": ("Pjotr Mahhonin", "CC BY-SA 4.0", "Anthony_Quinn_Beach_Anthony_Quinn_Bay_Rhodes_31_August_2024.jpg"),
    "prasonisi.jpg": ("Ввласенко", "CC BY-SA 3.0", "Peninsula_of_Prasonisi_and_Prasonisi_Kite_Beach._Rhodes,_Greece.jpg"),
    "mandraki.jpg": ("Jebulon", "CC0", "Saint_Nicolas_Fort_Rhodes_Harbour_night.jpg"),
    "tsambika.jpg": ("dronepicr", "CC BY 2.0", "Aerial_view_of_Tsambika_Monastery_and_Tsambika_Beach,_Rhodes,_Greece_(51698552836).jpg"),
    "kallithea.jpg": ("Georg Karl Ell", "CC BY-SA 4.0", "Rhodos,_Kallithea_Springs_02.jpg"),
    "petaloudes.jpg": ("INDALOMANIA", "CC BY-SA 3.0", "Petaloudes_-_butterflies_-_panoramio.jpg"),
    "walls.jpg": ("dronepicr", "CC BY 2.0", "City_walls_in_Rhodes_Old_Town,_Greece_(51699456245).jpg"),
    "hero-lindos-1600.jpg": ("Giles Laurent", "CC BY-SA 4.0", "1003_Acropolis_of_Lindos_in_Rhodes_Photo_by_Giles_Laurent.jpg"),
}
MARKER = "312658"
PROG = {"hotels": ("489655", "8645", "594"), "transfer": ("608671", "8919", "627"), "esim": ("608671", "8310", "541")}
_SVG = '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">%s</svg>'
# Lucide icons (ISC licence)
BOX_ICON = {
    "hotels": _SVG % '<path d="M2 20v-8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v8"/><path d="M4 10V6a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v4"/><path d="M12 4v6"/><path d="M2 18h20"/>',
    "tours": _SVG % '<path d="M22 18H2a4 4 0 0 0 4 4h12a4 4 0 0 0 4-4Z"/><path d="M21 14 10 2 3 14h18Z"/><path d="M10 2v16"/>',
    "flights": _SVG % '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
    "transfer": _SVG % '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
    "esim": _SVG % '<rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/>',
}
BOX_LABEL = {"tours": "Tours and day trips", "hotels": "Hotels", "flights": "Flights to Rhodes", "transfer": "Airport transfer", "esim": "Mobile data"}

esc = lambda s: html.escape(str(s), quote=True)

# Hebrew versions of the fixed texts on guide pages (English stays in the code below)
HE = {
    "box_label": {"tours": "סיורים וטיולי יום", "hotels": "מלונות", "flights": "טיסות לרודוס", "transfer": "הסעה משדה התעופה", "esim": "גלישה בחו\"ל"},
    "tours_desc": "השוו סיורים וביקורות. ברוב האפשרויות אפשר לבטל בחינם עד 24 שעות לפני.",
    "hotel_one": "מחירים עדכניים ב-%s לתאריכים שלכם.",
    "hotel_area": "השוו מלונות ב-%s עם מחירים עדכניים לתאריכים שלכם.",
    "transfer_desc": "מחיר קבוע, ונהג שמחכה לכם באולם הנוסעים הנכנסים עם השם שלכם.",
    "esim_desc": "חבילת גלישה ליוון שמתקינים לפני הטיסה. בלי חיובי נדידה.",
    "flights_desc": "חפשו בכל חברות התעופה מהשדה הקרוב אליכם, בחודש שתבחרו.",
    "flights_btn": "חיפוש טיסות לרודוס", "see_options": "לאפשרויות", "check_prices": "לבדיקת מחירים",
    "yes": "✓ כן", "no": "לא", "quick": "בקצרה", "toc": "במדריך הזה",
    "home": "מתכנן הטיול לרודוס", "guides": "מדריכים", "byline": "מאת קהילת Rhodes Travellers · עודכן %s",
    "more": "עוד מדריכים לרודוס", "photo": "צילום", "via": "דרך Wikimedia Commons",
    "index_title": "מדריכים לרודוס", "index_lede": "תשובות ברורות לשאלות שנשאלות כל יום בקבוצת Rhodes Travellers.",
    "index_desc": "מדריכים מעשיים לרודוס, יוון: איפה לישון, החופים הכי יפים, לינדוס, סימי, העיר העתיקה, השכרת רכב, טיולים עם ילדים ומתי לנסוע.",
}
HE.update({
    "name": "עברית", "dir": "rtl", "gyg": "he-il/", "og_locale": "he_IL", "place": "רודוס", "country": "יוון",
    "skip": "דילוג לתוכן הראשי", "brand_aria": "Rhodes Travellers – דף הבית", "nav_aria": "תפריט",
    "nav": ("מתכנן הטיול", "מדריכים", "טיסות", "יאללה לעוף", "השכרת רכב", "אטרקציות"),
    "legal": ("אודות", "פרטיות", "תנאי שימוש", "הצהרת נגישות", "פרסום באתר"), "own_a11y": True,
    "fb": "Rhodes Travellers בפייסבוק", "logo_alt": "הלוגו של Rhodes Travellers",
    "group": "בקבוצת Rhodes Travellers יש יותר מ-127,000 חברים שאוהבים את רודוס. הצטרפו לשיחה, שאלו שאלות ושתפו תמונות. יחד עם הקבוצה השנייה שלנו, WE LOVE – Rhodes, יותר מ-135,000 איש.",
    "join": "הצטרפו לקבוצה בפייסבוק", "advertise": "פרסום ושיתופי פעולה (מלונות, סיורים, מסעדות, שירותים): ",
    "affiliate": "חלק מהקישורים בעמוד הם קישורי שותפים. אם תזמינו דרכם, ייתכן שנקבל עמלה קטנה, בלי עלות נוספת עבורכם. זה עוזר לנו להמשיך להפעיל את הקבוצה. המחירים, הזמינות ותנאי הביטול נקבעים על ידי כל ספק; בדקו תמיד את הפרטים העדכניים לפני הנסיעה.",
    "head_extra": '<link rel="stylesheet" href="{r}fonts/fonts-he.css">',
    "style": ':root { --display: "Frank Ruhl Libre", serif; --text: "Heebo", system-ui, sans-serif; } .skip { left: auto; right: 12px; }',
    "car": ("השכרת רכב ברודוס", "השכרת רכב מומלצת", "לגלות את רודוס בקצב שלכם",
            "לינדוס, צמביקה, פרסוניסי וכפרי ההרים הרבה יותר קלים ברכב. MY WAY Rent a Car מוסרים את הרכב בחינם בשדה התעופה או במלון, להרבה רכבים אין פיקדון, ומזמינים בוואטסאפ מול אדם אמיתי.",
            "לרכבים", "תכננו טיול ברכב: 5 מסלולי נסיעה יפים ברודוס"),
})
DE = {
    "exp": "www.expedia.de",
    "name": "Deutsch", "dir": "ltr", "gyg": "de-de/", "og_locale": "de_DE", "place": "Rhodos", "country": "Griechenland",
    "box_label": {"tours": "Touren und Tagesausflüge", "hotels": "Hotels", "flights": "Flüge nach Rhodos", "transfer": "Flughafentransfer", "esim": "Mobile Daten"},
    "tours_desc": "Vergleiche Touren und Bewertungen. Die meisten kannst du bis 24 Stunden vorher kostenlos stornieren.",
    "hotel_one": "Aktuelle Preise für %s zu deinen Reisedaten.",
    "hotel_area": "Vergleiche Hotels in %s mit aktuellen Preisen zu deinen Reisedaten.",
    "transfer_desc": "Ein Festpreis und ein Fahrer, der mit deinem Namen in der Ankunftshalle wartet.",
    "esim_desc": "Mobile Daten für Griechenland, schon vor dem Abflug installiert. Keine Roaming-Gebühren.",
    "flights_desc": "Durchsuche alle Airlines ab deinem nächsten Flughafen, im Monat deiner Wahl.",
    "flights_btn": "Flüge nach Rhodos finden", "see_options": "Angebote ansehen", "check_prices": "Preise prüfen",
    "yes": "✓ Ja", "no": "Nein", "quick": "Kurz gesagt", "toc": "In diesem Guide",
    "home": "Rhodos-Reiseplaner", "guides": "Reiseführer", "byline": "Von der Rhodes-Travellers-Community · Aktualisiert am %s",
    "more": "Weitere Rhodos-Guides", "photo": "Foto", "via": "über Wikimedia Commons",
    "index_title": "Rhodos-Reiseführer", "index_lede": "Klare Antworten auf die Fragen, die jeden Tag in der Gruppe Rhodes Travellers gestellt werden.",
    "index_desc": "Praktische Reiseführer für Rhodos: wo übernachten, die schönsten Strände, Lindos, Symi, die Altstadt, Mietwagen, Urlaub mit Kindern und die beste Reisezeit.",
    "skip": "Zum Inhalt springen", "brand_aria": "Rhodes Travellers – Startseite", "nav_aria": "Bereiche",
    "nav": ("Reiseplaner", "Reiseführer", "Flüge", "Kurzurlaub", "Mietwagen", "Erlebnisse"),
    "legal": ("Über uns", "Datenschutz", "Nutzungsbedingungen", "Barrierefreiheit", "Werben bei uns"), "own_a11y": False,
    "fb": "Rhodes Travellers auf Facebook", "logo_alt": "Logo von Rhodes Travellers",
    "group": "Die Gruppe Rhodes Travellers hat mehr als 127.000 Mitglieder, die Rhodos lieben. Diskutiere mit, stell deine Fragen und teile deine Fotos. Zusammen mit unserer zweiten Gruppe, WE LOVE – Rhodes, sind es mehr als 135.000 Menschen.",
    "join": "Tritt der Gruppe auf Facebook bei", "advertise": "Werbung oder Partnerschaft (Hotels, Touren, Restaurants, Dienstleistungen): ",
    "affiliate": "Einige Links auf dieser Seite sind Affiliate-Links. Wenn du darüber buchst, erhalten wir eventuell eine kleine Provision, ohne Mehrkosten für dich. Das hilft, die Gruppe am Laufen zu halten. Preise, Verfügbarkeit und Stornobedingungen legt der jeweilige Anbieter fest; prüfe vor der Reise immer die aktuellen Details.",
    "head_extra": "", "style": "",
    "car": ("Mietwagen auf Rhodos", "Empfohlene Autovermietung", "Entdecke Rhodos in deinem Tempo",
            "Lindos, Tsambika, Prasonisi und die Bergdörfer erreichst du mit dem Auto viel leichter. MY WAY Rent a Car liefert kostenlos zum Flughafen Rhodos oder zu deinem Hotel, viele Autos ohne Kaution, und du buchst per WhatsApp bei einem echten Menschen.",
            "Zu den Autos", "Roadtrip planen: 5 schöne Strecken auf Rhodos"),
}
LOC = {"he": HE, "de": DE}
FAQ_TITLES = ("faq", "faqs", "frequently asked questions", "שאלות נפוצות", "häufige fragen")
# pages that exist only in English (links from Hebrew guides go to the English page)
EN_ONLY = ("car-rental/", "flights/", "about/", "privacy/", "terms/", "partner/", "media/")
CAR_LANGS = set()   # languages that have their own /<lang>/car-rental/ page (set by build_rhodes.py)


# Expedia property ids, so a named hotel opens on its own page instead of a search (others keep the search)
EXPEDIA_HOTEL_IDS = {
    "Lindos Imperial Resort": 2671529, "Princess Andriana Resort": 4977544, "Mitsis Rodos Village": 3446965,
    "Amada Colossos Resort": 1234924, "Atlantica Aegean Blue": 12591429, "Atlantica Holiday Village Rhodes": 15251581,
    "Aulus Lindos Rhodes": 1228454, "Aulus Lindos Rhodes Resort": 1228454, "Blue Bay Resort": 112895238,
    "Lindos Blu Luxury Hotel": 2101750, "Mayia Exclusive Resort": 23688448, "Lindos Village Resort": 9860761,
    "Kokkini Porta Rossa": 9732956, "Esperos Village Blue": 11280336, "Elysium Resort": 2127354,
    "Casa Cook Rhodes": 11849522, "Melenos": 1371478,
}


def hotel_target(dest, domain):
    hid = EXPEDIA_HOTEL_IDS.get(dest.split(",")[0].strip())
    if hid:
        return "https://%s/h%d.Hotel-Information" % (domain, hid)
    return "https://%s/Hotel-Search?" % domain + urlencode({"destination": dest, "adults": "2"})


# ---------------- link from a guide to its 360° tours ----------------
TOUR_BOX_TXT = {
    "en": ("Take the 360° virtual tour", "Look around in real panoramas before you go, with a free audio guide in 15 languages."),
    "he": ("סיור וירטואלי ב־360°", "הסתכלו מסביב בפנורמות אמיתיות עוד לפני שאתם מגיעים, עם מדריך קולי חינם ב־15 שפות."),
    "el": ("Εικονική περιήγηση 360°", "Δείτε γύρω σας σε αληθινά πανοράματα πριν πάτε, με δωρεάν ηχητική ξενάγηση σε 15 γλώσσες."),
    "fr": ("Visite virtuelle à 360°", "Regardez autour de vous dans de vrais panoramas avant de partir, avec un audioguide gratuit en 15 langues."),
    "de": ("Virtuelle 360°-Tour", "Schauen Sie sich vorab in echten Panoramen um, mit kostenlosem Audioguide in 15 Sprachen."),
    "it": ("Tour virtuale a 360°", "Guardatevi intorno in veri panorami prima di partire, con un'audioguida gratuita in 15 lingue."),
    "es": ("Tour virtual 360°", "Mirad alrededor en panoramas reales antes de ir, con una audioguía gratuita en 15 idiomas."),
    "nl": ("Virtuele 360°-tour", "Kijk vooraf rond in echte panorama's, met een gratis audiogids in 15 talen."),
    "pl": ("Wirtualna wycieczka 360°", "Rozejrzyjcie się w prawdziwych panoramach przed wyjazdem, z darmowym audioprzewodnikiem w 15 językach."),
    "cs": ("Virtuální prohlídka 360°", "Rozhlédněte se ve skutečných panoramatech ještě před cestou, s audioprůvodcem zdarma v 15 jazycích."),
    "hu": ("360°-os virtuális túra", "Nézz körül valódi panorámákban még indulás előtt, ingyenes audioguide-dal 15 nyelven."),
    "sv": ("Virtuell 360°-tur", "Se dig omkring i riktiga panoramabilder innan du åker, med en gratis ljudguide på 15 språk."),
    "da": ("Virtuel 360°-tur", "Se dig omkring i ægte panoramaer, før du tager af sted, med en gratis lydguide på 15 sprog."),
    "no": ("Virtuell 360°-tur", "Se deg rundt i ekte panoramabilder før du drar, med en gratis lydguide på 15 språk."),
    "fi": ("Virtuaalikierros 360°", "Katsele ympärillesi aidoissa panoraamoissa jo ennen matkaa, ilmaisen ääniopastuksen kanssa 15 kielellä."),
}
EXTRA_TOURS = {   # guides that cover a tour's place without being its main guide
    "best-beaches-in-rhodes": ["anthony-quinn-bay-360", "tsambika-360", "prasonisi-360"],
    "rhodes-boat-trips": ["symi-360", "anthony-quinn-bay-360"],
    "rhodes-with-kids": ["tsambika-360"],
    "rhodes-7-day-itinerary": ["rhodes-walk", "rhodes-immersive-360", "lindos-immersive-360", "symi-360"],
}
TOUR_BOX_CSS = ('<style>.tour360{margin:22px 0 28px;padding:18px 18px 16px;border-radius:18px;background:var(--sea-tint,#eef6fa)}'
                '.tour360 h2{margin:0 0 4px!important;font-size:20px!important}.tour360>p{margin:0 0 12px!important;font-size:15.5px!important}'
                '.tour360 ul{list-style:none;margin:0;padding:0;display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(210px,1fr))}'
                '.tour360 li{margin:0!important;padding:0!important}.tour360 li::before{display:none!important}'
                '.tour360 a{display:flex;align-items:center;gap:12px;padding:12px 14px;border-radius:14px;color:#fff!important;text-decoration:none!important;'
                'background:linear-gradient(135deg,var(--c1),var(--c2));box-shadow:0 4px 14px rgba(0,0,0,.12);transition:transform .15s}'
                '.tour360 a:hover{transform:translateY(-2px)}.tour360 svg{flex:none;width:34px;height:34px}'
                '.tour360 b{display:block;font-size:16px;line-height:1.25}.tour360 small{display:block;opacity:.92;font-size:13px}</style>')
_TOURS = None


def tour_box(slug, lang="en"):
    """A box near the top of a guide that links to the 360° tours of the places it covers."""
    global _TOURS
    import rhodes_tours as RT
    if _TOURS is None:
        info, by_guide = {}, {}
        for s, t in RT.OLDER_TOURS:
            info[s] = (t, RT.OLDER_STOPS.get(s, 0))
        by_guide["rhodes-old-town-guide"] = ["rhodes-walk", "rhodes-immersive-360"]
        walk, folder = {}, os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates", "walk")
        for c in RT.LANG_ORDER:   # the 3D walk: its title is the first line of templates/walk/<lang>.txt
            with open(os.path.join(folder, c + ".txt"), encoding="utf-8") as fh:
                walk[c] = fh.readline().strip()
        info["rhodes-walk"] = (walk, 15)
        for t in RT.load_tours():
            info[t["slug"]] = (t["title"], len(t["stops"]))
            by_guide.setdefault(t["guide"], []).append(t["slug"])
        _TOURS = (info, by_guide)
    info, by_guide = _TOURS
    slugs = []
    for s in by_guide.get(slug, []) + EXTRA_TOURS.get(slug, []):
        if s in info and s not in slugs:
            slugs.append(s)
    if not slugs:
        return ""
    head, lede = TOUR_BOX_TXT.get(lang, TOUR_BOX_TXT["en"])
    home = RT.HOME_TXT.get(lang, RT.HOME_TXT["en"])
    cards = []
    for s in slugs:
        title, n = info[s]
        url = ("/guides/%s/" % s + ("?lang=%s" % lang if lang != "en" else "")) if s == "rhodes-immersive-360" else "../%s/" % s
        c1, c2 = RT.HOME_THEME.get(s, ("#0B2A4A", "#1B6C9E"))
        cards.append('<li><a href="%s" style="--c1:%s;--c2:%s">%s<span><b>%s</b><small>%s · %s</small></span></a></li>'
                     % (esc(url), c1, c2, RT.RING, esc(title.get(lang, title["en"])), esc(home[2].replace("{n}", str(n))), esc(home[3])))
    return ('%s<aside class="tour360" aria-label="%s"><h2>%s</h2><p>%s</p><ul>%s</ul></aside>'
            % (TOUR_BOX_CSS, esc(head), esc(head), esc(lede), "".join(cards)))


def tp(prog, url, sub):
    trs, p, c = prog
    return "https://tp.media/r?" + urlencode({"campaign_id": c, "marker": MARKER, "p": p, "sub_id": sub, "trs": trs, "u": url})


def load_articles(folder):
    out = []
    if not os.path.isdir(folder):
        return out
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".md") or fn.upper() in ("FORMAT.MD", "TRANSLATE.MD"):
            continue
        raw = open(os.path.join(folder, fn), encoding="utf-8").read()
        m = re.match(r"---\s*\n(.*?)\n---\s*\n(.*)", raw, re.S)
        if not m:
            continue
        meta = {}
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip().strip('"')
        meta["slug"] = fn[:-3]
        meta["body"] = m.group(2)
        out.append(meta)
    return out


def inline(text, link):
    t = esc(text)
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: link(m.group(1), html.unescape(m.group(2))), t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    return t


LANG_SLUGS = {}   # lang -> slugs translated into it; links to the others go to the English guide


def md_to_html(body, slug, lang="en"):
    L = LOC.get(lang)
    he = L is not None   # a translated (non-English) guide
    sub = "guide-" + slug + ("-" + lang if he else "")
    faq, toc = [], []

    def href(url):
        if url.startswith("/rhodes/guides/"):
            rest = url[len("/rhodes/guides/"):]
            if he and rest.split("/")[0].split("#")[0] not in LANG_SLUGS.get(lang, ()):
                return "../../../guides/" + rest, False
            return "../" + rest, False
        if url.startswith("/rhodes/"):
            rest = url[len("/rhodes/"):]
            if he and rest.startswith(EN_ONLY) and not (rest.startswith("car-rental/") and lang in CAR_LANGS):
                return "../../../" + rest, False
            return "../../" + rest, False
        return url, url.startswith("http")

    def link(text, url):
        h, ext = href(url)
        return '<a href="%s"%s>%s</a>' % (esc(h), ' target="_blank" rel="noopener"' if ext else "", text)

    def box(kind, arg, label):
        if kind == "tours":
            tracking = {"partner_id": "UFE9XFV", "cmp": sub}
            if re.fullmatch(r"https://www\.getyourguide\.com/(?:[a-z]{2}-[a-z]{2}/)?[a-z0-9-]+/[-a-z0-9]+-t[0-9]+/", arg):
                url = arg + "?" + urlencode(tracking)
            else:
                url = "https://www.getyourguide.com/" + (L["gyg"] if he else "") + "s/?" + urlencode({"q": arg, **tracking})
        elif kind == "hotels":
            url = tp(PROG["hotels"], hotel_target(arg, L.get("exp", "www.expedia.com") if he else "www.expedia.com"), sub)
        elif kind == "transfer":
            url = tp(PROG["transfer"], "https://www.welcomepickups.com/", sub)
        elif kind == "esim":
            url = tp(PROG["esim"], "https://www.airalo.com/greece-esim", sub)
        else:  # flights -> the planner's flight search (detects the reader's airport)
            if he:
                return ('<aside class="cta"><span class="ci">%s</span><div><small>%s</small><p>%s</p></div>'
                        '<a class="btn btn-bloom" href="../../#flights">%s</a></aside>' % (BOX_ICON[kind], L["box_label"][kind], L["flights_desc"], esc(label or L["flights_btn"])))
            return ('<aside class="cta"><span class="ci">%s</span><div><small>%s</small><p>Search every airline from your nearest airport, for the month you want.</p></div>'
                    '<a class="btn btn-bloom" href="../../#flights">%s</a></aside>' % (BOX_ICON[kind], BOX_LABEL[kind], esc(label or "Find flights to Rhodes")))
        desc = {"tours": "Compare tours and reviews. Most have free cancellation up to 24 hours before.",
                "hotels": ("Live prices for %s on your dates." % arg.split(",")[0]) if not arg.lower().startswith(("rhodes town", "rhodes old")) and any(w in arg.lower() for w in ("hotel", "resort", "village", "suites", "casa", "blu")) else "Compare hotels in %s with live prices for your dates." % arg.split(",")[0],
                "transfer": "A fixed price and a driver waiting at arrivals with your name.",
                "esim": "Data for Greece, installed before you fly. No roaming charges."}[kind]
        if he:
            one = desc.startswith("Live prices")
            desc = {"tours": L["tours_desc"], "hotels": (L["hotel_one"] if one else L["hotel_area"]) % arg.split(",")[0],
                    "transfer": L["transfer_desc"], "esim": L["esim_desc"]}[kind]
        return ('<aside class="cta"><span class="ci">%s</span><div><small>%s</small><p>%s</p></div>'
                '<a class="btn btn-bloom" href="%s" target="_blank" rel="sponsored noopener">%s</a></aside>'
                % (BOX_ICON[kind], (L["box_label"] if he else BOX_LABEL)[kind], esc(desc), esc(url), esc(label or (L["see_options"] if he else "See options"))))

    out, para, lst, lst_tag = [], [], [], None
    in_faq, cur_q = False, None

    tbl = []

    def cell(c, label):
        c = c.strip()
        mp = re.match(r"^\{\{price:\s*(.+?)\s*\}\}$", c)
        if mp:
            url = tp(PROG["hotels"], hotel_target(mp.group(1), L.get("exp", "www.expedia.com") if he else "www.expedia.com"), sub)
            return '<td class="go" data-label="%s"><a class="btn btn-bloom" href="%s" target="_blank" rel="sponsored noopener">%s</a></td>' % (esc(label), esc(url), L["check_prices"] if he else "Check prices")
        low = c.lower()
        if low in ("yes", "no"):
            return '<td data-label="%s"><span class="%s">%s</span></td>' % (esc(label), low, (L["yes"] if he else "✓ Yes") if low == "yes" else (L["no"] if he else "No"))
        if he and L["dir"] == "rtl" and re.match(r"^[\d\s+\-–€.,%/:]+$", c):   # numbers like "17+" keep their order in right-to-left text
            return '<td data-label="%s"><bdi dir="ltr">%s</bdi></td>' % (esc(label), esc(c))
        return '<td data-label="%s">%s</td>' % (esc(label), inline(c, link))

    def flush_table():
        nonlocal tbl
        rows = [[c for c in r.strip().strip("|").split("|")] for r in tbl if not re.match(r"^\|?\s*:?-{3,}", r.strip())]
        tbl = []
        if not rows:
            return
        head = [h.strip() for h in rows[0]]
        thead = "".join("<th scope=\"col\">%s</th>" % inline(h, link) for h in head)
        body_rows = "".join("<tr>%s</tr>" % "".join(
            ('<th scope="row" data-label="%s">%s</th>' % (esc(head[0]), inline(c.strip(), link))) if i == 0 else cell(c, head[i] if i < len(head) else "")
            for i, c in enumerate(r)) for r in rows[1:])
        out.append('<div class="cmp"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (thead, body_rows))

    def flush():
        nonlocal para, lst, lst_tag
        if tbl:
            flush_table()
        if para:
            text = " ".join(para)
            out.append("<p>%s</p>" % inline(text, link))
            if in_faq and cur_q is not None:
                faq[-1][1].append(text)
            para = []
        if lst:
            out.append("<%s>%s</%s>" % (lst_tag, "".join("<li>%s</li>" % inline(i, link) for i in lst), lst_tag))
            if in_faq and cur_q is not None:
                faq[-1][1].append(" ".join(lst))
            lst, lst_tag = [], None

    for line in body.splitlines():
        s = line.rstrip()
        mbox = re.match(r"^\[\[\s*(\w+)\s*(?::\s*([^|\]]*))?(?:\|\s*([^\]]*))?\]\]$", s.strip())
        if s.strip().startswith("|"):
            if para or lst:
                flush()
            tbl.append(s); continue
        if tbl:
            flush_table()
        if not s.strip():
            flush(); continue
        if mbox and mbox.group(1) in BOX_ICON:
            flush(); out.append(box(mbox.group(1), (mbox.group(2) or "").strip(), (mbox.group(3) or "").strip())); continue
        if mbox and mbox.group(1) == "image":
            flush()
            filename = (mbox.group(2) or "").strip()
            alt = (mbox.group(3) or "").strip()
            credit = PHOTO_CREDITS.get(filename)
            if credit and alt:
                prefix = "../../../" if he else "../../"
                caption = L.get("photo", "Photo") if he else "Photo"
                via = L.get("via", "via Wikimedia Commons") if he else "via Wikimedia Commons"
                out.append('<figure class="guide-photo"><img src="%simg/%s" alt="%s" loading="lazy" width="1280" height="720"><figcaption>%s: <a href="https://commons.wikimedia.org/wiki/File:%s" target="_blank" rel="noopener">%s</a>, %s, %s</figcaption></figure>' % (prefix, esc(filename), esc(alt), esc(caption), esc(credit[2]), esc(credit[0]), esc(credit[1]), esc(via)))
            else:
                raise ValueError("Unknown or uncredited guide image: " + filename)
            continue
        if s.startswith("## "):
            flush(); title = s[3:].strip()
            in_faq = title.lower() in FAQ_TITLES; cur_q = None
            anchor = re.sub(r"[^\w]+" if he else r"[^a-z0-9]+", "-", title.lower()).strip("-")
            toc.append((anchor, title))
            out.append('<h2 id="%s">%s</h2>' % (anchor, inline(title, link))); continue
        if s.startswith("### "):
            flush(); q = s[4:].strip()
            out.append("<h3>%s</h3>" % inline(q, link))
            if in_faq:
                cur_q = q; faq.append((q, []))
            continue
        if s.startswith("> "):
            flush(); out.append('<div class="quick"><b>%s</b><p>%s</p></div>' % (L["quick"] if he else "Quick answer", inline(s[2:].strip(), link))); continue
        m = re.match(r"^(?:- |\* )(.*)", s.strip())
        n = re.match(r"^\d+\.\s+(.*)", s.strip())
        if m or n:
            if para:
                flush()
            tag = "ul" if m else "ol"
            if lst and lst_tag != tag:
                flush()
            lst_tag = tag; lst.append((m or n).group(1)); continue
        if lst:
            flush()
        para.append(s.strip())
    flush()
    return "\n".join(out), [(q, " ".join(a)) for q, a in faq], toc


ARTICLE_CSS = """
  .guide-photo { margin: 24px 0 30px; }
  .guide-photo img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 16px; }
  .guide-photo figcaption { margin-top: 7px; color: var(--muted); font-size: 12px; line-height: 1.45; }
  .guide-photo figcaption a { color: inherit; }
  .cmp { margin: 22px 0 30px; overflow-x: auto; border-radius: 18px; box-shadow: inset 0 0 0 1px var(--line); background: var(--surface); }
  .cmp table { width: 100%; border-collapse: collapse; font-size: 15px; }
  .cmp th, .cmp td { padding: 12px 14px; text-align: start; border-bottom: 1px solid var(--line); vertical-align: middle; }
  .cmp thead th { background: var(--aegean); color: #fff; font-size: 13.5px; font-weight: 700; white-space: nowrap; }
  .cmp tbody tr:last-child th, .cmp tbody tr:last-child td { border-bottom: 0; }
  .cmp tbody tr:hover { background: var(--sea-tint); }
  .cmp tbody th { font-weight: 700; color: var(--ink); }
  .cmp .yes { display: inline-block; background: #E6F4EA; color: #1E6B34; font-weight: 700; font-size: 13px; border-radius: 999px; padding: 3px 10px; white-space: nowrap; }
  .cmp .no { display: inline-block; background: var(--bg); color: var(--muted); font-weight: 600; font-size: 13px; border-radius: 999px; padding: 3px 10px; }
  .cmp td.go .btn { padding: 9px 14px; font-size: 14px; white-space: nowrap; }
  @media (max-width: 760px) {
    .cmp { background: none; box-shadow: none; overflow: visible; }
    .cmp thead { display: none; }
    .cmp table, .cmp tbody, .cmp tr, .cmp th, .cmp td { display: block; width: 100%; }
    .cmp tr { background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); border-radius: 16px; margin-bottom: 12px; padding: 6px 0; }
    .cmp tbody th { font-size: 17px; border-bottom: 1px solid var(--line); }
    .cmp td { display: flex; justify-content: space-between; align-items: center; gap: 12px; border-bottom: 0; padding: 7px 14px; }
    .cmp td::before { content: attr(data-label); color: var(--muted); font-size: 13.5px; font-weight: 600; }
    .cmp td.go::before { content: none; } .cmp td.go .btn { width: 100%; justify-content: center; }
  }
  .skip { position: absolute; left: 12px; top: -60px; z-index: 100; background: var(--bloom); color: #fff; padding: 10px 16px; border-radius: 10px; font-weight: 600; text-decoration: none; }
  .skip:focus { top: 10px; }
  .legal-links a { color: rgba(255,255,255,.85); }
  .art-top { background: var(--aegean); color: #fff; padding: 44px 0 0; }
  .crumbs { font-size: 14px; color: rgba(255,255,255,.75); margin-bottom: 14px; }
  .crumbs a { color: #fff; }
  .art-top h1 { font-family: var(--display); font-weight: 400; font-size: clamp(34px, 5.6vw, 60px); line-height: 1.05; margin: 0 0 14px; max-width: 20ch; text-wrap: balance; }
  .art-top .lede { font-size: 18px; color: rgba(255,255,255,.88); max-width: 60ch; margin: 0 0 18px; }
  .art-top .meta { font-size: 13.5px; color: rgba(255,255,255,.7); margin-bottom: 26px; }
  .art-hero { width: 100%; max-height: 520px; object-fit: cover; display: block; }
  .art-credit { font-size: 12px; color: var(--muted); margin: 6px 0 0; }
  .prose { max-width: 720px; margin: 0 auto; padding: 32px 20px 0; font-size: 18px; line-height: 1.7; }
  .prose h2 { font-family: var(--display); font-weight: 400; font-size: clamp(26px, 3.6vw, 34px); line-height: 1.15; margin: 44px 0 10px; scroll-margin-top: 70px; }
  .prose h3 { font-size: 20px; margin: 28px 0 6px; }
  .prose p { margin: 0 0 16px; }
  .prose ul, .prose ol { padding-left: 22px; margin: 0 0 18px; }
  [dir="rtl"] .prose ul, [dir="rtl"] .prose ol { padding-left: 0; padding-right: 22px; }
  .prose li { margin: 6px 0; }
  .prose a { color: var(--sea); }
  .prose a.btn-bloom { color: var(--bloom-ink); text-decoration: none; }
  .quick { background: var(--sea-tint); border-radius: 16px; padding: 16px 20px; margin: 6px 0 24px; }
  .quick b { display: block; font-size: 13.5px; color: var(--sea); margin-bottom: 4px; }
  .quick p { margin: 0; font-size: 17px; }
  .toc { background: var(--surface); border-radius: 16px; padding: 16px 20px; margin: 0 0 26px; box-shadow: inset 0 0 0 1px var(--line); font-size: 15.5px; }
  .toc b { display: block; margin-bottom: 6px; }
  .toc ol { margin: 0; padding-left: 20px; }
  .cta { display: grid; grid-template-columns: auto 1fr auto; gap: 14px; align-items: center; background: var(--surface); border-radius: 18px; padding: 16px 18px; margin: 24px 0; box-shadow: inset 0 0 0 1.5px var(--line); }
  .cta .ci { display: grid; place-items: center; width: 52px; height: 52px; flex-shrink: 0; border-radius: 16px; background: var(--sea-tint); color: var(--sea); }
  .cta .ci svg { width: 26px; height: 26px; }
  .cta small { color: var(--muted); font-weight: 700; font-size: 13px; }
  .cta p { margin: 0; font-size: 16px; line-height: 1.4; font-weight: 600; }
  .cta .btn { white-space: nowrap; font-size: 15px; padding: 11px 18px; }
  @media (max-width: 640px) { .cta { grid-template-columns: auto 1fr; } .cta .btn { grid-column: 1 / -1; justify-content: center; } .prose { font-size: 17px; } }
  .related { max-width: 1160px; margin: 64px auto 0; padding: 0 20px; }
  .related h2 { font-family: var(--display); font-weight: 400; font-size: 30px; margin: 0 0 16px; }
  .guide-cards { display: grid; grid-template-columns: repeat(auto-fill, minmax(250px, 1fr)); gap: 18px; }
  .guide-card { display: flex; flex-direction: column; text-decoration: none; color: inherit; background: var(--surface); border-radius: 16px; overflow: hidden; box-shadow: inset 0 0 0 1px var(--line); }
  .guide-card img { width: 100%; aspect-ratio: 16 / 9; object-fit: cover; }
  .guide-card div { padding: 14px 16px 18px; }
  .guide-card h3 { margin: 0 0 6px; font-size: 18px; line-height: 1.3; }
  .guide-card p { margin: 0; color: var(--muted); font-size: 14.5px; }
  .guide-card:hover h3 { color: var(--sea); }
"""


def guide_category(slug):
    value = slug.lower()
    if any(word in value for word in ("beach", "swim", "water-park")):
        return "beaches"
    if any(word in value for word in ("boat", "symi", "excursion", "tour")):
        return "tours"
    if any(word in value for word in ("stay", "hotel", "resort", "accommodation")):
        return "stay"
    if any(word in value for word in ("drive", "transport", "airport", "car", "bus")):
        return "getting-around"
    return "places"


def guide_cards(articles, link_prefix, img_root, exclude=None, limit=None):
    items = [a for a in articles if a["slug"] != exclude][:limit]
    return '<div class="guide-cards">%s</div>' % "".join(
        '<a class="guide-card" data-guide-category="%s" href="%s%s/"><img src="%simg/%s" alt="%s" loading="lazy"><div><h3>%s</h3><p>%s</p></div></a>'
        % (guide_category(a["slug"]), link_prefix, a["slug"], img_root, esc(a.get("image", "lindos.jpg")),
           esc(a.get("image_alt", "")), esc(a["title"]), esc(a["description"])) for a in items)


GUIDE_FILTERS = {
    "en": ["All guides", "Beaches", "Tours and boat trips", "Where to stay", "Getting around", "Places and itineraries"],
    "he": ["כל המדריכים", "חופים", "סיורים והפלגות", "איפה לישון", "תחבורה והתניידות", "מקומות ומסלולים"],
    "de": ["Alle Guides", "Strände", "Touren und Bootsausflüge", "Unterkünfte", "Anreise und Verkehr", "Orte und Routen"],
    "fr": ["Tous les guides", "Plages", "Excursions et bateaux", "Où séjourner", "Transports", "Lieux et itinéraires"],
    "it": ["Tutte le guide", "Spiagge", "Tour e gite in barca", "Dove alloggiare", "Come spostarsi", "Luoghi e itinerari"],
    "es": ["Todas las guías", "Playas", "Excursiones y barcos", "Dónde alojarse", "Cómo desplazarse", "Lugares e itinerarios"],
    "nl": ["Alle gidsen", "Stranden", "Tours en boottochten", "Waar verblijven", "Vervoer", "Plaatsen en routes"],
    "sv": ["Alla guider", "Stränder", "Utflykter och båtturer", "Boende", "Ta sig runt", "Platser och resrutter"],
    "no": ["Alle guider", "Strender", "Turer og båtturer", "Overnatting", "Transport", "Steder og reiseruter"],
    "da": ["Alle guides", "Strande", "Ture og bådture", "Overnatning", "Transport", "Steder og ruter"],
    "fi": ["Kaikki oppaat", "Rannat", "Retket ja veneretket", "Majoitus", "Liikkuminen", "Paikat ja reitit"],
    "pl": ["Wszystkie poradniki", "Plaże", "Wycieczki i rejsy", "Noclegi", "Transport", "Miejsca i trasy"],
    "cs": ["Všichni průvodci", "Pláže", "Výlety a plavby", "Ubytování", "Doprava", "Místa a trasy"],
    "hu": ["Összes útmutató", "Strandok", "Túrák és hajókirándulások", "Szállás", "Közlekedés", "Helyek és útvonalak"],
    "el": ["Όλοι οι οδηγοί", "Παραλίες", "Εκδρομές και κρουαζιέρες", "Διαμονή", "Μετακινήσεις", "Μέρη και διαδρομές"],
}


def guide_filter_bar(lang):
    labels = GUIDE_FILTERS.get(lang, GUIDE_FILTERS["en"])
    keys = ["all", "beaches", "tours", "stay", "getting-around", "places"]
    buttons = "".join('<button type="button" data-guide-filter="%s" aria-pressed="%s">%s</button>' %
                      (key, "true" if key == "all" else "false", esc(label))
                      for key, label in zip(keys, labels))
    return ('<nav class="guide-filters" aria-label="%s">%s</nav>'
            '<style>.guide-filters{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 20px}.guide-filters button{font:600 14px var(--text);color:var(--sea);background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:9px 14px;cursor:pointer}.guide-filters button[aria-pressed="true"]{color:#fff;background:var(--sea);border-color:var(--sea)}.guide-card[hidden]{display:none}</style>'
            '<script>(function(){var nav=document.querySelector(".guide-filters");if(!nav)return;nav.addEventListener("click",function(e){var b=e.target.closest("[data-guide-filter]");if(!b)return;nav.querySelectorAll("button").forEach(function(x){x.setAttribute("aria-pressed",String(x===b))});document.querySelectorAll(".guide-card[data-guide-category]").forEach(function(c){c.hidden=b.dataset.guideFilter!=="all"&&c.dataset.guideCategory!==b.dataset.guideFilter})})})()</script>'
            % (esc(labels[0]), buttons))




NAV_JS = '<script>\n/* top menu: keep it on one row; links that don\'t fit go into "More" */\n(function () {\n  var MORE = { en: "More", he: "עוד", de: "Mehr", fr: "Plus", it: "Altro", es: "Más", nl: "Meer", sv: "Mer", no: "Mer", da: "Mere", fi: "Lisää", pl: "Więcej", cs: "Více", hu: "Több", el: "Περισσότερα" };\n  var nav = document.querySelector(".bar nav"), wrap = document.querySelector(".more"), btn = wrap.querySelector("button"), menu = document.getElementById("more-menu"), bar = nav.closest("header");\n  wrap.querySelector(".more-t").textContent = MORE[(document.documentElement.lang || "en").slice(0, 2)] || MORE.en;\n  var all = [].slice.call(nav.querySelectorAll("a"));\n  function fit() {\n    all.forEach(function (a) { nav.appendChild(a); });\n    wrap.hidden = true; bar.classList.remove(\"tight\");\n    if (window.innerWidth <= 640) { wrap.hidden = false; all.forEach(function (a) { menu.appendChild(a); }); wrap.classList.toggle("has-current", false); return; }\n    bar.classList.remove(\"tight\");\n    if (nav.scrollWidth <= nav.clientWidth + 1) return;\n    bar.classList.add(\"tight\");\n    if (nav.scrollWidth <= nav.clientWidth + 1) return;\n    wrap.hidden = false;\n    for (var i = all.length - 1; i >= 0 && nav.scrollWidth > nav.clientWidth + 1; i--) menu.insertBefore(all[i], menu.firstChild);\n    wrap.classList.toggle("has-current", !!menu.querySelector(\'[aria-current="true"]\'));\n  }\n  function open(v) { menu.hidden = !v; btn.setAttribute("aria-expanded", String(v)); }\n  btn.addEventListener("click", function () { open(menu.hidden); if (!menu.hidden) { var f = menu.querySelector("a"); f && f.focus(); } });\n  menu.addEventListener("click", function (e) { if (e.target.closest("a")) open(false); });\n  document.addEventListener("click", function (e) { if (!wrap.contains(e.target)) open(false); });\n  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !menu.hidden) { open(false); btn.focus(); } });\n  var t; window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(function () { open(false); fit(); }, 100); });\n  fit(); window.addEventListener("load", fit); if (document.fonts) document.fonts.ready.then(fit);\n})();\n</script>'


def guide_language_picker(lang, slug=None):
    languages = ["en"] + _langs_of(slug)
    if len(languages) < 2:
        return ""
    path = "guides/" + (slug + "/" if slug else "")
    options = []
    for code in languages:
        prefix = "/" if code == "en" else "/" + code + "/"
        name = "English" if code == "en" else LOC[code]["name"]
        options.append('<option value="%s" lang="%s"%s>%s</option>' % (
            esc(prefix + path), esc(code), " selected" if code == lang else "", esc(name)))
    labels = {"en": "Language", "he": "שפה", "de": "Sprache", "fr": "Langue",
              "it": "Lingua", "es": "Idioma", "nl": "Taal", "sv": "Språk", "no": "Språk",
              "da": "Sprog", "fi": "Kieli", "pl": "Język", "cs": "Jazyk", "hu": "Nyelv", "el": "Γλώσσα"}
    return ('<label class="lang"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/></svg>'
            '<select aria-label="%s" onchange="location.assign(this.value)">%s</select></label>'
            % (esc(labels[lang]), "".join(options)))


def page_shell(css, title, desc, canonical, head_extra, body, root, picker=""):
    h = _shell(css, title, desc, canonical, head_extra, body, root).replace("</body>", NAV_JS + "\n</body>", 1)
    if picker:
        h = h.replace('<a class="fb"', picker + '\n    <a class="fb"', 1)
    # "Recommended" tab (partner places) after Guides
    return h.replace('<a href="%sguides/">Guides</a>' % root, '<a href="%sguides/">Guides</a><a href="%splaces/">Recommended</a>' % (root, root), 1)


def _shell(css, title, desc, canonical, head_extra, body, root):
    return """<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#0B2A4A">
<link rel="canonical" href="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:url" content="%s">
<meta property="og:type" content="article">
<link rel="stylesheet" href="%sfonts/fonts.css">
<link rel="icon" type="image/png" href="%simg/favicon-64.png">
<link rel="apple-touch-icon" href="%simg/apple-touch-icon.png">
%s
<style>%s%s</style>
<script src="%sa11y.js?v=5" defer></script>
<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token": "f1d7cadb527c4a8ca39943a8f48789b6"}'></script>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="%s" aria-label="Rhodes Travellers home"><img src="%simg/logo-160.webp" width="38" height="38" alt=""><span>Rhodes Travellers</span></a>
    <nav aria-label="Sections"><a href="%s">Trip planner</a><a href="%sguides/">Guides</a><a href="%sflights/">Flights</a><a href="%sfly/">Getaways</a><a href="%scar-rental/">Car rental</a><a href="%s#do">Things to do</a></nav>
    <div class="more" hidden><button type="button" aria-expanded="false" aria-controls="more-menu"><span class="more-i" aria-hidden="true">☰</span><span class="more-t">More</span><span class="more-c" aria-hidden="true"> ▾</span></button><div class="more-menu" id="more-menu" hidden></div></div>
    <a class="fb" href="%s" target="_blank" rel="noopener" aria-label="Rhodes Travellers on Facebook" title="Rhodes Travellers on Facebook">%s</a>
  </div>
</header>
%s
<footer>
  <div class="wrap">
    <img src="%simg/logo-160.webp" width="88" height="88" alt="Rhodes Travellers logo" style="border-radius:50%%;margin-bottom:14px">
    <h2>Rhodes Travellers</h2>
    <p>The Rhodes Travellers group has more than 127,000 members who love Rhodes. Join the conversation, ask questions and share your photos. Together with our second group, WE LOVE – Rhodes, more than 135,000 people.</p>
    <p><a class="fb-btn" href="%s" target="_blank" rel="noopener">%sJoin the group on Facebook</a></p>
    <p>Advertise or partner with us (hotels, tours, restaurants, services): <a href="mailto:info@rhodestravelers.com?subject=Advertising%%20%%2F%%20partnership%%20-%%20Rhodes%%20Travellers" style="color:#fff">info@rhodestravelers.com</a></p>
    <p class="legal-links"><a href="%sabout/">About</a> · <a href="%sprivacy/">Privacy</a> · <a href="%sterms/">Terms</a> · <a href="%saccessibility/">Accessibility</a> · <a href="%spartner/">Advertise with us</a></p>
    <p>Some links on this page are affiliate links. If you book through them we may earn a small commission, at no extra cost to you. It helps keep the group running. Prices, availability and cancellation terms are set by each provider; always check the latest details before you travel.</p>
  </div>
</footer>
</body>
</html>
""" % (esc(title), esc(desc), canonical, esc(title), esc(desc), canonical, root, root, root, head_extra, css, ARTICLE_CSS, root,
       root, root, root, root, root, root, root, root, GROUP_URL, FB_ICON, body, root, GROUP_URL, FB_SVG, root, root, root, root, root)


CAR_BOX = """<aside class="car-box wrap" aria-label="Car rental in Rhodes">
  <div>
    <small>Recommended car rental</small>
    <h2>See Rhodes at your own pace</h2>
    <p>Lindos, Tsambika, Prasonisi and the mountain villages are far easier by car. MY WAY Rent a Car delivers free to Rhodes Airport or your hotel, many cars need no deposit, and you book on WhatsApp with a real person.</p>
    <a class="btn-car-box" href="../../car-rental/"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m21 8-2 2-1.5-3.7A2 2 0 0 0 15.646 5H8.4a2 2 0 0 0-1.903 1.257L5 10 3 8"/><path d="M7 14h.01"/><path d="M17 14h.01"/><rect width="18" height="8" x="3" y="10" rx="2"/><path d="M5 18v2"/><path d="M19 18v2"/></svg>See the cars</a>
    <p style="margin:12px 0 0;font-size:15px"><a href="../rhodes-scenic-drives/" style="color:#fff;font-weight:700">Plan a road trip: 5 scenic drives in Rhodes</a></p>
  </div>
  <img src="../../media/rental/cut/yaris-cross.webp" width="720" height="450" loading="lazy" alt="">
</aside>
<style>
  .car-box { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: 20px; align-items: center; max-width: 820px; margin: 40px auto; padding: 26px 28px !important; border-radius: 22px; color: #fff; background: radial-gradient(120% 140% at 85% 60%, #1B6C9E 0%, #0B2A4A 62%); box-shadow: 0 18px 40px rgba(8,28,50,.18); }
  .car-box small { color: #BFDBEC; font-weight: 600; font-size: 14px; }
  .car-box h2 { margin: 4px 0 8px; color: #fff; font-family: "Marcellus", "Times New Roman", serif; font-weight: 400; font-size: clamp(26px, 3vw, 34px); line-height: 1.1; }
  .car-box p { margin: 0 0 16px; color: #DCE9F4; font-size: 16px; }
  .car-box img { width: 100%; height: auto; filter: drop-shadow(0 18px 18px rgba(0,0,0,.35)); }
  .btn-car-box { display: inline-flex; align-items: center; gap: 8px; background: #B8326A; color: #fff; text-decoration: none; font-weight: 700; padding: 13px 22px; border-radius: 999px; }
  .btn-car-box:hover { filter: brightness(1.08); }
  .btn-car-box:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  @media (max-width: 700px) { .car-box { grid-template-columns: 1fr; margin: 28px 16px; } .car-box img { order: -1; max-height: 150px; object-fit: contain; } }
</style>"""


def _alts(site, slug, langs):
    """hreflang links for a guide (or the guides index when slug is None) in English plus the given languages."""
    if not langs:
        return ""
    path = "guides/" + (slug + "/" if slug else "")
    out = '<link rel="alternate" hreflang="en" href="%s/%s">\n' % (site, path)
    out += "".join('<link rel="alternate" hreflang="%s" href="%s/%s/%s">\n' % (l, site, l, path) for l in sorted(langs))
    return out + '<link rel="alternate" hreflang="x-default" href="%s/%s">\n' % (site, path)


def _langs_of(slug):
    return [l for l in sorted(LANG_SLUGS) if slug is None or slug in LANG_SLUGS[l]]


def build_articles(articles, css, site, rh_dir):
    """Writes site/guides/<slug>/index.html and site/guides/index.html."""
    base = site + "/guides/"
    for a in articles:
        body_html, faq, toc = md_to_html(a["body"], a["slug"])
        url = base + a["slug"] + "/"
        img = a.get("image", "lindos.jpg")
        cred = PHOTO_CREDITS.get(img)
        credit = ('<p class="art-credit wrap">Photo: <a href="https://commons.wikimedia.org/wiki/File:%s" target="_blank" rel="noopener">%s</a>, %s, via Wikimedia Commons</p>'
                  % (esc(cred[2]), esc(cred[0]), esc(cred[1]))) if cred else ""
        toc_items = [t for t in toc if t[1].lower() not in ("faq", "faqs")]
        toc_html = ('<nav class="toc" aria-label="In this guide"><b>In this guide</b><ol>%s</ol></nav>'
                    % "".join('<li><a href="#%s">%s</a></li>' % (esc(i), esc(t)) for i, t in toc_items)) if len(toc_items) >= 3 else ""
        # put the table of contents after the quick answer (or first paragraph)
        cut = body_html.find("</div>", body_html.find('<div class="quick">')) + 6 if '<div class="quick">' in body_html else body_html.find("</p>") + 4
        body_html = body_html[:cut] + toc_html + tour_box(a["slug"]) + body_html[cut:]
        graph = [
            {"@type": "Article", "headline": a["title"], "description": a["description"], "image": site + "/img/" + img,
             "datePublished": a.get("published") or a.get("updated", ""), "dateModified": a.get("updated", ""), "inLanguage": "en", "mainEntityOfPage": url,
             "author": {"@type": "Organization", "name": "Rhodes Travellers", "url": site + "/"},
             "publisher": {"@type": "Organization", "name": "Rhodes Travellers", "logo": {"@type": "ImageObject", "url": site + "/img/apple-touch-icon.png"}, "sameAs": [GROUP_URL]},
             "about": {"@type": "TouristDestination", "name": "Rhodes", "containedInPlace": {"@type": "Country", "name": "Greece"}}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Rhodes trip planner", "item": site + "/"},
                {"@type": "ListItem", "position": 2, "name": "Guides", "item": base},
                {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}]
        if faq:
            graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in faq]})
        head = _alts(site, a["slug"], _langs_of(a["slug"])) + ('<meta property="og:image" content="%s/img/%s">\n<script type="application/ld+json">%s</script>'
                % (site, esc(img), json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")))
        body = """<main id="main">
<div class="art-top"><div class="wrap">
  <div class="crumbs"><a href="../../">Rhodes trip planner</a> › <a href="../">Guides</a>%s</div>
  <h1>%s</h1>
  <p class="lede">%s</p>
  <div class="meta">By the Rhodes Travellers community · Updated %s</div>
</div>
<img class="art-hero" src="../../img/%s" alt="%s" width="1280" height="720"></div>
%s
<article class="prose">
%s
</article>
%s
<section class="related"><h2>More Rhodes guides</h2>%s</section>
</main>""" % ("".join(' <span aria-hidden="true">·</span> <a href="../../%s/guides/%s/" lang="%s" hreflang="%s">%s</a>' % (l, a["slug"], l, l, LOC[l]["name"]) for l in _langs_of(a["slug"])),
              esc(a["title"]), esc(a["description"]), esc(a.get("updated", "")), esc(img), esc(a.get("image_alt", "")), credit, body_html, CAR_BOX,
              guide_cards(articles, "../", "../../", exclude=a["slug"], limit=3))
        out = os.path.join(rh_dir, "guides", a["slug"])
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page_shell(css, a["title"] + " | Rhodes Travellers", a["description"], url, head, body, "../../", guide_language_picker("en", a["slug"])))

    # guides index
    title = "Rhodes travel guides"
    desc = "Practical guides to Rhodes, Greece: where to stay, the best beaches, Lindos, Symi, the Old Town, travelling with kids and when to go."
    lst = {"@context": "https://schema.org", "@type": "ItemList", "name": title,
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": base + a["slug"] + "/", "name": a["title"]} for i, a in enumerate(articles)]}
    body = """<main id="main">
<div class="art-top" style="padding-bottom:36px"><div class="wrap">
  <div class="crumbs"><a href="../">Rhodes trip planner</a></div>
  <h1>Rhodes travel guides</h1>
  <p class="lede">Straight answers to the questions asked every day in the Rhodes Travellers group.</p>
</div></div>
<section class="related" style="margin-top:36px">%s%s</section>
</main>""" % (guide_filter_bar("en"), guide_cards(articles, "", "../"))
    gdir = os.path.join(rh_dir, "guides")
    os.makedirs(gdir, exist_ok=True)
    shell = page_shell(css, title + " | Rhodes Travellers", desc, base, _alts(site, None, [l for l in LANG_SLUGS if LANG_SLUGS[l]]) + '<script type="application/ld+json">%s</script>' % json.dumps(lst, ensure_ascii=False), body, "../", guide_language_picker("en"))
    open(os.path.join(gdir, "index.html"), "w", encoding="utf-8").write(shell)
    return [base] + [base + a["slug"] + "/" for a in articles]


# ---------------- translated guides: site/<lang>/guides/ ----------------
def car_box_for(lang):
    L = LOC[lang]; c = L["car"]
    box = (CAR_BOX
        .replace('aria-label="Car rental in Rhodes"', 'aria-label="%s"' % c[0])
        .replace("<small>Recommended car rental</small>", "<small>%s</small>" % c[1])
        .replace("<h2>See Rhodes at your own pace</h2>", "<h2>%s</h2>" % c[2])
        .replace("<p>Lindos, Tsambika, Prasonisi and the mountain villages are far easier by car. MY WAY Rent a Car delivers free to Rhodes Airport or your hotel, many cars need no deposit, and you book on WhatsApp with a real person.</p>", "<p>%s</p>" % c[3])
        .replace('href="../../car-rental/"', 'href="../../car-rental/"' if lang in CAR_LANGS else 'href="../../../car-rental/"')
        .replace("</svg>See the cars</a>", "</svg>%s</a>" % c[4])
        .replace(">Plan a road trip: 5 scenic drives in Rhodes</a>", ">%s</a>" % c[5])
        .replace('src="../../media/', 'src="../../../media/'))
    if "rhodes-scenic-drives" not in LANG_SLUGS.get(lang, ()):
        box = box.replace('href="../rhodes-scenic-drives/"', 'href="../../../guides/rhodes-scenic-drives/"')
    return box


# Shorter titles for pages that Google already shows on its first two pages: it cuts a title at about 60 characters.
# The heading on the page stays as it is.
SEARCH_TITLES = {
    ("it", "rhodes-all-inclusive-hotels"): "I migliori hotel all inclusive a Rodi: 8 a confronto",
    ("sv", "rhodes-all-inclusive-hotels"): "Bästa all inclusive-hotellen på Rhodos: 8 jämförda",
    ("fi", "rhodes-all-inclusive-hotels"): "Rodoksen parhaat all inclusive -hotellit: 8 vertailussa",
    ("nl", "shopping-in-rhodes"): "Winkelen in Rhodos-stad en Lindos: straten en souvenirs",
    ("nl", "where-to-stay-in-rhodes"): "Waar verblijf je op Rhodos? 8 gebieden vergeleken",
    ("nl", "driving-and-parking-in-rhodes"): "Autorijden op Rhodos: verkeersregels, boetes en parkeren",
    ("fr", "rhodes-old-town-guide"): "Vieille ville de Rhodes : que voir en une journée",
}


def page_shell_loc(lang, css, title, desc, canonical, head_extra, body, picker=""):
    """The English shell, translated, for a page under /<lang>/guides/... (three levels deep)."""
    L, r = LOC[lang], "../../../"
    h = page_shell(css, title, desc, canonical, head_extra, body, r, picker)
    n, g = L["nav"], L["legal"]
    nav_en = ('<nav aria-label="Sections"><a href="{r}">Trip planner</a><a href="{r}guides/">Guides</a><a href="{r}places/">Recommended</a><a href="{r}flights/">Flights</a>'
              '<a href="{r}fly/">Getaways</a><a href="{r}car-rental/">Car rental</a><a href="{r}#do">Things to do</a></nav>').format(r=r)
    nav_l = ('<nav aria-label="{a}"><a href="{r}{l}/">{n[0]}</a><a href="{r}{g}guides/">{n[1]}</a><a href="{r}{l}/places/">{pn}</a><a href="{r}{fl}">{n[2]}</a>'
             '<a href="{r}{l}/fly/">{n[3]}</a><a href="{r}{c}car-rental/">{n[4]}</a><a href="{r}{l}/#do">{n[5]}</a></nav>').format(r=r, l=lang, n=[esc(x) for x in n], a=esc(L["nav_aria"]), c=(lang + "/") if lang in CAR_LANGS else "", g=(lang + "/") if LANG_SLUGS.get(lang) else "", pn=esc(L.get("places_nav", "Recommended")), fl="he/guides/flights-to-rhodes/" if lang == "he" else "flights/")
    legal_en = ('<p class="legal-links"><a href="{r}about/">About</a> · <a href="{r}privacy/">Privacy</a> · <a href="{r}terms/">Terms</a> · '
                '<a href="{r}accessibility/">Accessibility</a> · <a href="{r}partner/">Advertise with us</a></p>').format(r=r)
    legal_l = ('<p class="legal-links"><a href="{r}about/">{g[0]}</a> · <a href="{r}privacy/">{g[1]}</a> · <a href="{r}terms/">{g[2]}</a> · '
               '<a href="{r}{a11y}accessibility/">{g[3]}</a> · <a href="{r}partner/">{g[4]}</a></p>').format(r=r, g=[esc(x) for x in g], a11y=(lang + "/") if L["own_a11y"] else "")
    reps = [('<html lang="en" dir="ltr">', '<html lang="%s" dir="%s">' % (lang, L["dir"])),
            ('<a class="skip" href="#main">Skip to main content</a>', '<a class="skip" href="#main">%s</a>' % esc(L["skip"])),
            ('<a class="brand" href="%s" aria-label="Rhodes Travellers home">' % r, '<a class="brand" href="%s%s/" aria-label="%s">' % (r, lang, esc(L["brand_aria"]))),
            (nav_en, nav_l), (legal_en, legal_l),
            ('aria-label="Rhodes Travellers on Facebook" title="Rhodes Travellers on Facebook"', 'aria-label="%s" title="%s"' % (esc(L["fb"]), esc(L["fb"]))),
            ('alt="Rhodes Travellers logo"', 'alt="%s"' % esc(L["logo_alt"])),
            ("<p>The Rhodes Travellers group has more than 127,000 members who love Rhodes. Join the conversation, ask questions and share your photos. Together with our second group, WE LOVE – Rhodes, more than 135,000 people.</p>", "<p>%s</p>" % esc(L["group"])),
            ("Join the group on Facebook</a>", "%s</a>" % esc(L["join"])),
            ("<p>Advertise or partner with us (hotels, tours, restaurants, services): ", "<p>%s" % esc(L["advertise"])),
            ("<p>Some links on this page are affiliate links. If you book through them we may earn a small commission, at no extra cost to you. It helps keep the group running. Prices, availability and cancellation terms are set by each provider; always check the latest details before you travel.</p>", "<p>%s</p>" % esc(L["affiliate"]))]
    if L["head_extra"]:
        reps.append(('<link rel="stylesheet" href="%sfonts/fonts.css">' % r, '<link rel="stylesheet" href="%sfonts/fonts.css">\n%s' % (r, L["head_extra"].format(r=r))))
    if L["style"]:
        reps.append(("</head>", "<style>%s</style>\n</head>" % L["style"]))
    for a, b in reps:
        assert a in h, a[:60]
        h = h.replace(a, b, 1)
    return h


def build_articles_loc(lang, articles_l, css, site, rh_dir):
    """Writes site/<lang>/guides/<slug>/index.html and site/<lang>/guides/index.html from templates/articles/<lang>/*.md."""
    T = LOC[lang]
    base = site + "/" + lang + "/guides/"
    car_box = car_box_for(lang)
    for a in articles_l:
        body_html, faq, toc = md_to_html(a["body"], a["slug"], lang)
        url = base + a["slug"] + "/"
        img = a.get("image", "lindos.jpg")
        cred = PHOTO_CREDITS.get(img)
        credit = ('<p class="art-credit wrap">%s: <a href="https://commons.wikimedia.org/wiki/File:%s" target="_blank" rel="noopener">%s</a>, %s, %s</p>'
                  % (T["photo"], esc(cred[2]), esc(cred[0]), esc(cred[1]), T["via"])) if cred else ""
        toc_items = [t for t in toc if t[1].lower() not in FAQ_TITLES]
        toc_html = ('<nav class="toc" aria-label="%s"><b>%s</b><ol>%s</ol></nav>'
                    % (T["toc"], T["toc"], "".join('<li><a href="#%s">%s</a></li>' % (esc(i), esc(t)) for i, t in toc_items))) if len(toc_items) >= 3 else ""
        cut = body_html.find("</div>", body_html.find('<div class="quick">')) + 6 if '<div class="quick">' in body_html else body_html.find("</p>") + 4
        body_html = body_html[:cut] + toc_html + tour_box(a["slug"], lang) + body_html[cut:]
        graph = [
            {"@type": "Article", "headline": a["title"], "description": a["description"], "image": site + "/img/" + img,
             "datePublished": a.get("published") or a.get("updated", ""), "dateModified": a.get("updated", ""), "inLanguage": lang, "mainEntityOfPage": url,
             "author": {"@type": "Organization", "name": "Rhodes Travellers", "url": site + "/"},
             "publisher": {"@type": "Organization", "name": "Rhodes Travellers", "logo": {"@type": "ImageObject", "url": site + "/img/apple-touch-icon.png"}, "sameAs": [GROUP_URL]},
             "about": {"@type": "TouristDestination", "name": T["place"], "containedInPlace": {"@type": "Country", "name": T["country"]}}},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": T["home"], "item": site + "/" + lang + "/"},
                {"@type": "ListItem", "position": 2, "name": T["guides"], "item": base},
                {"@type": "ListItem", "position": 3, "name": a["title"], "item": url}]}]
        if faq:
            graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in faq]})
        head = _alts(site, a["slug"], _langs_of(a["slug"])) + ('<meta property="og:image" content="%s/img/%s">\n<meta property="og:locale" content="%s">\n<script type="application/ld+json">%s</script>'
                % (site, esc(img), T["og_locale"], json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")))
        others = "".join(' <span aria-hidden="true">·</span> <a href="../../../%sguides/%s/" lang="%s" hreflang="%s">%s</a>'
                         % ("" if l == "en" else l + "/", a["slug"], l, l, "English" if l == "en" else LOC[l]["name"])
                         for l in ["en"] + [x for x in _langs_of(a["slug"]) if x != lang])
        body = """<main id="main">
<div class="art-top"><div class="wrap">
  <div class="crumbs"><a href="../../">%s</a> › <a href="../">%s</a>%s</div>
  <h1>%s</h1>
  <p class="lede">%s</p>
  <div class="meta">%s</div>
</div>
<img class="art-hero" src="../../../img/%s" alt="%s" width="1280" height="720"></div>
%s
<article class="prose">
%s
</article>
%s
<section class="related"><h2>%s</h2>%s</section>
</main>""" % (T["home"], T["guides"], others, esc(a["title"]), esc(a["description"]), esc(T["byline"] % a.get("updated", "")), esc(img), esc(a.get("image_alt", "")),
              credit, body_html, car_box, T["more"], guide_cards(articles_l, "../", "../../../", exclude=a["slug"], limit=3))
        out = os.path.join(rh_dir, lang, "guides", a["slug"])
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page_shell_loc(lang, css, SEARCH_TITLES.get((lang, a["slug"]), a["title"] + " | Rhodes Travellers"), a["description"], url, head, body, guide_language_picker(lang, a["slug"])))

    # guides index (one level higher, so fix the relative paths)
    lst = {"@context": "https://schema.org", "@type": "ItemList", "name": T["index_title"],
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": base + a["slug"] + "/", "name": a["title"]} for i, a in enumerate(articles_l)]}
    body = """<main id="main">
<div class="art-top" style="padding-bottom:36px"><div class="wrap">
  <div class="crumbs"><a href="../">%s</a></div>
  <h1>%s</h1>
  <p class="lede">%s</p>
</div></div>
<section class="related" style="margin-top:36px">%s%s</section>
</main>""" % (T["home"], T["index_title"], T["index_lede"], guide_filter_bar(lang), guide_cards(articles_l, "", "../../"))
    gdir = os.path.join(rh_dir, lang, "guides")
    os.makedirs(gdir, exist_ok=True)
    page = page_shell_loc(lang, css, T["index_title"] + " | Rhodes Travellers", T["index_desc"], base,
                          _alts(site, None, _langs_of(None)) + '<script type="application/ld+json">%s</script>' % json.dumps(lst, ensure_ascii=False), body, guide_language_picker(lang))
    page = page.replace('"../../../', '"../../')   # index is at /<lang>/guides/, two levels deep
    open(os.path.join(gdir, "index.html"), "w", encoding="utf-8").write(page)
    return [base] + [base + a["slug"] + "/" for a in articles_l]
