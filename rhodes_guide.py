"""Free Rhodes guide: a digital version, a PDF to download, a landing page in 5 languages and a banner that leads to it.

Source files: templates/guide/ (<lang>.html, pictures, fonts, and each PDF in two parts, <LANG>.pdf.1 and .2, joined here).
Digital guide and PDFs: /rhodes-guide/<lang>/ and /rhodes-guide/My-Way-Rhodes-Guide-<LANG>.pdf.
Landing pages: /guides/free-rhodes-guide/ and /<he|de|it|sv>/guides/free-rhodes-guide/.
Banner: on every home page (under the quick links) and inside every guide (above the car rental box).
Visitors in other languages get the English page, and the banner says so. Used by build_rhodes.py.
The WhatsApp message starts with the code "Website guide", so each request shows where it came from.
"""
import html, os, re, shutil
from urllib.parse import quote
import rhodes_articles as RA

SLUG = "free-rhodes-guide"
PDF = "My-Way-Rhodes-Guide-%s.pdf"
PHONE, PHONE_TXT = "306996846590", "+30 699 684 6590"
PAGES = (1, 7, 3)   # pictures on the landing page: site/img/guide/<lang>-<1 cover, 7 beaches, 3 map>.webp
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates", "guide")


def esc(s):
    return html.escape(s, quote=True)


