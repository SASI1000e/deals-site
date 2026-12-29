# -*- coding: utf-8 -*-
"""Car-type landing pages for the MY WAY car-rental section:

    /car-rental/convertible/   /car-rental/7-9-seater/   /car-rental/automatic/   (and /<lang>/car-rental/.../)

Each page is the language's car-rental page with its own title, cover text, tips and questions, the car picker
opened on that car type, and its own canonical address, so Google can show it for searches such as
"convertible rental Rhodes" or "9 seater rental Rhodes". Only languages with texts in TEXT get these pages.
"""
import html as _html
import json
import os
import re

CATS = (("convertible", "cabrio"), ("7-9-seater", "seven"), ("automatic", "automatic"))

ICONS = (
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="7" width="12" height="13" rx="2"/><path d="M9 7V4h6v3M10 11v5M14 11v5"/></svg>',
)

TEXT = {
    "en": {
        "more": "More car types", "all": "All cars",
        "convertible": {
            "link": "Convertible rental",
            "title": "Convertible Car Rental in Rhodes – Fiat 500 Cabrio & Peugeot 108 Open Top | MY WAY",
            "desc": "Rent a convertible in Rhodes: Fiat 500 Cabrio (automatic or manual) and Peugeot 108 Open Top. Free delivery to Rhodes Airport or your hotel, unlimited km. Get a quote on WhatsApp.",
            "eyebrow": "Convertible rental · Rhodes, Greece",
            "h1": "Convertible car rental<br><em>in Rhodes.</em>",
            "lead": "Open the roof and take the coast road to Lindos, Anthony Quinn Bay or Prasonisi. Choose a Fiat 500 Cabrio, automatic or manual, or a Peugeot 108 Open Top, delivered free to Rhodes Airport or your hotel.",
            "tips_h": "Good to know before you book",
            "tips": [("Book early for summer", "We have only a few convertibles, and in July and August they go first."),
                     ("Plan for sun and wind", "Bring a hat and sunscreen, and close the roof when you park in the midday sun."),
                     ("Travel light", "The boot is small: one medium suitcase in the Fiat 500 Cabrio, two cabin bags in the Peugeot 108.")],
            "faq": [("Which convertibles can I rent in Rhodes?", "The Fiat 500 Cabrio, automatic or manual, and the Peugeot 108 Open Top, both with a fabric roof that slides open. All have 4 seats."),
                    ("How much does a convertible cost?", "The price depends on the season and the number of rental days. Send your dates on WhatsApp and we reply with a personal quote."),
                    ("Can you bring the convertible to my hotel?", "Yes. Delivery and return at Rhodes Airport or at any hotel on the island are free.")],
        },
        "7-9-seater": {
            "link": "7–9 seater rental",
            "title": "7 and 9 Seater Car Rental in Rhodes – Minivans for Families and Groups | MY WAY",
            "desc": "Rent a 7 or 9 seat minivan in Rhodes: Mercedes Vito, Toyota Proace, Opel Vivaro, Nissan Primastar and VW Caddy. Free delivery to Rhodes Airport or your hotel, unlimited km. Get a quote on WhatsApp.",
            "eyebrow": "7–9 seater rental · Rhodes, Greece",
            "h1": "7–9 seater rental<br><em>in Rhodes.</em>",
            "lead": "One car for the whole family or group, with room for the luggage. Vans with 7 or 9 seats, automatic or manual, delivered free to Rhodes Airport or your hotel.",
            "tips_h": "Good to know before you book",
            "tips": [("Count people and bags", "Tell us how many people and suitcases: the 9 seat vans take 4–6 large cases, the 7 seat Caddy two."),
                     ("Child seats at no cost", "Baby seats and boosters are free. Just tell us the children's ages."),
                     ("A normal licence is enough", "A regular car licence (category B) covers vans with up to 9 seats, driver included.")],
            "faq": [("Which 7–9 seat cars do you have?", "The Volkswagen Caddy and Mercedes Vito with 7 seats, and the Toyota Proace, Opel Vivaro and Nissan Primastar with 9 seats."),
                    ("Are there automatic minivans?", "Yes. The Mercedes Vito and the Nissan Primastar are automatic; the Caddy, Proace and Vivaro are manual."),
                    ("Do I need a special licence for a 9 seater?", "No. A regular car licence (category B) is enough for up to 9 seats including the driver.")],
        },
        "automatic": {
            "link": "Automatic car rental",
            "title": "Automatic Car Rental in Rhodes – 19 Automatic Cars, Free Airport Delivery | MY WAY",
            "desc": "Rent an automatic car in Rhodes: small cars, family cars, hybrid SUVs, convertibles and minivans with automatic gearbox. Free delivery to Rhodes Airport or your hotel. Get a quote on WhatsApp.",
            "eyebrow": "Automatic car rental · Rhodes, Greece",
            "h1": "Automatic car rental<br><em>in Rhodes.</em>",
            "lead": "Most of our fleet is automatic, from small city cars to hybrid SUVs, convertibles and 9 seat vans. Delivered free to Rhodes Airport or your hotel, with unlimited km.",
            "tips_h": "Good to know before you book",
            "tips": [("Easier on the hills", "The roads to Lindos, Monolithos and the mountain villages climb a lot. With an automatic they are relaxed."),
                     ("Ask early in summer", "Automatic cars are the most requested in July and August."),
                     ("Hybrids use less fuel", "The Toyota Yaris Cross and Toyota C-HR are automatic hybrids with low fuel use.")],
            "faq": [("Do you have automatic cars?", "Yes. 19 of our 31 models are automatic: small cars, family cars, hybrid SUVs, two open-top cars, a 7 seat van (Mercedes Vito) and a 9 seat van (Nissan Primastar)."),
                    ("Is an automatic more expensive?", "The price depends on the car, the season and the number of rental days. Send your dates on WhatsApp and we reply with a personal quote."),
                    ("Can I rent an automatic with no deposit?", "Many of our cars, automatics included, need no deposit. Your written quote says clearly whether a deposit applies.")],
        },
    },
    "he": {
        "more": "עוד סוגי רכב", "all": "כל הרכבים",
        "convertible": {
            "link": "השכרת קבריולט",
            "title": "השכרת רכב קבריולט ברודוס – פיאט 500 קבריו ופיג'ו 108 גג נפתח | MY WAY",
            "desc": "השכרת רכב עם גג נפתח ברודוס: פיאט 500 קבריו (אוטומטי או ידני) ופיג'ו 108 Open Top. משלוח חינם לשדה התעופה או למלון, קילומטרים ללא הגבלה. הצעת מחיר בוואטסאפ.",
            "eyebrow": "השכרת קבריולט · רודוס, יוון",
            "h1": "השכרת קבריולט<br><em>ברודוס.</em>",
            "lead": "פותחים את הגג ונוסעים בכביש החוף ללינדוס, למפרץ אנתוני קווין או לפרסוניסי. אפשר לבחור פיאט 500 קבריו, אוטומטי או ידני, או פיג'ו 108 עם גג נפתח, עם משלוח חינם לשדה התעופה או למלון.",
            "tips_h": "כדאי לדעת לפני שמזמינים",
            "tips": [("להזמין מוקדם לקיץ", "יש לנו רק כמה רכבים עם גג נפתח, ובחודשים יולי ואוגוסט הם נתפסים ראשונים."),
                     ("שמש ורוח", "קחו כובע וקרם הגנה, וסגרו את הגג כשחונים בשמש של הצהריים."),
                     ("מזוודות קטנות", "תא המטען קטן: מזוודה בינונית אחת בפיאט 500 קבריו, שני טרולים בפיג'ו 108.")],
            "faq": [("אילו רכבים עם גג נפתח אפשר לשכור ברודוס?", "פיאט 500 קבריו, אוטומטי או ידני, ופיג'ו 108 Open Top, שניהם עם גג בד שנפתח. בכולם 4 מושבים."),
                    ("כמה עולה קבריולט?", "המחיר תלוי בעונה ובמספר ימי ההשכרה. שלחו לנו את התאריכים בוואטסאפ ונחזור עם הצעת מחיר אישית."),
                    ("אפשר לקבל את הקבריולט במלון?", "כן. משלוח והחזרה בשדה התעופה או בכל מלון באי, בחינם.")],
        },
        "7-9-seater": {
            "link": "השכרת רכב 7–9 מקומות",
            "title": "השכרת רכב 7 ו־9 מקומות ברודוס – ואנים למשפחות ולקבוצות | MY WAY",
            "desc": "השכרת ואן של 7 או 9 מקומות ברודוס: מרצדס ויטו, טויוטה פרואייס, אופל ויוואָרו, ניסאן פרימסטאר ופולקסווגן קאדי. משלוח חינם לשדה התעופה או למלון, קילומטרים ללא הגבלה. הצעת מחיר בוואטסאפ.",
            "eyebrow": "השכרת רכב 7–9 מקומות · רודוס, יוון",
            "h1": "רכב 7–9 מקומות<br><em>ברודוס.</em>",
            "lead": "רכב אחד לכל המשפחה או הקבוצה, עם מקום למזוודות. ואנים של 7 או 9 מקומות, אוטומטיים או ידניים, עם משלוח חינם לשדה התעופה או למלון.",
            "tips_h": "כדאי לדעת לפני שמזמינים",
            "tips": [("לספור אנשים ומזוודות", "ספרו לנו כמה אנשים וכמה מזוודות: בוואנים של 9 מקומות נכנסות 4–6 מזוודות גדולות, בקאדי של 7 מקומות שתיים."),
                     ("מושבי ילדים בחינם", "מושבי תינוק ובוסטרים ללא תוספת תשלום. רק ציינו את גילאי הילדים."),
                     ("רישיון רגיל מספיק", "רישיון נהיגה רגיל (דרגה B) מתאים לרכב של עד 9 מקומות כולל הנהג.")],
            "faq": [("אילו רכבים של 7–9 מקומות יש לכם?", "פולקסווגן קאדי ומרצדס ויטו עם 7 מקומות, וטויוטה פרואייס, אופל ויוואָרו וניסאן פרימסטאר עם 9 מקומות."),
                    ("יש ואנים אוטומטיים?", "כן. המרצדס ויטו והניסאן פרימסטאר אוטומטיים; הקאדי, הפרואייס והוויוואָרו ידניים."),
                    ("צריך רישיון מיוחד לרכב של 9 מקומות?", "לא. רישיון נהיגה רגיל (דרגה B) מספיק לרכב של עד 9 מקומות כולל הנהג.")],
        },
        "automatic": {
            "link": "השכרת רכב אוטומטי",
            "title": "רכב אוטומטי ברודוס: איזה דגם מתאים לכם וכמה מזוודות נכנסות | MY WAY",
            "desc": "19 דגמים אוטומטיים ברודוס, לפי מספר נוסעים ומזוודות. משלוח חינם לשדה התעופה או למלון, והצעת מחיר בוואטסאפ.",
            "eyebrow": "השכרת רכב אוטומטי · רודוס, יוון",
            "h1": "השכרת רכב אוטומטי<br><em>ברודוס.</em>",
            "lead": "מחפשים רכב אוטומטי ברודוס? בחרו לפי מספר הנוסעים והמזוודות. את הרכב מקבלים בשדה התעופה או במלון, בלי תשלום על המשלוח ועם קילומטרים ללא הגבלה.",
            "table": ("איזה רכב אוטומטי מתאים לכם?", ("מי נוסע", "דגמים אוטומטיים", "מקום למזוודות"), [
                ("זוג עם מעט ציוד", "Škoda Citigo, Peugeot 108", "2 טרולים"),
                ("זוג או משפחה קטנה", "Citroën C3, Opel Corsa", "2 בינוניות + טרולי"),
                ("משפחה עם מזוודות", "Fiat Tipo, Peugeot 308", "2 גדולות + 2 טרולים"),
                ("הרבה ציוד או עגלה", "Ford Focus סטיישן", "3 גדולות + טרולי"),
                ("רוצים רכב היברידי", "Toyota Yaris Cross, Toyota C-HR", "גדולה + 2 טרולים"),
                ("עד 7 נוסעים", "Mercedes Vito", "4 גדולות"),
                ("עד 9 נוסעים", "Nissan Primastar", "6 גדולות")],
                "נפח המטען משוער, כשכל המושבים תפוסים. הדגמים בכפוף לזמינות."),
            "tips_h": "כדאי לדעת לפני שמזמינים",
            "tips": [("נוח יותר בעליות", "הדרכים ללינדוס, למונוליתוס ולכפרי ההר מטפסות הרבה. עם תיבה אוטומטית הנסיעה רגועה."),
                     ("לבקש מוקדם בקיץ", "רכבים אוטומטיים הם המבוקשים ביותר ביולי ובאוגוסט."),
                     ("היברידי חוסך דלק", "טויוטה יאריס קרוס וטויוטה C-HR הם רכבים היברידיים אוטומטיים עם צריכת דלק נמוכה.")],
            "faq": [("יש לכם רכבים אוטומטיים?", "כן. 19 מתוך 31 הדגמים שלנו אוטומטיים: רכבים קטנים, משפחתיים, SUV היברידיים, שני רכבים עם גג נפתח, ואן ל-7 נוסעים (Mercedes Vito) וואן ל-9 נוסעים (Nissan Primastar)."),
                    ("איזה רכב אוטומטי מתאים לזוג עם שני ילדים?", "אם יש לכם שתי מזוודות גדולות, Fiat Tipo או Peugeot 308 הם בחירה טובה: שתי מזוודות גדולות ושני טרולים. עם עגלה או הרבה ציוד עדיף Ford Focus סטיישן. מושבי בטיחות ובוסטרים ניתנים בחינם, לפי בקשה."),
                    ("רכב אוטומטי יקר יותר?", "המחיר תלוי ברכב, בעונה ובמספר ימי ההשכרה. שלחו לנו את התאריכים בוואטסאפ ונחזור עם הצעת מחיר אישית."),
                    ("אפשר לשכור רכב אוטומטי בלי פיקדון?", "רבים מהרכבים שלנו, כולל אוטומטיים, לא דורשים פיקדון. הצעת המחיר הכתובה מציינת בבירור אם יש פיקדון.")],
        },
    },
}

