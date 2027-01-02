"""Free Rhodes guide (PDF, sent on WhatsApp): landing page in 5 languages and a banner that leads to it.

Pages: /guides/free-rhodes-guide/ and /<he|de|it|sv>/guides/free-rhodes-guide/.
Banner: on every home page (under the quick links) and inside every guide (above the car rental box).
Visitors in other languages get the English page, and the banner says so. Used by build_rhodes.py.
The WhatsApp message starts with the code "Website guide", so each request shows where it came from.
"""
import html, os, re
from urllib.parse import quote
import rhodes_articles as RA

SLUG = "free-rhodes-guide"
PHONE, PHONE_TXT = "306996846590", "+30 699 684 6590"
PAGES = (1, 7, 12)   # pages of the PDF shown as pictures: site/img/guide/<lang>-<page>.webp


def esc(s):
    return html.escape(s, quote=True)


T = {
 "en": dict(title="Free Rhodes guide for your phone", h1="Your free Rhodes guide",
   desc="A free Rhodes guide for your phone: beaches, villages, parking, road rules and two day trips, with directions in one tap. We send it on WhatsApp.",
   lede="Beaches, villages, parking and two full day trips. Tap a place and the directions open on your phone.",
   cta="Get it on WhatsApp", note="Free. No email, no sign-up. We send the file on WhatsApp.",
   msg="Hi! Website guide. Please send me the free Rhodes guide.",
   inside="What is inside", items=[("Beaches", "Sand or pebbles, calm or windy, and where to snorkel."), ("Two day trips", "The east coast and the west coast, each with a full route."), ("Villages and castles", "Where to stop, what to see and where to park."), ("Driving and parking", "What the white, blue and yellow lines mean, and the main road rules."), ("Food and rainy days", "What to taste, where to shop and what to do with kids."), ("Cars for your group", "Seats and luggage for each car, from small cars to 9 seats.")],
   how="How to get it", steps=["Press the button. WhatsApp opens with the message ready.", "Send the message.", "We reply with the guide. Save it on your phone for the trip."],
   who="Made by Rhodes Travellers and our car rental, MY WAY Rent a Car.", cars="See the cars", alt=("Cover of the free Rhodes guide", "Guide page with the best beaches in Rhodes", "Guide page with villages in Rhodes")),
 "he": dict(title="מדריך רודוס חינם לטלפון", h1="המדריך החינמי שלכם לרודוס",
   desc="מדריך רודוס חינם לטלפון: חופים, כפרים, חניה, חוקי נהיגה ושני ימי טיול, עם ניווט בלחיצה אחת. שולחים אותו בוואטסאפ.",
   lede="חופים, כפרים, חניה ושני ימי טיול מלאים. לוחצים על מקום, והניווט נפתח בטלפון.",
   cta="שלחו לי את המדריך", note="חינם. בלי מייל ובלי הרשמה. שולחים את הקובץ בוואטסאפ.",
   msg="היי! Website guide. אשמח לקבל את המדריך החינמי לרודוס.",
   inside="מה יש במדריך", items=[("חופים", "חול או חלוקי נחל, ים רגוע או רוח, ואיפה כדאי לשנרקל."), ("שני ימי טיול", "החוף המזרחי והחוף המערבי, כל אחד עם מסלול מלא."), ("כפרים וטירות", "איפה לעצור, מה לראות ואיפה לחנות."), ("נהיגה וחניה", "מה אומרים הקווים הלבנים, הכחולים והצהובים, וחוקי הנהיגה העיקריים."), ("אוכל וימי גשם", "מה לטעום, איפה לעשות קניות ומה לעשות עם ילדים."), ("רכב שמתאים לכם", "מספר מקומות ומזוודות לכל רכב, מרכב קטן ועד 9 מקומות.")],
   how="איך מקבלים אותו", steps=["לוחצים על הכפתור. וואטסאפ נפתח עם הודעה מוכנה.", "שולחים את ההודעה.", "אנחנו עונים עם המדריך. שמרו אותו בטלפון לטיול."],
   who="המדריך נוצר על ידי Rhodes Travellers וחברת השכרת הרכב שלנו, MY WAY Rent a Car.", cars="לכל הרכבים", alt=("שער המדריך החינמי לרודוס", "עמוד החופים במדריך", "עמוד הכפרים במדריך")),
 "de": dict(title="Kostenloser Rhodos-Guide fürs Handy", h1="Dein kostenloser Rhodos-Guide",
   desc="Kostenloser Rhodos-Guide fürs Handy: Strände, Dörfer, Parken, Verkehrsregeln und zwei Tagestouren, mit Navigation per Fingertipp. Wir schicken ihn per WhatsApp.",
   lede="Strände, Dörfer, Parken und zwei komplette Tagestouren. Tippe auf einen Ort, und die Navigation öffnet sich auf deinem Handy.",
   cta="Per WhatsApp bekommen", note="Kostenlos. Ohne E-Mail, ohne Anmeldung. Wir schicken die Datei per WhatsApp.",
   msg="Hallo! Website guide. Bitte schickt mir den kostenlosen Rhodos-Guide auf Deutsch.",
   inside="Das steht drin", items=[("Strände", "Sand oder Kies, ruhig oder windig, und wo man gut schnorchelt."), ("Zwei Tagestouren", "Die Ostküste und die Westküste, jeweils mit kompletter Route."), ("Dörfer und Burgen", "Wo sich ein Stopp lohnt, was es zu sehen gibt und wo du parkst."), ("Fahren und Parken", "Was weiße, blaue und gelbe Linien bedeuten, und die wichtigsten Verkehrsregeln."), ("Essen und Regentage", "Was du probieren solltest, wo du einkaufst und was Kindern Spaß macht."), ("Autos für deine Gruppe", "Sitze und Gepäck für jedes Auto, vom Kleinwagen bis zum 9-Sitzer.")],
   how="So bekommst du ihn", steps=["Tippe auf den Button. WhatsApp öffnet sich mit der fertigen Nachricht.", "Schick die Nachricht ab.", "Wir antworten mit dem Guide. Speichere ihn für die Reise auf deinem Handy."],
   who="Erstellt von Rhodes Travellers und unserer Autovermietung MY WAY Rent a Car.", cars="Autos ansehen", alt=("Titelseite des kostenlosen Rhodos-Guides", "Seite mit den besten Stränden", "Seite mit Dörfern auf Rhodos")),
 "it": dict(title="Guida gratuita di Rodi per il telefono", h1="La tua guida gratuita di Rodi",
   desc="Guida gratuita di Rodi per il telefono: spiagge, villaggi, parcheggi, regole stradali e due gite di un giorno, con indicazioni in un tocco. Te la mandiamo su WhatsApp.",
   lede="Spiagge, villaggi, parcheggi e due gite complete di un giorno. Tocca un posto e le indicazioni si aprono sul telefono.",
   cta="Ricevila su WhatsApp", note="Gratis. Senza email e senza registrazione. Ti mandiamo il file su WhatsApp.",
   msg="Ciao! Website guide. Vorrei ricevere la guida gratuita di Rodi in italiano.",
   inside="Cosa contiene", items=[("Spiagge", "Sabbia o ciottoli, mare calmo o vento, e dove fare snorkeling."), ("Due gite di un giorno", "La costa est e la costa ovest, ognuna con il percorso completo."), ("Villaggi e castelli", "Dove fermarsi, cosa vedere e dove parcheggiare."), ("Guida e parcheggio", "Cosa significano le strisce bianche, blu e gialle, e le principali regole stradali."), ("Cibo e giorni di pioggia", "Cosa assaggiare, dove fare shopping e cosa fare con i bambini."), ("Auto per il tuo gruppo", "Posti e bagagli per ogni auto, dalle piccole fino a 9 posti.")],
   how="Come riceverla", steps=["Premi il pulsante. WhatsApp si apre con il messaggio pronto.", "Invia il messaggio.", "Ti rispondiamo con la guida. Salvala sul telefono per il viaggio."],
   who="Creata da Rhodes Travellers e dal nostro autonoleggio, MY WAY Rent a Car.", cars="Vedi le auto", alt=("Copertina della guida gratuita di Rodi", "Pagina con le spiagge più belle", "Pagina con i villaggi di Rodi")),
 "sv": dict(title="Gratis Rhodosguide till mobilen", h1="Din gratis Rhodosguide",
   desc="Gratis Rhodosguide till mobilen: stränder, byar, parkering, trafikregler och två dagsutflykter, med vägbeskrivning i ett tryck. Vi skickar den på WhatsApp.",
   lede="Stränder, byar, parkering och två kompletta dagsutflykter. Tryck på en plats så öppnas vägbeskrivningen i mobilen.",
   cta="Få den på WhatsApp", note="Gratis. Ingen e-post, ingen registrering. Vi skickar filen på WhatsApp.",
   msg="Hej! Website guide. Skicka gärna den gratis Rhodosguiden på svenska.",
   inside="Det här finns i guiden", items=[("Stränder", "Sand eller sten, lugnt eller blåsigt, och var du kan snorkla."), ("Två dagsutflykter", "Östkusten och västkusten, båda med komplett rutt."), ("Byar och borgar", "Var du ska stanna, vad du kan se och var du parkerar."), ("Köra och parkera", "Vad vita, blå och gula linjer betyder, och de viktigaste trafikreglerna."), ("Mat och regndagar", "Vad du ska smaka på, var du kan shoppa och vad barnen gillar."), ("Bilar för ditt sällskap", "Platser och bagage för varje bil, från små bilar till 9 platser.")],
   how="Så får du den", steps=["Tryck på knappen. WhatsApp öppnas med ett färdigt meddelande.", "Skicka meddelandet.", "Vi svarar med guiden. Spara den i mobilen inför resan."],
   who="Gjord av Rhodes Travellers och vår biluthyrning, MY WAY Rent a Car.", cars="Se bilarna", alt=("Omslaget till den gratis Rhodosguiden", "Sida med de bästa stränderna", "Sida med byar på Rhodos")),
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
  .fg-top .fg-cta { background: #25D366; color: #06251A; }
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
  .fg-steps { margin: 0 0 24px; padding-inline-start: 22px; font-size: 17px; } .fg-steps li { margin-bottom: 8px; }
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


def build_guide(css, site, site_dir):
    """Writes the landing pages, puts the banner on home pages and guides, returns the page URLs for the sitemap."""
    urls = []
    for lang, x in T.items():
        root = "../../" if lang == "en" else "../../../"
        wa = "https://wa.me/%s?text=%s" % (PHONE, quote(x["msg"]))
        cta = '<a class="fg-cta" href="%s" target="_blank" rel="noopener">%s%s</a>' % (esc(wa), WA, esc(x["cta"]))
        pics = "".join('<img src="%simg/guide/%s-%d.webp" width="540" height="960" alt="%s">' % (root, lang, p, esc(a))
                       for p, a in sorted(zip(PAGES, x["alt"]), key=lambda z: (7, 1, 12).index(z[0])))
        body = ('<main id="main"><div class="fg-top"><div><div><h1>%s</h1><p>%s</p>%s<p class="fg-note">%s</p></div><div class="fg-pics">%s</div></div></div>\n'
                '<div class="fg"><h2>%s</h2><dl class="fg-in">%s</dl>\n<h2>%s</h2><ol class="fg-steps">%s</ol>%s\n'
                '<p class="fg-who">%s <bdi dir="ltr">%s</bdi> · <a href="../../car-rental/">%s</a></p></div></main>'
                % (esc(x["h1"]), esc(x["lede"]), cta, esc(x["note"]), pics, esc(x["inside"]),
                   "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (esc(a), esc(b)) for a, b in x["items"]),
                   esc(x["how"]), "".join("<li>%s</li>" % esc(s) for s in x["steps"]), cta, esc(x["who"]), PHONE_TXT, esc(x["cars"])))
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
    print("Free guide: %d landing pages, banner on %d pages" % (len(urls), done))
    return urls