T = {
 "en": dict(title='Free Rhodes guide for your phone',
   h1='Your free Rhodes guide',
   desc='A free Rhodes guide for your phone, with an island map: beaches, villages, parking, road rules and two day trips. Open it online or download the PDF.',
   lede='An island map, beaches, villages, parking and two full day trips. Tap a place and the directions open on your phone.',
   cta='Open the guide',
   note='Free. No email, no sign-up.',
   msg='Hi! Website guide. I would like a car in Rhodes. My dates are:',
   inside='What is inside',
   items=[('Island map', '21 places on one map. Tap a place for directions.'), ('Beaches', 'Sand or pebbles, calm or windy, and where to snorkel.'), ('Two day trips', 'The east coast and the west coast, each with a full route.'), ('Villages and castles', 'Where to stop, what to see and where to park.'), ('Driving and parking', 'What the white, blue and yellow lines mean, and the main road rules.'), ('Food and rainy days', 'What to taste, where to shop and what to do with kids.')],
   how='Need a car too?',
   who='Made by Rhodes Travellers and our car rental, MY WAY Rent a Car.',
   cars='See the cars',
   alt=('Cover of the free Rhodes guide', 'Guide page with the best beaches in Rhodes', 'Guide page with a map of Rhodes'),
   pdf='Download PDF',
   car='Tell us your dates and how many you are. We reply on WhatsApp with a car and a price.',
   wa='Ask on WhatsApp'),
 "he": dict(title='מדריך רודוס חינם לטלפון',
   h1='המדריך החינמי שלכם לרודוס',
   desc='מדריך רודוס חינם לטלפון, עם מפת האי: חופים, כפרים, חניה, חוקי נהיגה ושני ימי טיול. פותחים אונליין או מורידים PDF.',
   lede='מפת האי, חופים, כפרים, חניה ושני ימי טיול מלאים. לוחצים על מקום, והניווט נפתח בטלפון.',
   cta='לפתוח את המדריך',
   note='חינם. בלי מייל ובלי הרשמה.',
   msg='היי! Website guide. אשמח לרכב ברודוס. התאריכים שלי:',
   inside='מה יש במדריך',
   items=[('מפת האי', '21 מקומות על מפה אחת. לוחצים על מקום, והניווט נפתח.'), ('חופים', 'חול או חלוקי נחל, ים רגוע או רוח, ואיפה כדאי לשנרקל.'), ('שני ימי טיול', 'החוף המזרחי והחוף המערבי, כל אחד עם מסלול מלא.'), ('כפרים וטירות', 'איפה לעצור, מה לראות ואיפה לחנות.'), ('נהיגה וחניה', 'מה אומרים הקווים הלבנים, הכחולים והצהובים, וחוקי הנהיגה העיקריים.'), ('אוכל וימי גשם', 'מה לטעום, איפה לעשות קניות ומה לעשות עם ילדים.')],
   how='צריכים גם רכב?',
   who='המדריך נוצר על ידי Rhodes Travellers וחברת השכרת הרכב שלנו, MY WAY Rent a Car.',
   cars='לכל הרכבים',
   alt=('שער המדריך החינמי לרודוס', 'עמוד החופים במדריך', 'עמוד המפה של רודוס במדריך'),
   pdf='הורדת PDF',
   car='כתבו לנו מתי אתם מגיעים וכמה אתם. נענה בוואטסאפ עם רכב ומחיר.',
   wa='לשאול בוואטסאפ'),
 "de": dict(title='Kostenloser Rhodos-Guide fürs Handy',
   h1='Dein kostenloser Rhodos-Guide',
   desc='Kostenloser Rhodos-Guide fürs Handy, mit Inselkarte: Strände, Dörfer, Parken, Verkehrsregeln und zwei Tagestouren. Online öffnen oder als PDF laden.',
   lede='Inselkarte, Strände, Dörfer, Parken und zwei komplette Tagestouren. Tippe auf einen Ort, und die Navigation öffnet sich auf deinem Handy.',
   cta='Guide öffnen',
   note='Kostenlos. Ohne E-Mail, ohne Anmeldung.',
   msg='Hallo! Website guide. Ich möchte ein Auto auf Rhodos mieten. Meine Reisedaten:',
   inside='Das steht drin',
   items=[('Inselkarte', '21 Orte auf einer Karte. Tippe auf einen Ort für die Route.'), ('Strände', 'Sand oder Kies, ruhig oder windig, und wo man gut schnorchelt.'), ('Zwei Tagestouren', 'Die Ostküste und die Westküste, jeweils mit kompletter Route.'), ('Dörfer und Burgen', 'Wo sich ein Stopp lohnt, was es zu sehen gibt und wo du parkst.'), ('Fahren und Parken', 'Was weiße, blaue und gelbe Linien bedeuten, und die wichtigsten Verkehrsregeln.'), ('Essen und Regentage', 'Was du probieren solltest, wo du einkaufst und was Kindern Spaß macht.')],
   how='Brauchst du auch ein Auto?',
   who='Erstellt von Rhodes Travellers und unserer Autovermietung MY WAY Rent a Car.',
   cars='Autos ansehen',
   alt=('Titelseite des kostenlosen Rhodos-Guides', 'Seite mit den besten Stränden', 'Seite mit der Karte von Rhodos'),
   pdf='PDF herunterladen',
   car='Schreib uns deine Reisedaten und wie viele ihr seid. Wir antworten per WhatsApp mit Auto und Preis.',
   wa='Per WhatsApp fragen'),
 "it": dict(title='Guida gratuita di Rodi per il telefono',
   h1='La tua guida gratuita di Rodi',
   desc='Guida gratuita di Rodi per il telefono, con la mappa dell’isola: spiagge, villaggi, parcheggi, regole stradali e due gite. Aprila online o scarica il PDF.',
   lede='Mappa dell’isola, spiagge, villaggi, parcheggi e due gite complete di un giorno. Tocca un posto e le indicazioni si aprono sul telefono.',
   cta='Apri la guida',
   note='Gratis. Senza email e senza registrazione.',
   msg='Ciao! Website guide. Vorrei noleggiare un’auto a Rodi. Le mie date:',
   inside='Cosa contiene',
   items=[('Mappa dell’isola', '21 posti su una sola mappa. Tocca un posto per le indicazioni.'), ('Spiagge', 'Sabbia o ciottoli, mare calmo o vento, e dove fare snorkeling.'), ('Due gite di un giorno', 'La costa est e la costa ovest, ognuna con il percorso completo.'), ('Villaggi e castelli', 'Dove fermarsi, cosa vedere e dove parcheggiare.'), ('Guida e parcheggio', 'Cosa significano le strisce bianche, blu e gialle, e le principali regole stradali.'), ('Cibo e giorni di pioggia', 'Cosa assaggiare, dove fare shopping e cosa fare con i bambini.')],
   how='Ti serve anche un’auto?',
   who='Creata da Rhodes Travellers e dal nostro autonoleggio, MY WAY Rent a Car.',
   cars='Vedi le auto',
   alt=('Copertina della guida gratuita di Rodi', 'Pagina con le spiagge più belle', 'Pagina con la mappa di Rodi'),
   pdf='Scarica il PDF',
   car='Scrivici le tue date e quanti siete. Ti rispondiamo su WhatsApp con un’auto e un prezzo.',
   wa='Chiedi su WhatsApp'),
 "sv": dict(title='Gratis Rhodosguide till mobilen',
   h1='Din gratis Rhodosguide',
   desc='Gratis Rhodosguide till mobilen, med karta över ön: stränder, byar, parkering, trafikregler och två dagsutflykter. Öppna den online eller ladda ner PDF.',
   lede='Karta över ön, stränder, byar, parkering och två kompletta dagsutflykter. Tryck på en plats så öppnas vägbeskrivningen i mobilen.',
   cta='Öppna guiden',
   note='Gratis. Ingen e-post, ingen registrering.',
   msg='Hej! Website guide. Jag vill hyra en bil på Rhodos. Mina datum:',
   inside='Det här finns i guiden',
   items=[('Karta över ön', '21 platser på en karta. Tryck på en plats för vägbeskrivning.'), ('Stränder', 'Sand eller sten, lugnt eller blåsigt, och var du kan snorkla.'), ('Två dagsutflykter', 'Östkusten och västkusten, båda med komplett rutt.'), ('Byar och borgar', 'Var du ska stanna, vad du kan se och var du parkerar.'), ('Köra och parkera', 'Vad vita, blå och gula linjer betyder, och de viktigaste trafikreglerna.'), ('Mat och regndagar', 'Vad du ska smaka på, var du kan shoppa och vad barnen gillar.')],
   how='Behöver du bil också?',
   who='Gjord av Rhodes Travellers och vår biluthyrning, MY WAY Rent a Car.',
   cars='Se bilarna',
   alt=('Omslaget till den gratis Rhodosguiden', 'Sida med de bästa stränderna', 'Sida med karta över Rhodos'),
   pdf='Ladda ner PDF',
   car='Skriv dina datum och hur många ni är. Vi svarar på WhatsApp med en bil och ett pris.',
   wa='Fråga på WhatsApp'),
}