from rhodes_car_types_tr import TEXT as _MORE
TEXT.update(_MORE)

CSS = """<style id="car-types">
.ct-tips{padding:8px 0 40px}
.ct-tips h2{margin:0 0 16px}
.ct-table{padding:8px 0 40px}
.ct-table h2{margin:0 0 16px}
.ct-table .scr{overflow-x:auto}
.ct-table table{width:100%;border-collapse:collapse;background:#fff}
.ct-table th,.ct-table td{text-align:start;padding:12px 14px;border-bottom:1px solid rgba(11,58,91,.15);vertical-align:top}
.ct-table p{font-size:14px;margin:10px 0 0}
.ct-links{padding:6px 0 34px}
.ct-links .wrap{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px}
.ct-links b{font-size:14px;margin-inline-end:4px}
.ct-links a{display:inline-flex;align-items:center;min-height:36px;padding:6px 14px;border-radius:999px;border:1px solid rgba(11,58,91,.2);
 background:#fff;color:#0b3a5b;font-weight:600;font-size:14px;text-decoration:none}
.ct-links a:hover{background:#eef5fd}
.ct-links a[aria-current=page]{background:#1550b0;border-color:#1550b0;color:#fff}
</style>"""


def _esc(s):
    return _html.escape(s, quote=True)