# banner: title, text, button
B = {
 "en": ("Get the free Rhodes guide", "Beaches, villages, parking and directions in one tap, on your phone.", "Get the guide"),
 "he": ("קבלו את המדריך החינמי לרודוס", "חופים, כפרים, חניה וניווט בלחיצה אחת, ישר לטלפון.", "קבלו את המדריך"),
 "de": ("Hol dir den kostenlosen Rhodos-Guide", "Strände, Dörfer, Parken und Navigation per Fingertipp, auf deinem Handy.", "Guide holen"),
 "it": ("Ricevi la guida gratuita di Rodi", "Spiagge, villaggi, parcheggi e indicazioni in un tocco, sul telefono.", "Ricevi la guida"),
 "sv": ("Få den gratis Rhodosguiden", "Stränder, byar, parkering och vägbeskrivning i ett tryck, i mobilen.", "Hämta guiden"),
 "fr": ("Recevez le guide gratuit de Rhodes", "Plages, villages, parkings et itinéraires en un geste, sur votre téléphone. En anglais.", "Recevoir le guide"),
 "es": ("Consigue la guía gratuita de Rodas", "Playas, pueblos, aparcamiento y rutas con un toque, en tu móvil. En inglés.", "Conseguir la guía"),
 "nl": ("Ontvang de gratis Rhodos-gids", "Stranden, dorpen, parkeren en routes met één tik, op je telefoon. In het Engels.", "Gids ontvangen"),
 "no": ("Få den gratis Rhodos-guiden", "Strender, landsbyer, parkering og veibeskrivelse med ett trykk, på mobilen. På engelsk.", "Få guiden"),
 "da": ("Få den gratis Rhodos-guide", "Strande, landsbyer, parkering og rutevejledning med ét tryk, på mobilen. På engelsk.", "Få guiden"),
 "fi": ("Hanki ilmainen Rodos-opas", "Rannat, kylät, pysäköinti ja reittiohjeet yhdellä napautuksella puhelimeesi. Englanniksi.", "Hanki opas"),
 "pl": ("Odbierz darmowy przewodnik po Rodos", "Plaże, wioski, parkingi i nawigacja jednym dotknięciem, w telefonie. Po angielsku.", "Odbierz przewodnik"),
 "cs": ("Získejte průvodce Rhodosem zdarma", "Pláže, vesnice, parkování a navigace jedním klepnutím, v telefonu. V angličtině.", "Získat průvodce"),
 "hu": ("Kérd az ingyenes Rodosz-útikalauzt", "Strandok, falvak, parkolás és útvonal egy érintéssel, a telefonodon. Angolul.", "Kérem az útikalauzt"),
 "el": ("Πάρτε τον δωρεάν οδηγό της Ρόδου", "Παραλίες, χωριά, στάθμευση και οδηγίες με ένα άγγιγμα, στο κινητό σας. Στα αγγλικά.", "Πάρτε τον οδηγό"),
}

WA = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"/></svg>'

CSS = """
  .fg { max-width: 1080px; margin: 0 auto; padding: 0 20px 56px; }
  .fg-top { background: linear-gradient(160deg, #0B2A4A 0%, #1B6C9E 100%); color: #fff; overflow: hidden; }
  .fg-top > div { max-width: 1080px; margin: 0 auto; padding: 48px 20px; display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: 36px; align-items: center; }
  .fg-top h1 { font-family: var(--display); font-weight: 400; font-size: clamp(38px, 5.4vw, 60px); line-height: 1.05; margin: 0 0 14px; color: #fff; }
  .fg-top p { font-size: 19px; color: #DCE9F4; margin: 0 0 22px; max-width: 46ch; }
  .fg-top .fg-note { font-size: 15px; margin: 14px 0 0; }
  .fg-cta { display: inline-flex; align-items: center; justify-content: center; gap: 10px; background: #12803C; color: #fff; text-decoration: none; font-weight: 700; font-size: 18px; padding: 15px 28px; border-radius: 999px; margin-top: 12px; }
  .fg-btns { display: flex; flex-wrap: wrap; gap: 10px; }
  .fg-top .fg-open { background: #fff; color: #0B2A4A; }
  .fg-top .fg-pdf { background: transparent; color: #fff; box-shadow: inset 0 0 0 2px #fff; }
  .fg-cta:hover { filter: brightness(1.07); }
  .fg-cta:focus-visible { outline: 3px solid #fff; outline-offset: 3px; box-shadow: 0 0 0 7px var(--aegean); }
  .fg-pics { display: flex; justify-content: center; align-items: center; direction: ltr; }
  .fg-pics img { width: 38%; height: auto; border-radius: 14px; box-shadow: 0 18px 40px rgba(4,16,32,.45); }
  .fg-pics img:nth-child(1) { transform: rotate(-5deg) translateX(14%); }
  .fg-pics img:nth-child(2) { width: 46%; position: relative; z-index: 1; }
  .fg-pics img:nth-child(3) { transform: rotate(5deg) translateX(-14%); }
  .fg h2 { font-family: var(--display); font-weight: 400; font-size: clamp(28px, 3.4vw, 40px); margin: 48px 0 16px; }
  .fg-in { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 22px 32px; margin: 0; }
  .fg-in dt { font-weight: 700; font-size: 18px; } .fg-in dd { margin: 2px 0 0; color: var(--muted); }
  .fg-car { font-size: 17px; margin: 0 0 6px; max-width: 60ch; }
  .fg-who { color: var(--muted); margin: 26px 0 0; } .fg-who bdi { white-space: nowrap; }
  @media (max-width: 760px) { .fg-top > div { grid-template-columns: minmax(0, 1fr); padding: 32px 20px; gap: 28px; } .fg-top .fg-cta { width: 100%; } }
"""

BANNER_CSS = """<style>
  .fgb { display: flex; align-items: center; gap: 20px; margin-top: 18px; margin-bottom: 18px; }
  .fgb > div { display: flex; align-items: center; gap: 20px; width: 100%; background: #0B2A4A; color: #fff; border-radius: 16px; padding: 16px 22px; overflow: hidden; }
  .fgb img { width: 74px; height: auto; border-radius: 8px; margin: -4px 0; flex: none; }
  .fgb span { flex: 1; min-width: 0; } .fgb b { display: block; font-size: 20px; line-height: 1.25; } .fgb small { display: block; font-size: 15.5px; color: #DCE9F4; margin-top: 3px; }
  .fgb a { flex: none; background: #fff; color: #0B2A4A; text-decoration: none; font-weight: 700; padding: 13px 22px; border-radius: 999px; }
  .fgb a:hover { background: #E3EFF6; } .fgb a:focus-visible { outline: 3px solid #BFDBEC; outline-offset: 3px; }
  .fgb.fgb-art { max-width: 820px; margin: 40px auto 0; }
  @media (max-width: 640px) { .fgb > div { flex-wrap: wrap; gap: 14px; padding: 16px; } .fgb b { font-size: 18px; } .fgb a { flex: 1 1 100%; text-align: center; } }
</style>"""


def path_for(lang):
    return "/" + ("" if lang == "en" or lang not in T else lang + "/") + "guides/" + SLUG + "/"


def banner(lang, cls=""):
    t, s, b = B[lang]
    img = lang if lang in T else "en"
    return ('%s<aside class="fgb wrap%s" id="free-guide" aria-label="%s"><div><img src="/img/guide/%s-1.webp" width="540" height="960" loading="lazy" alt=""><span><b>%s</b><small>%s</small></span><a href="%s">%s</a></div></aside>\n'
            % (BANNER_CSS, cls, esc(t), img, esc(t), esc(s), path_for(lang), esc(b)))