def _links_row(lang, cur, prefix):
    t = TEXT[lang]
    a = ['<a href="%s"%s>%s</a>' % (prefix + slug + "/", ' aria-current="page"' if slug == cur else "", _esc(t[slug]["link"]))
         for slug, _ in CATS]
    if cur:
        a.append('<a href="%s">%s</a>' % (prefix, _esc(t["all"])))
    return '<section class="ct-links"><div class="wrap"><b>%s</b>%s</div></section>' % (_esc(t["more"]), "".join(a))


def _table(t):
    """optional comparison table: (heading, column names, rows, note)"""
    if not t:
        return ""
    head, cols, rows, note = t
    return ('<section class="ct-table"><div class="wrap"><h2>%s</h2><div class="scr"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div><p>%s</p></div></section>\n'
            % (_esc(head), "".join('<th scope="col">%s</th>' % _esc(c) for c in cols),
               "".join('<tr><th scope="row">%s</th>%s</tr>' % (_esc(r[0]), "".join("<td>%s</td>" % _esc(c) for c in r[1:])) for r in rows), _esc(note)))


def _deeper(h):
    """the page moves one folder down: every relative address gets one more ../"""
    for q in ('"', "'", "("):
        h = h.replace(q + "../", q + "../../")
    h = h.replace('href="./"', 'href="../"')
    return h