def copy_guide(site_dir):
    """templates/guide/ -> site/rhodes-guide/ (digital guide, pictures, fonts, PDFs) and the landing page pictures."""
    out = os.path.join(site_dir, "rhodes-guide")
    for sub in ["img", "fonts"] + list(T):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
    for f in os.listdir(SRC):
        src = os.path.join(SRC, f)
        if f.startswith("landing-"):
            shutil.copyfile(src, os.path.join(site_dir, "img", "guide", f[len("landing-"):]))
        elif f.endswith(".webp"):
            shutil.copyfile(src, os.path.join(out, "img", f))
        elif f.endswith(".woff2"):
            shutil.copyfile(src, os.path.join(out, "fonts", f))
    for lang in T:
        shutil.copyfile(os.path.join(SRC, lang + ".html"), os.path.join(out, lang, "index.html"))
        with open(os.path.join(out, PDF % lang.upper()), "wb") as fh:
            for part in ("1", "2"):
                with open(os.path.join(SRC, "%s.pdf.%s" % (lang.upper(), part)), "rb") as p:
                    fh.write(p.read())


def build_guide(css, site, site_dir):
    """Writes the landing pages, puts the banner on home pages and guides, returns the page URLs for the sitemap."""
    copy_guide(site_dir)
    urls = ["%s/rhodes-guide/%s/" % (site, l) for l in T]
    for lang, x in T.items():
        root = "../../" if lang == "en" else "../../../"
        wa = "https://wa.me/%s?text=%s" % (PHONE, quote(x["msg"]))
        pdf = "/rhodes-guide/" + PDF % lang.upper()
        cta = ('<div class="fg-btns"><a class="fg-cta fg-open" href="/rhodes-guide/%s/">%s</a><a class="fg-cta fg-pdf" href="%s" download>%s (%.1f MB)</a></div>'
               % (lang, esc(x["cta"]), pdf, esc(x["pdf"]), os.path.getsize(site_dir + pdf) / 1e6))
        pics = "".join('<img src="%simg/guide/%s-%d.webp" width="540" height="960" alt="%s">' % (root, lang, p, esc(a))
                       for p, a in sorted(zip(PAGES, x["alt"]), key=lambda z: (7, 1, 3).index(z[0])))
        body = ('<main id="main"><div class="fg-top"><div><div><h1>%s</h1><p>%s</p>%s<p class="fg-note">%s</p></div><div class="fg-pics">%s</div></div></div>\n'
                '<div class="fg"><h2>%s</h2><dl class="fg-in">%s</dl>\n<h2>%s</h2><p class="fg-car">%s</p><a class="fg-cta" href="%s" target="_blank" rel="noopener">%s%s</a>\n'
                '<p class="fg-who">%s <bdi dir="ltr">%s</bdi> · <a href="../../car-rental/">%s</a></p></div></main>'
                % (esc(x["h1"]), esc(x["lede"]), cta, esc(x["note"]), pics, esc(x["inside"]),
                   "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(a), esc(b)) for a, b in x["items"]),
                   esc(x["how"]), esc(x["car"]), esc(wa), WA, esc(x["wa"]), esc(x["who"]), PHONE_TXT, esc(x["cars"])))
        url = site + path_for(lang)
        alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">\n' % (l, site, path_for(l)) for l in T)
        alts += '<link rel="alternate" hreflang="x-default" href="%s%s">\n<meta property="og:image" content="%s/img/guide/%s-1.webp">' % (site, path_for("en"), site, lang)
        args = (css + CSS, x["title"] + " | Rhodes Travellers", x["desc"], url, alts, body)
        page = RA.page_shell(*args, root) if lang == "en" else RA.page_shell_loc(lang, *args)
        d = os.path.join(site_dir, *path_for(lang).strip("/").split("/"))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page)
        urls.append(url)

    done = 0
    for lang in B:
        base = site_dir if lang == "en" else os.path.join(site_dir, lang)
        files = [os.path.join(base, "index.html")]
        g = os.path.join(base, "guides")
        if os.path.isdir(g):
            files += [os.path.join(g, s, "index.html") for s in sorted(os.listdir(g)) if s != SLUG]
        for i, f in enumerate(files):
            if not os.path.exists(f):
                continue
            with open(f, encoding="utf-8") as fh:
                h = fh.read()
            if 'id="free-guide"' in h:
                continue
            if i == 0:
                new = re.sub(r'(<nav class="wrap qnav".*?</nav>\n?)', lambda m: m[1] + banner(lang), h, count=1, flags=re.S)
            else:
                new = h.replace('<aside class="car-box', banner(lang, " fgb-art") + '<aside class="car-box', 1)
            if new != h:
                with open(f, "w", encoding="utf-8") as fh:
                    fh.write(new)
                done += 1
    print("Free guide: %d pages, banner on %d pages" % (len(urls), done))
    return urls