def build_car_types(site, site_dir, page_langs):
    """page_langs: (lang, car_rental_url) for every built car-rental page. Returns the new page addresses."""
    site = site.rstrip("/")
    langs = [(l, u) for l, u in page_langs if l in TEXT]
    urls = []
    for lang, base_url in page_langs:
        src = os.path.join(site_dir, "car-rental", "index.html") if lang == "en" else os.path.join(site_dir, lang, "car-rental", "index.html")
        if not os.path.exists(src) or lang not in TEXT:
            continue
        page = open(src, encoding="utf-8").read()
        # the car-rental page itself gets the row of car-type links under the cars
        main = page.replace('<section class="gallery">', _links_row(lang, "", "") + '\n<section class="gallery">', 1)
        main = main.replace("</head>", CSS + "</head>", 1)
        with open(src, "w", encoding="utf-8") as f:
            f.write(main)

        for slug, flt in CATS:
            c = TEXT[lang][slug]
            url = base_url + slug + "/"
            h = page
            # head
            h = re.sub(r"<title>.*?</title>", "<title>%s</title>" % _esc(c["title"]), h, count=1, flags=re.S)
            h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + _esc(c["desc"]), h, count=1)
            h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + _esc(c["title"]), h, count=1)
            h = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + _esc(c["desc"]), h, count=1)
            h = re.sub(r'(<meta name="twitter:title" content=")[^"]*', lambda m: m.group(1) + _esc(c["title"]), h, count=1)
            h = re.sub(r'(<meta name="twitter:description" content=")[^"]*', lambda m: m.group(1) + _esc(c["desc"]), h, count=1)
            h = h.replace('<link rel="canonical" href="%s">' % base_url, '<link rel="canonical" href="%s">' % url, 1)
            h = h.replace('<meta property="og:url" content="%s">' % base_url, '<meta property="og:url" content="%s">' % url, 1)
            h = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n?', "", h)
            alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s/">\n' % (l, u, slug) for l, u in langs)
            alts += '<link rel="alternate" hreflang="x-default" href="%s/car-rental/%s/">\n' % (site, slug)
            h = h.replace("</head>", alts + CSS + "</head>", 1)
            # questions: this car type's own, also for Google
            faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}
            h = re.sub(r'<script type="application/ld\+json">(?:(?!</script>).)*?"FAQPage".*?</script>',
                       lambda m: '<script type="application/ld+json">%s</script>' % json.dumps(faq_ld, ensure_ascii=False), h, count=1, flags=re.S)
            # cover text
            hero_a = h.find('<section class="hero" id="top">')
            hero_b = h.find("</section>", hero_a)
            hero = h[hero_a:hero_b]
            hero = re.sub(r'<p class="eyebrow">.*?</p>', '<p class="eyebrow">%s</p>' % _esc(c["eyebrow"]), hero, count=1, flags=re.S)
            hero = re.sub(r"<h1>.*?</h1>", "<h1>%s</h1>" % c["h1"], hero, count=1, flags=re.S)
            hero = re.sub(r'\s*<p class="sub">.*?</p>', "", hero, count=1, flags=re.S)
            hero = re.sub(r'<p class="lead">.*?</p>', '<p class="lead">%s</p>' % _esc(c["lead"]), hero, count=1, flags=re.S)
            hero = re.sub(r'\s*<span class="from">.*?</span>', "", hero, count=1, flags=re.S)
            hero = hero.replace('href="#quote"', 'href="#cars"', 1)
            h = h[:hero_a] + hero + h[hero_b:]
            # the cars come right after the cover, opened on this car type
            ca = h.find('<section id="cars">')
            cb = h.find('<section class="gallery">')
            cars = h[ca:cb]
            h = h[:ca] + h[cb:]
            qa = h.find('<section id="quote">')
            tips = "".join('<li><span class="ic">%s</span><div><b>%s</b><span>%s</span></div></li>' % (ICONS[i], _esc(a), _esc(b))
                           for i, (a, b) in enumerate(c["tips"]))
            tips_sec = ('<section class="ct-tips"><div class="wrap"><h2>%s</h2></div><div class="promise"><ul class="wrap">%s</ul></div></section>\n'
                        % (_esc(c["tips_h"]), tips))
            h = h[:qa] + _table(c.get("table")) + cars + "<!--ct-links-->\n" + tips_sec + h[qa:]
            # the questions section shows this car type's questions
            fa = h.find('<section class="faq" id="faq">')
            if fa >= 0:
                fb = h.find("</section>", fa)
                faq = h[fa:fb]
                da = faq.find("<details>")
                de = faq.rfind("</details>") + len("</details>")
                if da >= 0:
                    items = "\n".join("<details><summary>%s</summary><p>%s</p></details>" % (_esc(q), _esc(a)) for q, a in c["faq"])
                    faq = faq[:da] + items + faq[de:]
                h = h[:fa] + faq + h[fb:]
            # open the car picker on this car type
            h = h.replace("</body>", '<script>addEventListener("load",function(){var b=document.querySelector(\'#cars .chips button[data-f="%s"]\');'
                                     'if(b&&b.getAttribute("aria-pressed")!=="true")b.click();});</script>\n</body>' % flt, 1)
            h = _deeper(h).replace("<!--ct-links-->", _links_row(lang, slug, "../"), 1)
            d = os.path.join(os.path.dirname(src), slug)
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
                f.write(h)
            urls.append(url)
    return urls
