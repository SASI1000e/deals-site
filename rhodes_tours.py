"""360° tours built from templates/tours/<slug>.json (Butterfly Valley, Seven Springs, Filerimos, villages...).

Each tour is one page at /guides/<slug>/ with real Google panoramas, texts in all 15 site languages
(English at /guides/<slug>/, every other language at /<lang>/guides/<slug>/), a language picker, booking cards and links to the other tours. Narration
clips are added after the build by make_voices.py (free neural voices), like the Lindos tour.
"""
import base64
import glob
import html
import json
import os
import re
from urllib.parse import quote, urlencode

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
TOUR_DIR = os.path.join(ROOT_DIR, "templates", "tours")
SITE = "https://rhodestravelers.com"
LANG_ORDER = ["en", "he", "el", "fr", "de", "it", "es", "nl", "pl", "cs", "hu", "sv", "da", "no", "fi"]
# the two older tours, shown in "More 360° tours" next to the ones built here
OLDER_TOURS = [("rhodes-immersive-360", {"en": "Old Town 360°", "he": "העיר העתיקה 360°", "el": "Παλιά Πόλη 360°", "fr": "Vieille ville 360°", "de": "Altstadt 360°", "it": "Città vecchia 360°", "es": "Casco antiguo 360°", "nl": "Oude stad 360°", "pl": "Stare Miasto 360°", "cs": "Staré město 360°", "hu": "Óváros 360°", "sv": "Gamla stan 360°", "da": "Gamlebyen 360°", "no": "Gamlebyen 360°", "fi": "Vanhakaupunki 360°"})]
LINDOS_TITLE = {"en": "Lindos 360°", "he": "לינדוס 360°", "el": "Λίνδος 360°"}   # Lindos itself is built from templates/tours/ now
esc = html.escape
HREFLANG = {"no": "nb"}
TAGLINE = {   # what people search for: "virtual tour" + "audio guide"
    "en": "Virtual Tour with Free Audio Guide", "he": "סיור וירטואלי עם מדריך קולי חינם", "el": "Εικονική περιήγηση με δωρεάν ηχητικό οδηγό",
    "fr": "Visite virtuelle avec audioguide gratuit", "de": "Virtuelle Tour mit kostenlosem Audioguide", "it": "Tour virtuale con audioguida gratuita",
    "es": "Visita virtual con audioguía gratis", "nl": "Virtuele tour met gratis audiogids", "pl": "Wirtualna wycieczka z darmowym audioprzewodnikiem",
    "cs": "Virtuální prohlídka s audioprůvodcem zdarma", "hu": "Virtuális túra ingyenes audioguide-dal", "sv": "Virtuell tur med gratis ljudguide",
    "da": "Virtuel tur med gratis lydguide", "no": "Virtuell tur med gratis lydguide", "fi": "Virtuaalikierros ja ilmainen ääniopas",
}

EMBED_TXT = {   # heading, text, copy button, copied, link to every tour
    "en": ["Embed this tour on your website", "Free for hotels, blogs and travel sites. Paste this code into your page: the tour, the narration and the captions all work inside it.", "Copy code", "Copied ✓", "All tours to embed"],
    "he": ["הטמיעו את הסיור באתר שלכם", "חינם לבתי מלון, בלוגים ואתרי תיירות. הדביקו את הקוד בעמוד שלכם, והסיור, הקריינות והכתוביות יעבדו בתוכו.", "העתקת הקוד", "הועתק ✓", "כל הסיורים להטמעה"],
    "el": ["Ενσωματώστε την ξενάγηση στον ιστότοπό σας", "Δωρεάν για ξενοδοχεία, ιστολόγια και ταξιδιωτικούς ιστότοπους. Επικολλήστε τον κώδικα στη σελίδα σας: η ξενάγηση, η αφήγηση και οι υπότιτλοι λειτουργούν μέσα σε αυτήν.", "Αντιγραφή κώδικα", "Αντιγράφηκε ✓", "Όλες οι ξεναγήσεις για ενσωμάτωση"],
    "fr": ["Intégrez cette visite à votre site", "Gratuit pour les hôtels, les blogs et les sites de voyage. Collez ce code dans votre page : la visite, la narration et les sous-titres fonctionnent à l'intérieur.", "Copier le code", "Copié ✓", "Toutes les visites à intégrer"],
    "de": ["Diese Tour auf Ihrer Website einbinden", "Kostenlos für Hotels, Blogs und Reiseseiten. Fügen Sie den Code in Ihre Seite ein – Tour, Erzählung und Untertitel funktionieren darin.", "Code kopieren", "Kopiert ✓", "Alle Touren zum Einbinden"],
    "it": ["Incorpora questo tour nel tuo sito", "Gratis per hotel, blog e siti di viaggio. Incolla il codice nella tua pagina: il tour, la narrazione e i sottotitoli funzionano al suo interno.", "Copia il codice", "Copiato ✓", "Tutti i tour da incorporare"],
    "es": ["Inserta este tour en tu web", "Gratis para hoteles, blogs y webs de viajes. Pega este código en tu página: el tour, la narración y los subtítulos funcionan dentro.", "Copiar código", "Copiado ✓", "Todos los tours para insertar"],
    "nl": ["Plaats deze tour op je website", "Gratis voor hotels, blogs en reissites. Plak deze code in je pagina: de tour, de vertelling en de ondertitels werken erin.", "Code kopiëren", "Gekopieerd ✓", "Alle tours om in te sluiten"],
    "pl": ["Umieść tę wycieczkę na swojej stronie", "Za darmo dla hoteli, blogów i serwisów podróżniczych. Wklej ten kod na swojej stronie – wycieczka, narracja i napisy działają w środku.", "Kopiuj kod", "Skopiowano ✓", "Wszystkie wycieczki do osadzenia"],
    "cs": ["Vložte tuto prohlídku na svůj web", "Zdarma pro hotely, blogy a cestovní weby. Vložte kód do své stránky – prohlídka, komentář i titulky v ní fungují.", "Kopírovat kód", "Zkopírováno ✓", "Všechny prohlídky k vložení"],
    "hu": ["Ágyazd be ezt a túrát a weboldaladba", "Ingyenes szállodáknak, blogoknak és utazási oldalaknak. Másold be a kódot az oldaladba – a túra, a narráció és a feliratok benne is működnek.", "Kód másolása", "Másolva ✓", "Minden beágyazható túra"],
    "sv": ["Bädda in turen på din webbplats", "Gratis för hotell, bloggar och resesajter. Klistra in koden på din sida – turen, berättelsen och textningen fungerar i den.", "Kopiera koden", "Kopierad ✓", "Alla turer att bädda in"],
    "da": ["Indlejr turen på dit website", "Gratis for hoteller, blogs og rejsesider. Indsæt koden på din side – turen, fortællingen og underteksterne virker i den.", "Kopiér koden", "Kopieret ✓", "Alle ture til indlejring"],
    "no": ["Bygg inn turen på nettstedet ditt", "Gratis for hoteller, blogger og reisesider. Lim inn koden på siden din – turen, fortellingen og tekstingen fungerer i den.", "Kopier koden", "Kopiert ✓", "Alle turer til innbygging"],
    "fi": ["Upota kierros verkkosivustollesi", "Ilmainen hotelleille, blogeille ja matkailusivustoille. Liitä koodi sivullesi – kierros, kerronta ja tekstitys toimivat sen sisällä.", "Kopioi koodi", "Kopioitu ✓", "Kaikki upotettavat kierrokset"],
}

# what to book at each stop: a GetYourGuide search, tagged with the stop so its sales can be told apart
STOP_OFFERS = {
    "lindos-immersive-360": ["Lindos boat trip", "Lindos day trip from Rhodes", "Lindos walking tour", "Lindos walking tour",
                             "Acropolis of Lindos guided tour", "Lindos boat trip", "Lindos boat trip"],
    "butterfly-valley-360": ["Butterfly Valley Rhodes tour"] * 3 + ["Butterfly Valley and Seven Springs tour"],
    "filerimos-360": ["Filerimos Ialyssos tour"] * 4,
    "monolithos-360": ["Rhodes west coast jeep safari", "Rhodes west coast jeep safari", "Monolithos castle tour",
                       "Rhodes sunset tour", "Rhodes jeep safari", "Rhodes jeep safari"],
    "rhodes-villages-360": ["Rhodes food tour", "Rhodes west coast jeep safari", "Rhodes wine tasting tour",
                            "Rhodes villages tour", "Rhodes jeep safari"],
    "seven-springs-360": ["Seven Springs Rhodes tour"] * 3 + ["Seven Springs and Butterfly Valley tour"],
    "symi-360": ["Symi day trip from Rhodes"] * 4 + ["Symi boat trip", "Symi and Panormitis day trip"],
    "anthony-quinn-bay-360": ["Anthony Quinn Bay boat trip", "Faliraki boat trip Anthony Quinn Bay", "Rhodes snorkeling tour"],
    "kallithea-springs-360": ["Kallithea Springs Rhodes", "Rhodes east coast boat cruise", "Rhodes snorkeling tour"],
    "tsambika-360": ["Rhodes east coast boat cruise", "Tsambika beach Rhodes", "Rhodes island tour"],
    "prasonisi-360": ["Prasonisi kitesurfing lesson", "Prasonisi windsurfing", "Rhodes south jeep safari"],
}
OFFER_NAMED = {"lindos-immersive-360", "rhodes-villages-360"}   # stops named after real places; elsewhere the offer names the tour
CAR_TOURS = {"monolithos-360", "rhodes-villages-360", "seven-springs-360",
             "anthony-quinn-bay-360", "tsambika-360", "prasonisi-360"}   # few buses: a rental car is the easy way
CAR_WHATSAPP = "https://wa.me/306996846590?text="
OFFER_TXT = {   # tour button, tour line ({stop}), car button, car line
    "en": ["Tours here", "Guided tours and tickets: {stop}", "Rent a car", "Few buses come here – it's easiest by car. Ask for a rental car on WhatsApp."],
    "he": ["סיורים כאן", "סיורים מודרכים וכרטיסים: {stop}", "השכרת רכב", "מעט אוטובוסים מגיעים לכאן – הכי נוח ברכב. בקשו הצעה להשכרת רכב בוואטסאפ."],
    "el": ["Εκδρομές εδώ", "Ξεναγήσεις και εισιτήρια: {stop}", "Ενοικίαση αυτοκινήτου", "Λίγα λεωφορεία φτάνουν εδώ – είναι πιο εύκολα με αυτοκίνητο. Ζητήστε προσφορά ενοικίασης στο WhatsApp."],
    "fr": ["Visites ici", "Visites guidées et billets : {stop}", "Louer une voiture", "Peu de bus viennent jusqu'ici – le plus simple est la voiture. Demandez une voiture de location sur WhatsApp."],
    "de": ["Touren hier", "Führungen und Tickets: {stop}", "Mietwagen", "Hierher fahren nur wenige Busse – am einfachsten geht es mit dem Auto. Mietwagen per WhatsApp anfragen."],
    "it": ["Tour qui", "Visite guidate e biglietti: {stop}", "Noleggia un'auto", "Qui arrivano pochi autobus: la soluzione più comoda è l'auto. Chiedi un'auto a noleggio su WhatsApp."],
    "es": ["Tours aquí", "Visitas guiadas y entradas: {stop}", "Alquilar coche", "Aquí llegan pocos autobuses: lo más cómodo es el coche. Pide un coche de alquiler por WhatsApp."],
    "nl": ["Tours hier", "Rondleidingen en tickets: {stop}", "Auto huren", "Hier komen weinig bussen – met de auto is het het makkelijkst. Vraag een huurauto aan via WhatsApp."],
    "pl": ["Wycieczki tutaj", "Zwiedzanie z przewodnikiem i bilety: {stop}", "Wynajmij auto", "Dojeżdża tu niewiele autobusów – najłatwiej samochodem. Zapytaj o wynajem auta na WhatsAppie."],
    "cs": ["Výlety sem", "Prohlídky s průvodcem a vstupenky: {stop}", "Půjčit auto", "Jezdí sem jen málo autobusů – nejpohodlnější je auto. Zeptejte se na půjčení auta přes WhatsApp."],
    "hu": ["Túrák ide", "Vezetett túrák és jegyek: {stop}", "Autóbérlés", "Ide kevés busz jár – autóval a legkényelmesebb. Kérj bérautót WhatsAppon."],
    "sv": ["Turer hit", "Guidade turer och biljetter: {stop}", "Hyr bil", "Hit går få bussar – det är enklast med bil. Fråga efter en hyrbil på WhatsApp."],
    "da": ["Ture hertil", "Guidede ture og billetter: {stop}", "Lej bil", "Der kører få busser hertil – det er nemmest i bil. Spørg efter en lejebil på WhatsApp."],
    "no": ["Turer hit", "Guidede turer og billetter: {stop}", "Lei bil", "Det går få busser hit – det er enklest med bil. Spør etter leiebil på WhatsApp."],
    "fi": ["Retket tänne", "Opastetut retket ja liput: {stop}", "Vuokraa auto", "Tänne kulkee vain vähän busseja – helpointa on autolla. Kysy vuokra-autoa WhatsAppissa."],
}


def tour_url(slug, code):
    return SITE + ("/guides/%s/" % slug if code == "en" else "/%s/guides/%s/" % (code, slug))


def embed_url(stop):
    if stop.get("embed"):   # a ready-made embed address (the Lindos stops keep theirs)
        return stop["embed"]
    pid = stop["pano"]
    if stop.get("kind") == "photo":   # photo spheres are passed as a small protobuf, base64 with "." for "="
        pid = base64.b64encode(b"\x08\x0a\x12" + bytes([len(pid)]) + pid.encode()).decode().replace("=", ".")
    return ("https://www.google.com/maps/embed?pb=!4v1796496250851!6m8!1m7!1s%s!2m2!1d%s!2d%s!3f%s!4f%s!5f0.4"
            % (pid, stop["lat"], stop["lon"], stop.get("heading", 0), stop.get("pitch", 0)))


def load_tours():
    tours = []
    for path in sorted(glob.glob(os.path.join(TOUR_DIR, "*.json"))):
        if os.path.basename(path).startswith("_"):
            continue
        with open(path, encoding="utf-8") as fh:
            tours.append(json.load(fh))
    tours.sort(key=lambda t: t["slug"] != "lindos-immersive-360")   # Lindos first, right after the Old Town
    return tours


PAGE = r"""<!doctype html>
<html lang="__LANG__" dir="__DIR__" data-lang="__CODE__">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>__HTITLE__</title>
<meta name="description" content="__DESC__">
<link rel="canonical" href="__URL__">
__ALTS__
<script type="application/ld+json">__LD__</script>
<meta property="og:type" content="website"><meta property="og:site_name" content="Rhodes Travellers">
<meta property="og:title" content="__HTITLE__"><meta property="og:description" content="__DESC__">
<meta property="og:url" content="__URL__"><meta property="og:image" content="__IMAGE__">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon-64.png">
<script>if(/[?&]embed=1/.test(location.search))document.documentElement.classList.add("embed")</script>
<style>
:root{color-scheme:light;--ink:#102f46;--sea:#12677a;--paper:#f4f7f5;--light:#fff;--line:#d6e2e1;--sun:#f3c784;--night:#0b2638;--glass:rgba(8,28,44,.66);font:16px/1.5 Inter,system-ui,sans-serif}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink)}a{color:var(--sea)}
button{font:inherit;color:inherit;cursor:pointer}button:focus-visible,a:focus-visible,select:focus-visible{outline:3px solid #f0a64a;outline-offset:2px}
.top{display:flex;align-items:center;gap:.5rem 1rem;flex-wrap:wrap;background:var(--night);color:#fff;padding:.5rem clamp(.8rem,3vw,2.2rem)}
.top a{color:#fff;text-decoration:none;font-weight:650;font-size:.9rem}.home{display:flex;align-items:center;gap:.5rem;font-size:1rem!important}.home img{border-radius:50%}
.top nav{display:flex;gap:.25rem .9rem;flex-wrap:wrap;margin-inline-start:auto}.top nav a{opacity:.85}.top nav a:hover{opacity:1;text-decoration:underline}
.lang{font:inherit;font-size:.88rem;padding:.35rem .7rem;border:1px solid #ffffff55;border-radius:100px;background:#ffffff14;color:#fff}.lang option{color:var(--ink);background:#fff}
h1,h2{font-family:Georgia,serif;font-weight:normal;line-height:1.12;margin:0;letter-spacing:-.02em}
main{max-width:1600px;margin:auto;padding:clamp(.5rem,1.6vw,1.4rem)}
.viewer{position:relative;background:var(--night);color:#fff;border-radius:1.3rem;overflow:hidden;box-shadow:0 24px 60px #0b263830}
.scene{position:relative;height:clamp(440px,calc(100svh - 150px),900px);overflow:hidden;isolation:isolate}
.scene>iframe{position:absolute;top:0;left:0;width:100%;height:100%;border:0;background:#193b48;transform-origin:50% 55%;transition:opacity 1s ease,transform 1.6s cubic-bezier(.3,.1,.2,1),filter 1.6s ease}
.scene>iframe.back{opacity:0;pointer-events:none;z-index:1}.scene>iframe.leave{transform:scale(1.22);filter:blur(4px) brightness(.9)}.scene>iframe.come{transform:scale(1.12);filter:blur(3px)}
.scene.drift>iframe{width:118%;left:-9%;animation:drift 46s ease-in-out infinite alternate}
@keyframes drift{from{transform:translateX(-7%)}to{transform:translateX(7%)}}
.scene.fade>iframe{opacity:.15}
.glass{background:var(--glass);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border:1px solid #ffffff22}
.chip{position:absolute;z-index:3;top:.8rem;inset-inline-start:.8rem;max-width:min(560px,calc(100% - 5.5rem));border-radius:1rem;padding:.55rem .9rem .6rem;pointer-events:none}
.chip small{display:block;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;color:var(--sun);font-weight:700}
.chip h1{font-size:clamp(1.15rem,2.2vw,1.65rem)}.chip b{display:block;font-weight:600;font-size:.95rem;opacity:.92;margin-top:.1rem}
.nikos{position:absolute;z-index:3;inset-inline-start:.8rem;bottom:5.6rem;display:flex;gap:.7rem;align-items:flex-end;max-width:min(620px,calc(100% - 1.6rem));border-radius:1.1rem;padding:.6rem .8rem .65rem .65rem}
.nikos img{width:54px;height:54px;border-radius:50%;border:2px solid var(--sun);flex:none;background:#fff}
.nikos p{margin:0;font-size:.95rem;line-height:1.45;max-height:4.35em;overflow:auto;scrollbar-width:none}.nikos p::-webkit-scrollbar{display:none}
.nikos strong{display:block;font-size:.75rem;color:var(--sun);letter-spacing:.05em;text-transform:uppercase}
.nikos.speaking img{animation:talk 1.2s ease-in-out infinite}@keyframes talk{50%{box-shadow:0 0 0 6px #f3c78455}}
.stops{position:absolute;z-index:3;left:0;right:0;bottom:0;padding:.6rem .8rem .75rem;display:flex;gap:.45rem;overflow-x:auto;scrollbar-width:none;background:linear-gradient(to top,#071c2bdd,#071c2b00)}
.stops::-webkit-scrollbar{display:none}
.stops button{flex:none;display:flex;align-items:center;gap:.5rem;min-height:46px;padding:.35rem .9rem .35rem .4rem;border-radius:100px;border:1px solid #ffffff33;background:#0b2638b3;color:#fff;font-weight:600;font-size:.88rem;white-space:nowrap;position:relative;overflow:hidden}
.stops button i{font-style:normal;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#ffffff1f;font-size:.8rem;font-weight:700}
.stops button[aria-current=step]{background:var(--sun);color:#10304a;border-color:var(--sun)}.stops button[aria-current=step] i{background:#10304a;color:var(--sun)}
.stops button.seen:not([aria-current]) i{background:#2f7d72}
.stops button .bar{position:absolute;left:0;bottom:0;height:3px;background:#10304a;width:0}
.icon-btn{position:absolute;z-index:4;top:.8rem;inset-inline-end:.8rem;display:flex;flex-direction:column;gap:.4rem}
.icon-btn button{width:44px;height:44px;border-radius:50%;border:1px solid #ffffff33;display:grid;place-items:center;font-size:1.05rem}
.icon-btn button[aria-pressed=true]{background:var(--sun);color:#10304a}
.icon-btn .offer-ic{display:none;width:44px;height:44px;border-radius:50%;border:1.5px solid var(--sun);place-items:center;font-size:1.15rem;text-decoration:none}
.intro{position:absolute;inset:0;z-index:6;display:flex;align-items:flex-end;padding:clamp(1rem,4vw,3rem);background:linear-gradient(to top,#071c2bf2 10%,#071c2b80 55%,#071c2b30)}
.intro>div{max-width:720px}.intro img{width:84px;height:84px;border-radius:50%;border:3px solid var(--sun);background:#fff}
.intro small{display:block;margin-top:.8rem;color:var(--sun);font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:.78rem}
.intro h2{font-size:clamp(2.2rem,6vw,4.4rem);margin:.15rem 0 .4rem}.intro p{margin:0 0 1.2rem;font-size:1.05rem;opacity:.92;max-width:58ch}
.intro .go{display:flex;gap:.6rem;flex-wrap:wrap}
.btn{min-height:48px;padding:.55rem 1.25rem;border-radius:100px;border:1px solid #ffffff55;background:#ffffff14;font-weight:650;color:#fff}
.btn.sun{background:var(--sun);border-color:var(--sun);color:#10304a}.btn.sun:hover{background:#ffe2ad}.btn:hover{background:#ffffff26}
.walk{position:absolute;z-index:5;left:50%;bottom:5.4rem;width:min(460px,calc(100% - 1.6rem));transform:translate(-50%,12px);opacity:0;transition:opacity .4s,transform .4s;border-radius:1.1rem;padding:.8rem 1.1rem .9rem;pointer-events:none}
.walk.on{opacity:1;transform:translate(-50%,0)}
.walk .row{display:flex;align-items:center;gap:.7rem}.walk .ic{flex:none;display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:var(--sun);color:#10304a;font-size:1.35rem}
.walk .ic svg{width:28px;height:auto}.walk b{display:block;font-size:1.02rem;line-height:1.25}.walk small{display:block;color:var(--sun);font-size:.82rem;font-weight:600}
.track{position:relative;height:4px;border-radius:4px;background:#ffffff26;margin-top:.7rem;overflow:hidden}.track span{position:absolute;inset-block:0;inset-inline-start:0;width:0;background:var(--sun);border-radius:4px}
.walk.on .ic{animation:bob .5s ease-in-out infinite}@keyframes bob{50%{transform:translateY(-2px)}}
.scene.walking .nikos{opacity:0}.nikos{transition:opacity .4s}
.bar2{display:flex;gap:.45rem;flex-wrap:wrap;align-items:center;padding:.6rem .8rem;background:var(--night)}
.bar2 button{min-height:44px;padding:.4rem .95rem;border-radius:100px;border:1px solid #ffffff38;background:#ffffff10;color:#fff}
.bar2 .offer{display:inline-flex;align-items:center;justify-content:center;gap:.35rem;min-height:44px;min-width:44px;padding:.4rem 1rem;border-radius:100px;border:1.5px solid var(--sun);background:transparent;color:var(--sun);font-weight:700;text-decoration:none;white-space:nowrap}.bar2 .offer:hover,.bar2 .offer:focus-visible{background:#f3c78422}.bar2 .offer[hidden]{display:none}
.offers{display:flex;flex-direction:column;gap:.5rem;margin:.8rem 0 .3rem}.offers a{display:flex;align-items:center;gap:.7rem;padding:.65rem .9rem;border-radius:.9rem;border:1px solid var(--line);background:#f7faf9;color:var(--ink);text-decoration:none;max-width:75ch}
.offers a:hover,.offers a:focus-visible{border-color:var(--sea);background:#eef6f4}.offers .ic{font-size:1.25rem;flex:none}.offers span:not(.ic){flex:1;line-height:1.35}.offers b{flex:none;color:var(--sea);white-space:nowrap}.offers a.car{background:#fff8ea;border-color:#f0d9a8}.offers a.car b{color:#9a5b00}
.bar2 button:hover{background:#ffffff22}.bar2 button:disabled{opacity:.4;cursor:default}
.bar2 .listen{background:var(--sun);border-color:var(--sun);color:#10304a;font-weight:700}.bar2 .listen:hover{background:#ffe2ad}
.bar2 [aria-pressed=true]{background:#2f7d72;border-color:#2f7d72}
.bar2 .hint{margin-inline-start:auto;font-size:.8rem;opacity:.75}
.map{position:absolute;z-index:4;top:4.2rem;inset-inline-end:4rem;width:min(300px,70vw);background:#fff;color:var(--ink);padding:.5rem;border-radius:.8rem;box-shadow:0 6px 22px #001a30aa}
.map p{margin:.1rem .2rem .4rem;font-weight:650}.map iframe{width:100%;height:170px;border:0;border-radius:.5rem;display:block}
.story{margin-top:1rem;background:var(--light);border-radius:1.1rem;box-shadow:0 10px 35px #193c4d0d;padding:clamp(1rem,3vw,2rem);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.5rem 1.5rem;align-items:start}
.story h2{font-size:clamp(1.5rem,3vw,2.1rem)}.story .tag{color:var(--sea);font-weight:700;font-size:.78rem;letter-spacing:.08em;text-transform:uppercase}
.story p{max-width:75ch;color:#314d5a;margin:.4rem 0}.story .src{font-size:.82rem;color:#617681}
.story nav{display:flex;gap:.5rem;grid-row:span 2}.story nav button{min-height:44px;padding:.4rem .9rem;border-radius:100px;border:1px solid #cbdedb;background:#edf5f3;font-weight:600}.story nav button:disabled{opacity:.45}
.book,.more{margin:1.6rem 0 0}.book>p{margin:.15rem 0 .8rem;color:#4d6573}.book h2,.more h2{font-size:1.6rem}
.cards{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:.7rem}
.cards a{display:flex;flex-direction:column;gap:.2rem;height:100%;padding:.9rem 1rem;border:1px solid var(--line);border-radius:1rem;background:var(--light);text-decoration:none;color:var(--ink)}
.cards a:hover{border-color:var(--sea);box-shadow:0 6px 20px #0c304518}.cards b{font-size:1.02rem}.cards small{color:#4d6573}
.cards i{font-style:normal;font-weight:700;font-size:.72rem;letter-spacing:.04em;text-transform:uppercase;color:var(--sea)}
.tiles{list-style:none;padding:0;margin:.7rem 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(190px,1fr));gap:.6rem}
.tiles a{display:grid;align-content:end;min-height:104px;padding:.8rem .95rem;border-radius:1rem;color:#fff;text-decoration:none;background:linear-gradient(135deg,var(--c1),var(--c2));position:relative;overflow:hidden}
.tiles a::before{content:"360°";position:absolute;inset-inline-end:-4px;top:-12px;font:700 56px/1 Georgia,serif;color:#ffffff1f}
.tiles b{font-size:1.05rem}.tiles small{opacity:.9;font-size:.8rem}.tiles a:hover{filter:brightness(1.08)}
footer{font-size:.85rem;margin:1.5rem 0 .5rem;text-align:center;color:#617681}
[hidden]{display:none!important}
.viewer:fullscreen{border-radius:0;display:flex;flex-direction:column}.viewer:fullscreen .scene{height:auto;flex:1}
@media(max-width:700px){.top nav{order:3;width:100%;justify-content:space-between;margin:0}main{padding:0 0 1rem}.viewer{border-radius:0}
.scene{height:calc(100svh - 170px);min-height:460px}.chip{top:.6rem;inset-inline-start:.6rem;padding:.45rem .7rem}.chip h1{font-size:1.05rem}.chip b{font-size:.85rem}
.icon-btn{top:.6rem;inset-inline-end:.6rem}.nikos{bottom:4.9rem;inset-inline-start:.5rem;max-width:calc(100% - 1rem)}.nikos img{width:42px;height:42px}.nikos p{font-size:.88rem}
.stops{padding:.5rem .5rem .6rem}.stops button{min-height:42px;font-size:.82rem}.intro h2{font-size:2.3rem}.intro img{width:64px;height:64px}
.bar2 .offer{display:none!important}.icon-btn .offer-ic:not([hidden]){display:grid}
.bar2{position:sticky;bottom:0;z-index:7;padding:.5rem max(.5rem,env(safe-area-inset-left)) calc(.5rem + env(safe-area-inset-bottom))}.bar2 .listen{flex:1}.bar2 .hint{display:none}
.story{grid-template-columns:1fr;margin-inline:.7rem}.story nav{grid-row:auto}.book,.more{margin-inline:.7rem}.map{inset-inline-end:.6rem;top:3.8rem}}
@media(prefers-reduced-motion:reduce){.scene.drift>iframe{animation:none;width:100%;left:0}.nikos.speaking img{animation:none}.walk,.scene>iframe{transition:opacity .3s}.scene>iframe.leave,.scene>iframe.come{transform:none;filter:none}.walk.on .ic{animation:none}}
@media(max-width:700px){.walk{bottom:4.6rem}}
.mp-back{position:fixed;inset:0;z-index:50;display:grid;align-items:end;justify-items:center;padding:16px;background:rgba(5,18,30,.55);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);opacity:0;transition:opacity .2s}
.mp-back.open{opacity:1}
.mp{width:min(760px,100%);max-height:min(82vh,640px);overflow:auto;padding:18px 18px 20px;border-radius:22px;background:#0f2a3d;color:#fff;box-shadow:0 24px 60px rgba(0,0,0,.4);transform:translateY(16px);transition:transform .2s}
.mp-back.open .mp{transform:none}
.mp-head{display:flex;align-items:center;gap:12px;margin:0 0 14px}.mp-head h2{margin:0;flex:1;font:600 1.35rem/1.2 Georgia,serif;color:#fff}
.mp-x{flex:none;width:40px;height:40px;border-radius:50%;border:1px solid #ffffff40;background:#ffffff14;color:#fff;font-size:1.3rem;line-height:1;cursor:pointer}.mp-x:hover,.mp-x:focus-visible{background:#ffffff2a}
.mp ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.mp a{position:relative;display:grid;align-content:end;gap:4px;min-height:118px;padding:14px;border-radius:16px;color:#fff;text-decoration:none;overflow:hidden;background:linear-gradient(135deg,var(--c1),var(--c2));transition:transform .15s,box-shadow .15s}
.mp a::before{content:"360°";position:absolute;inset-inline-end:-5px;top:-14px;font:700 64px/1 Georgia,serif;letter-spacing:-.04em;color:#ffffff21;pointer-events:none}
.mp a svg{position:absolute;top:12px;inset-inline-start:14px;width:28px;height:28px}.mp a b{font-size:1.02rem;line-height:1.2}.mp a small{font-size:.8rem;opacity:.92}
.mp a:hover,.mp a:focus-visible{transform:translateY(-2px);box-shadow:0 8px 20px rgba(0,0,0,.3)}.mp a:focus-visible{outline:3px solid #f3c784;outline-offset:2px}
@media(max-width:700px){.mp-back{padding:0}.mp{border-radius:22px 22px 0 0;padding-bottom:max(20px,env(safe-area-inset-bottom))}.mp ul{grid-template-columns:repeat(2,minmax(0,1fr))}.mp a{min-height:104px}}
@media(prefers-reduced-motion:reduce){.mp-back,.mp,.mp a{transition:none}}
.credit{display:none;margin-inline-start:auto;color:#fff;font-weight:700;font-size:.85rem;text-decoration:none;padding:.4rem .75rem;border-radius:100px;background:#ffffff1a}.credit:hover,.credit:focus-visible{background:#ffffff33}
.emb{margin:1.6rem 0 0;background:var(--light);border-radius:1.1rem;box-shadow:0 10px 35px #193c4d0d;padding:clamp(1rem,3vw,1.6rem)}.emb h2{font-size:1.35rem;margin:0}.emb>p{margin:.3rem 0 .8rem;color:#4d6573;max-width:75ch}
.emb textarea{display:block;width:100%;font:12.5px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;color:#102f46;background:#f4f7f5;border:1px solid var(--line);border-radius:.7rem;padding:.7rem;resize:vertical;direction:ltr}
.emb-row{display:flex;flex-wrap:wrap;align-items:center;gap:.6rem 1rem;margin-top:.7rem}.emb-row .btn{min-height:44px}#emb-ok{color:#1f7a4d;font-weight:700}#emb-all{margin-inline-start:auto;font-weight:600}
html.embed .top,html.embed .story,html.embed .book,html.embed .more,html.embed .emb,html.embed footer{display:none}
html.embed body{background:var(--night)}html.embed main{padding:0;max-width:none}
html.embed .viewer{border-radius:0;box-shadow:none;height:100vh;height:100svh;display:flex;flex-direction:column}
html.embed .scene{height:auto!important;min-height:0!important;flex:1}html.embed .bar2{position:static}html.embed .bar2 .hint{display:none}html.embed .credit{display:inline-flex}
@media(max-width:700px){.emb{margin-inline:.7rem}}
.all-stops{margin:1.6rem .7rem 0;background:var(--light);border-radius:1.1rem;box-shadow:0 10px 35px #193c4d0d;padding:clamp(1rem,3vw,1.6rem)}
.all-stops h2{font-size:1.45rem;margin:0 0 .6rem}
.all-stops ol{margin:0;padding-inline-start:1.3rem;display:grid;gap:1rem;max-width:80ch}
.all-stops li::marker{font-weight:700;color:#1B6C9E}
.all-stops h3{font-size:1.08rem;margin:0}
.all-stops .as-tag{margin:.1rem 0 .25rem;font-size:.82rem;font-weight:600;color:#617681}
.all-stops li p{margin:.2rem 0 0;line-height:1.55;color:#24424f}
html.embed .all-stops{display:none}
</style>
</head>
<body>
<header class="top"><a class="home" href="/"><img src="/img/logo-160.webp" alt="" width="32" height="32">Rhodes Travellers</a>
<nav aria-label="Rhodes Travellers"><a id="n-old" href="/guides/rhodes-immersive-360/">Old Town 360°</a><a id="n-lindos" href="/guides/lindos-immersive-360/">Lindos 360°</a><a id="n-car" href="/car-rental/">Rent a car</a><a id="n-guides" href="/guides/">Guides</a></nav><select id="lang" class="lang" aria-label="Language"></select></header>
<main>
<section class="viewer" id="viewer" aria-label="Panorama viewer">
  <div class="scene" id="scene"><iframe id="pano" title="Panorama" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe><iframe id="pano2" class="back" title="Panorama" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen tabindex="-1" aria-hidden="true"></iframe>
    <div class="chip glass"><small id="counter"></small><h1 id="h1">__TITLE__</h1><b id="stop-name"></b></div>
    <div class="icon-btn"><button class="glass" id="map-button" type="button" aria-controls="map" aria-expanded="false" aria-label="Map">🗺</button><button class="glass" id="cc" type="button" aria-pressed="true" aria-label="Captions">CC</button><button class="glass" id="full" type="button" aria-label="Fullscreen">⛶</button><button class="glass" id="more-button" type="button" aria-haspopup="dialog" aria-label="More 360° tours"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="3.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.6"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.6"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.6"/></svg></button><a class="glass offer-ic" id="offer2" target="_blank" rel="sponsored noopener" hidden></a></div>
    <aside class="map" id="map" hidden><p id="map-title"></p><iframe id="map-frame" title="Map"></iframe></aside>
    <div class="nikos glass" id="nikos" hidden><img src="/img/nikos-face.webp" alt="" width="54" height="54"><div><strong id="nikos-name">Kapetan Nikos</strong><p id="caption"></p></div></div>
    <nav class="stops" id="stops" aria-label="Tour stops"></nav>
    <div class="walk glass" id="walk" hidden aria-live="polite"><div class="row"><span class="ic" id="walk-who" aria-hidden="true">🚶</span><div><b id="walk-to"></b><small id="walk-dist"></small></div></div><div class="track" aria-hidden="true"><span id="walk-done"></span></div></div>
    <div class="intro" id="intro"><div><img src="/img/nikos-face.webp" alt="" width="84" height="84"><small id="intro-meta"></small><h2 id="intro-title">__TITLE__</h2><p id="intro-p"></p>
      <div class="go"><button class="btn sun" id="start" type="button">▶ Tour with Nikos</button><button class="btn" id="explore" type="button">Explore on your own</button></div></div></div>
  </div>
  <div class="bar2">
    <button class="listen" id="listen" type="button">▶ Listen to Nikos</button>
    <button id="auto" type="button" aria-pressed="false">Auto tour</button>
    <button id="prev-scene" type="button" aria-label="Previous stop">←</button>
    <button id="next-scene" type="button" aria-label="Next stop">→</button>
    <a class="offer" id="offer" target="_blank" rel="sponsored noopener" hidden></a>
    <span class="hint" id="hint">Drag to look around</span>
    <a class="credit" id="credit" href="/" target="_blank" rel="noopener">Rhodes Travellers ↗</a>
  </div>
</section>
<article class="story">
  <div><span class="tag" id="tag"></span><h2 id="name" aria-live="polite"></h2><p id="narration"></p><div class="offers" id="offers"></div><p id="message" role="status" hidden></p>
  <p class="src"><span id="by">Panorama</span>: Google Maps · <a id="source" target="_blank" rel="noopener">Open in Google Maps</a></p></div>
  <nav aria-label="Move between stops"><button id="prev" type="button">← Previous</button><button id="next" type="button">Next stop →</button></nav>
</article>
<section class="book" aria-labelledby="book-h"><h2 id="book-h">Plan your visit</h2><p id="book-p"></p><ul class="cards" id="cards"></ul></section>
<section class="more" aria-labelledby="more-h"><h2 id="more-h">More 360° tours</h2><ul class="tiles" id="more"></ul></section>
<section class="all-stops" aria-labelledby="as-h"><h2 id="as-h">__STOPS_H__</h2><ol>__STOPS__</ol></section>
<section class="emb" aria-labelledby="emb-h"><h2 id="emb-h">Embed this tour on your website</h2><p id="emb-p"></p><textarea id="emb-code" rows="5" readonly spellcheck="false" aria-labelledby="emb-h"></textarea><div class="emb-row"><button class="btn sun" id="emb-copy" type="button">Copy code</button><span id="emb-ok" role="status"></span><a id="emb-all" href="/embed/">All tours to embed</a></div></section>
<footer>Panoramas © their authors on Google Maps · <a href="/">rhodestravelers.com</a></footer>
</main>
<div class="mp-back" id="more-panel" hidden><div class="mp" role="dialog" aria-modal="true" aria-labelledby="mp-h"><div class="mp-head"><h2 id="mp-h">More 360° tours</h2><button type="button" class="mp-x" id="mp-x" aria-label="×">×</button></div><ul id="mp-list"></ul></div></div>
<audio id="voice" preload="none"></audio>
<script id="tour-data" type="application/json">__DATA__</script>
<script id="tour-i18n" type="application/json">__I18N__</script>
<script>
(function(){
const byId=id=>document.getElementById(id), D=JSON.parse(byId('tour-data').textContent), I=JSON.parse(byId('tour-i18n').textContent);
const PL=document.documentElement.dataset.lang||'en', qs=new URLSearchParams(location.search), q=qs.get('lang'), EMB=qs.get('embed')==='1';
const path=c=>(c==='en'?'':'/'+c)+'/guides/'+D.slug+'/';   // every language has its own address
if(q&&I[q]&&q!==PL){ location.replace(path(q)+(EMB?'?embed=1':'')+location.hash); return; }   // old ?lang=xx links
const L=I[PL]?PL:'en', T=I[L], U=T.ui, rtl=L==='he';
const tourUrl=s=>s==='rhodes-immersive-360'?'/guides/'+s+'/?lang='+L:(L==='en'?'':'/'+L)+'/guides/'+s+'/';
document.documentElement.lang=L; document.documentElement.dir=rtl?'rtl':'ltr';
const voice=byId('voice'), scene=byId('scene'), frames=[byId('pano'),byId('pano2')], stops=D.stops.map((s,i)=>Object.assign({},s,T.stops[i]||I.en.stops[i]));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
let current=-1, auto=false, captions=true, timer=0, reading=false, front=0, seen=new Set();
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const set=(id,v)=>{const e=byId(id); if(e&&v!=null) e.textContent=v;};
set('h1',T.title); set('intro-title',T.title);
set('intro-p',U.intro); set('intro-meta',U.stopsN.replace('{n}',stops.length)+' · '+U.audioGuide); set('start',U.start); set('explore',U.explore);
set('hint',U.drag); set('listen',U.listen); set('auto',U.auto); set('prev',U.prev); set('next',U.next); set('by',U.by.replace(/[:：]\s*$/,'')); set('source',U.open);
byId('map-button').setAttribute('aria-label',U.map); byId('full').setAttribute('aria-label',U.full); byId('cc').setAttribute('aria-label',U.cc);
byId('prev-scene').setAttribute('aria-label',U.prevStop); byId('next-scene').setAttribute('aria-label',U.nextStop);
if(rtl){byId('prev-scene').textContent='→'; byId('next-scene').textContent='←';}
set('n-old',U.oldTown); set('n-car',U.car); set('n-guides',U.guides); set('n-lindos',T.lindos||'Lindos 360°'); set('nikos-name',U.captain);
const lk=T.links||{}; byId('n-old').href=tourUrl('rhodes-immersive-360'); byId('n-lindos').href=tourUrl('lindos-immersive-360');
if(lk.car) byId('n-car').href=lk.car; if(lk.guides) byId('n-guides').href=lk.guides;
const sel=byId('lang'); sel.setAttribute('aria-label',U.lang);
Object.keys(I).forEach(c=>{const o=document.createElement('option'); o.value=c; o.lang=c; o.textContent=I[c].name; if(c===L) o.selected=true; sel.appendChild(o);});
sel.onchange=()=>{ location.href=path(sel.value); };
set('book-h',U.bookH); set('book-p',U.bookP); set('more-h',U.more);
T.cards.forEach(c=>{const li=document.createElement('li'), a=document.createElement('a'); a.href=c.url; if(c.ext){a.target='_blank'; a.rel='sponsored noopener';}
  const i=document.createElement('i'), b=document.createElement('b'), s=document.createElement('small'); i.textContent=c.k; b.textContent=c.t; s.textContent=c.d; a.append(i,b,s); li.append(a); byId('cards').append(li);});
D.more.forEach(m=>{const li=document.createElement('li'), a=document.createElement('a'), b=document.createElement('b'), s=document.createElement('small');
  a.href=tourUrl(m.slug); a.style.setProperty('--c1',m.c[0]); a.style.setProperty('--c2',m.c[1]); b.textContent=m.title[L]||m.title.en; s.textContent=U.stopsN.replace('{n}',m.n); a.append(b,s); li.append(a); byId('more').append(li);});
const pills=stops.map((stop,index)=>{const b=document.createElement('button'), n=document.createElement('i'), bar=document.createElement('span');
  b.type='button'; n.textContent=index+1; bar.className='bar'; b.append(n, stop.name, bar); b.onclick=()=>{stopAuto(); go(index,false);}; byId('stops').append(b); return b;});
// distances and the little route map used between stops
const R=6371000, rad=x=>x*Math.PI/180;
function dist(a,b){const dl=rad(b.lat-a.lat), dn=rad(b.lon-a.lon), h=Math.sin(dl/2)**2+Math.cos(rad(a.lat))*Math.cos(rad(b.lat))*Math.sin(dn/2)**2; return 2*R*Math.asin(Math.sqrt(h));}
const CAR='<svg width="58" height="30" viewBox="0 0 58 30" aria-hidden="true"><path d="M4 21c0-4 2-6 6-6.6l6-6.2C18 6.7 20 6 22.5 6h12c2.4 0 4.3.9 5.8 2.6l5 5.6 4.4.6c3.3.5 5.3 2.6 5.3 5.6V23H4z" fill="#f3c784"/><path d="M18.5 14l4.5-4.6c.6-.6 1.4-.9 2.3-.9h5.2v5.5zm15 0V8.5h1.4c1.3 0 2.4.5 3.2 1.4l3.6 4.1z" fill="#0b2638" opacity=".75"/><circle cx="15" cy="23.5" r="5" fill="#0b2638" stroke="#f3c784" stroke-width="2"/><circle cx="44" cy="23.5" r="5" fill="#0b2638" stroke="#f3c784" stroke-width="2"/></svg>';
function walkTo(from,to){ return new Promise(async done=>{
  const m=dist(stops[from],stops[to]), boat=D.stops[to].by==='boat', drive=boat||m>1500, w=byId('walk'), bar=byId('walk-done'), who=byId('walk-who');
  const cur=frames[front], nxt=frames[1-front], span=reduce?600:(drive?3600:2800), t0=performance.now();
  if(boat) who.textContent='⛵'; else if(drive) who.innerHTML=CAR; else who.textContent='🚶';
  who.style.transform=boat?'':(drive?rtl:!rtl)?'scaleX(-1)':'';   // the walker emoji faces left, our car faces right
  set('walk-to',(boat?(U.sail||U.drive):drive?U.drive:U.walk).replace('{name}',stops[to].name));
  set('walk-dist', drive||m<25 ? '' : '\u2066'+Math.round(m/10)*10+' m\u2069');   // straight-line distance only makes sense on foot
  scene.classList.add('walking'); scene.classList.remove('drift'); bar.style.width='0';
  w.hidden=false; requestAnimationFrame(()=>w.classList.add('on'));
  (function step(now){ const p=Math.min(1,(now-t0)/span); bar.style.width=(p*100)+'%'; if(p<1) requestAnimationFrame(step); })(t0);
  // load the next panorama behind this one, step "forward" into the current view, then let the next one settle in
  nxt.className='back come'; nxt.src=stops[to].embed;
  const loaded=new Promise(r=>{ nxt.onload=()=>setTimeout(r,500); setTimeout(r,4500); });
  requestAnimationFrame(()=>cur.classList.add('leave'));
  await Promise.all([loaded, sleep(span*.55)]);
  nxt.classList.remove('back'); cur.classList.add('back'); cur.removeAttribute('tabindex'); nxt.removeAttribute('aria-hidden');
  requestAnimationFrame(()=>requestAnimationFrame(()=>nxt.classList.remove('come')));
  front=1-front; show(to,true);
  await sleep(Math.max(600, span-(performance.now()-t0)));
  w.classList.remove('on'); scene.classList.remove('walking');
  setTimeout(()=>{ w.hidden=true; cur.className='back'; cur.setAttribute('tabindex','-1'); cur.setAttribute('aria-hidden','true'); cur.removeAttribute('src'); },1100);
  done();
});}
function syncMap(){ if(byId('map').hidden) return; const s=stops[current]; set('map-title',s.name);
  const p=new URLSearchParams({bbox:[s.lon-.004,s.lat-.0025,s.lon+.004,s.lat+.0025].join(','),layer:'mapnik',marker:s.lat+','+s.lon}); byId('map-frame').src='https://www.openstreetmap.org/export/embed.html?'+p; }
const OT=T.offerTxt||[];
function offers(i){ const s=stops[i], o=byId('offer'), box=byId('offers'); box.textContent='';
  const add=(cls,ic,line,btn,href)=>{ const a=document.createElement('a'); a.className=cls; a.href=href; a.target='_blank'; a.rel=(cls==='car'?'noopener':'sponsored noopener');
    const x=document.createElement('span'); x.className='ic'; x.setAttribute('aria-hidden','true'); x.textContent=ic; const t=document.createElement('span'); t.textContent=line; const b=document.createElement('b'); b.textContent=btn+(rtl?' ↖':' ↗'); a.append(x,t,b); box.append(a); };
  if(T.car) add('car','🚗',OT[3]||'',OT[2]||'',T.car);
  if(s.offer) add('tour','🎟',(OT[1]||'').replace('{stop}',T.offerPlace||s.name),OT[0]||'',s.offer);
  const pill=(href,rel,ic,lbl)=>{ o.href=href; o.rel=rel; o.textContent=''; const i=document.createElement('span'); i.setAttribute('aria-hidden','true'); i.textContent=ic; const l=document.createElement('span'); l.className='lbl'; l.textContent=lbl; o.append(i,l); o.title=lbl; o.setAttribute('aria-label',lbl); o.hidden=false;
    const o2=byId('offer2'); o2.href=href; o2.rel=rel; o2.textContent=ic; o2.title=lbl; o2.setAttribute('aria-label',lbl); o2.hidden=false; };
  if(T.car) pill(T.car,'noopener','🚗',OT[2]||''); else if(s.offer) pill(s.offer,'sponsored noopener','🎟',OT[0]||''); else { o.hidden=true; byId('offer2').hidden=true; } }
function show(index,loaded){ const s=stops[index]; current=index; seen.add(index); const pano=frames[front]; offers(index);
  set('stop-name',s.name); set('counter',(index+1)+' / '+stops.length+' · '+s.tag); set('name',s.name); set('tag',s.tag); set('narration',s.story); set('caption',s.story);
  byId('source').href='https://www.google.com/maps/@?api=1&map_action=pano&viewpoint='+s.lat+','+s.lon+'&heading='+s.heading;
  pano.title=s.name+' · Google Maps'; if(!loaded) pano.src=s.embed;
  byId('prev').disabled=byId('prev-scene').disabled=index===0; byId('next').disabled=byId('next-scene').disabled=index===stops.length-1;
  pills.forEach((m,i)=>{ i===index?m.setAttribute('aria-current','step'):m.removeAttribute('aria-current'); m.classList.toggle('seen',seen.has(i)); m.querySelector('.bar').style.width='0'; });
  const rt=byId('stops'), mk=pills[index]; rt.scrollTo({left:mk.offsetLeft-(rt.clientWidth-mk.offsetWidth)/2,behavior:'smooth'});
  if(s.audio) voice.src=s.audio; else voice.removeAttribute('src'); byId('message').hidden=true; syncMap(); }
async function go(index,walk){ if(!stops[index]||index===current) return; clearTimeout(timer); reading=false; voice.pause();
  if(walk&&current>=0) await walkTo(current,index); else show(index);
  if(auto) setTimeout(play,900); }
function nextAuto(){ if(!auto) return; if(current<stops.length-1) timer=setTimeout(()=>go(current+1,true),1400); else { stopAuto(); set('message',U.end); byId('message').hidden=false; byId('nikos').hidden=false; set('caption',U.end); } }
async function play(){ const at=current; clearTimeout(timer); byId('nikos').hidden=!captions; set('caption',stops[at].story);
  try{ if(!voice.getAttribute('src')) throw new Error('none'); await voice.play(); }
  catch(e){ if(at!==current||e.name==='AbortError') return; if(auto){ reading=true; setDrift(); timer=setTimeout(()=>{reading=false; nextAuto();}, Math.min(26000,Math.max(7000,stops[at].story.length*65))); } else { set('message',U.noAudio); byId('message').hidden=false; } } }
function setDrift(){ scene.classList.toggle('drift', auto && !reduce && !scene.classList.contains('walking') && (!voice.paused || reading)); }
function startAuto(){ auto=true; byId('auto').setAttribute('aria-pressed','true'); }
function stopAuto(){ auto=false; reading=false; clearTimeout(timer); byId('auto').setAttribute('aria-pressed','false'); setDrift(); }
const uncover=()=>{ byId('intro').hidden=true; };
byId('start').onclick=()=>{ uncover(); startAuto(); play(); };
byId('explore').onclick=()=>{ uncover(); byId('nikos').hidden=true; };
byId('auto').onclick=()=>{ uncover(); if(auto){ stopAuto(); return; } startAuto(); if(voice.paused) play(); };
byId('next').onclick=()=>{ stopAuto(); go(current+1,true); byId('viewer').scrollIntoView({block:'start'}); };
byId('prev').onclick=()=>{ stopAuto(); go(current-1,false); byId('viewer').scrollIntoView({block:'start'}); };
byId('prev-scene').onclick=()=>{ uncover(); stopAuto(); go(current-1,false); }; byId('next-scene').onclick=()=>{ uncover(); stopAuto(); go(current+1,true); };
document.addEventListener('keydown',e=>{ if(e.target.closest('input,select,textarea')||!byId('more-panel').hidden) return; const f=rtl?-1:1;
  if(e.key==='ArrowRight'){ uncover(); stopAuto(); go(current+f,f>0);} if(e.key==='ArrowLeft'){ uncover(); stopAuto(); go(current-f,f<0);} });
byId('cc').onclick=()=>{ captions=!captions; byId('cc').setAttribute('aria-pressed',String(captions)); byId('nikos').hidden=!captions||(voice.paused&&!auto); };
// embedding: on other sites every link opens a new tab; the code below the tour is ready to copy
if(EMB) document.addEventListener('click',e=>{ const a=e.target.closest('a'); if(a&&a.href){ a.target='_blank'; a.rel='noopener'; } },true);
const E=T.embed||[], pageUrl='https://rhodestravelers.com'+path(L), ex=v=>String(v).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
byId('credit').href=pageUrl; set('emb-h',E[0]); set('emb-p',E[1]); set('emb-copy',E[2]); byId('emb-all').textContent=(E[4]||'')+(rtl?' ←':' →');
byId('emb-code').value='<iframe src="'+pageUrl+'?embed=1" width="100%" height="560" style="border:0;border-radius:12px;max-width:100%" title="'+ex(T.title)+'" loading="lazy" allow="fullscreen; autoplay" allowfullscreen></iframe>\n'
  +'<p style="margin:6px 0 0;font:14px/1.4 sans-serif"><a href="'+pageUrl+'">'+ex(T.title+': '+(T.tagline||''))+'</a> · Rhodes Travellers</p>';
byId('emb-copy').onclick=async()=>{ const t=byId('emb-code'); try{ await navigator.clipboard.writeText(t.value); }catch(err){ t.select(); document.execCommand('copy'); } set('emb-ok',E[3]); setTimeout(()=>set('emb-ok',''),2500); };
const RING='<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2"><ellipse cx="17" cy="17" rx="15" ry="6.5"/><path d="M17 4v8M14 9l3 3 3-3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="17" cy="17" r="2.2" fill="#fff" stroke="none"/></svg>';
const mpb=byId('more-button'), mp=byId('more-panel'); let mpFrom=null; mpb.setAttribute('aria-label',U.more); mpb.title=U.more; set('mp-h',U.more);
D.more.forEach(m=>{const li=document.createElement('li'), a=document.createElement('a'), b=document.createElement('b'), s=document.createElement('small');
  a.href=tourUrl(m.slug); a.style.setProperty('--c1',m.c[0]); a.style.setProperty('--c2',m.c[1]); a.innerHTML=RING; b.textContent=m.title[L]||m.title.en; s.textContent=U.stopsN.replace('{n}',m.n); a.append(b,s); li.append(a); byId('mp-list').append(li);});
function mpOpen(){ mpFrom=document.activeElement; mp.hidden=false; requestAnimationFrame(()=>mp.classList.add('open')); const a=mp.querySelector('a'); if(a) a.focus(); }
function mpClose(){ mp.classList.remove('open'); setTimeout(()=>{mp.hidden=true;},200); if(mpFrom&&mpFrom.focus) mpFrom.focus(); }
mpb.onclick=mpOpen; byId('mp-x').onclick=mpClose; mp.addEventListener('click',e=>{ if(e.target===mp) mpClose(); });
document.addEventListener('keydown',e=>{ if(e.key==='Escape'&&!mp.hidden) mpClose(); });
byId('map-button').onclick=()=>{const m=byId('map'); m.hidden=!m.hidden; byId('map-button').setAttribute('aria-expanded',String(!m.hidden)); syncMap();};
const full=byId('full'); full.hidden=!document.fullscreenEnabled;
full.onclick=async()=>{try{ if(document.fullscreenElement) await document.exitFullscreen(); else await byId('viewer').requestFullscreen(); }catch{ full.hidden=true; }};
const listen=byId('listen');
listen.onclick=()=>{ uncover(); if(!voice.paused){ voice.pause(); stopAuto(); return; } play(); };
voice.addEventListener('timeupdate',()=>{ const b=pills[current]&&pills[current].querySelector('.bar'); if(b&&voice.duration) b.style.width=(100*voice.currentTime/voice.duration)+'%'; });
voice.addEventListener('ended',()=>{ const b=pills[current].querySelector('.bar'); b.style.width='100%'; nextAuto(); });
for(const ev of ['play','pause','ended','emptied']) voice.addEventListener(ev,()=>{ const on=!voice.paused&&!voice.ended; listen.textContent=on?U.pause:U.listen; byId('nikos').classList.toggle('speaking',on); setDrift(); });
window.addEventListener('blur',()=>{ if(frames.includes(document.activeElement)) scene.classList.remove('drift'); });   // the visitor took over the panorama
show(0);
})();
</script>
</body>
</html>
"""

PLAYER_TXT = {   # start, explore, auto, walk, drive, end, captions, captain, intro
    "en": ("▶ Tour with Nikos", "Explore on your own", "Auto tour", "Walking to {name}", "Driving to {name}", "End of the tour. Thanks for walking with Nikos!", "Captions", "Kapetan Nikos", "Nikos takes you from stop to stop and tells the story. Drag the picture any time to look around."),
    "he": ("▶ סיור עם ניקוס", "סיור עצמאי", "סיור רציף", "הולכים אל {name}", "נוסעים אל {name}", "סוף הסיור. תודה שטיילתם עם ניקוס!", "כתוביות", "קפטן ניקוס", "ניקוס לוקח אתכם מתחנה לתחנה ומספר את הסיפור. אפשר לגרור את התמונה בכל רגע כדי להסתכל מסביב."),
    "el": ("▶ Ξενάγηση με τον Νίκο", "Εξερευνήστε μόνοι σας", "Αυτόματη ξενάγηση", "Περπατάμε προς: {name}", "Οδηγούμε προς: {name}", "Τέλος της ξενάγησης. Ευχαριστούμε που περπατήσατε με τον Νίκο!", "Υπότιτλοι", "Καπετάν Νίκος", "Ο Νίκος σας πηγαίνει από στάση σε στάση και σας λέει την ιστορία. Σύρετε την εικόνα όποτε θέλετε για να κοιτάξετε γύρω."),
    "fr": ("▶ Visite avec Nikos", "Explorer seul", "Visite automatique", "En marche vers {name}", "En route vers {name}", "Fin de la visite. Merci d’avoir marché avec Nikos !", "Sous-titres", "Capitaine Nikos", "Nikos vous emmène d’étape en étape et raconte l’histoire. Faites glisser l’image à tout moment pour regarder autour."),
    "de": ("▶ Tour mit Nikos", "Selbst erkunden", "Automatische Tour", "Zu Fuß zu: {name}", "Mit dem Auto zu: {name}", "Ende der Tour. Danke, dass Sie mit Nikos unterwegs waren!", "Untertitel", "Kapitän Nikos", "Nikos führt Sie von Station zu Station und erzählt die Geschichte. Ziehen Sie das Bild jederzeit, um sich umzusehen."),
    "it": ("▶ Tour con Nikos", "Esplora da solo", "Tour automatico", "A piedi verso {name}", "In auto verso {name}", "Fine del tour. Grazie per aver camminato con Nikos!", "Sottotitoli", "Capitano Nikos", "Nikos vi porta di tappa in tappa e racconta la storia. Trascinate l’immagine quando volete per guardarvi intorno."),
    "es": ("▶ Tour con Nikos", "Explorar por tu cuenta", "Tour automático", "Caminando hacia {name}", "Conduciendo hacia {name}", "Fin del tour. ¡Gracias por caminar con Nikos!", "Subtítulos", "Capitán Nikos", "Nikos os lleva de parada en parada y cuenta la historia. Arrastrad la imagen cuando queráis para mirar alrededor."),
    "nl": ("▶ Tour met Nikos", "Zelf ontdekken", "Automatische tour", "Lopen naar {name}", "Rijden naar {name}", "Einde van de tour. Bedankt voor het wandelen met Nikos!", "Ondertitels", "Kapitein Nikos", "Nikos neemt je mee van stop naar stop en vertelt het verhaal. Sleep op elk moment aan het beeld om rond te kijken."),
    "pl": ("▶ Zwiedzanie z Nikosem", "Zwiedzaj sam", "Zwiedzanie automatyczne", "Idziemy do: {name}", "Jedziemy do: {name}", "Koniec wycieczki. Dziękujemy za spacer z Nikosem!", "Napisy", "Kapitan Nikos", "Nikos prowadzi was od przystanku do przystanku i opowiada historię. W każdej chwili przeciągnij obraz, by się rozejrzeć."),
    "cs": ("▶ Prohlídka s Nikosem", "Prozkoumat sám", "Automatická prohlídka", "Jdeme k: {name}", "Jedeme k: {name}", "Konec prohlídky. Díky, že jste šli s Nikosem!", "Titulky", "Kapitán Nikos", "Nikos vás provede od zastávky k zastávce a vypráví příběh. Obrázkem můžete kdykoli táhnout a rozhlédnout se."),
    "hu": ("▶ Túra Nikosszal", "Felfedezés egyedül", "Automatikus túra", "Séta ide: {name}", "Autóval ide: {name}", "A túra véget ért. Köszönjük, hogy Nikosszal sétáltál!", "Felirat", "Nikosz kapitány", "Nikosz megállóról megállóra visz, és elmeséli a történetet. Bármikor húzd el a képet, hogy körülnézz."),
    "sv": ("▶ Tur med Nikos", "Utforska själv", "Automatisk tur", "Promenad till {name}", "Bilfärd till {name}", "Slut på turen. Tack för att du gick med Nikos!", "Undertexter", "Kapten Nikos", "Nikos tar dig från stopp till stopp och berättar historien. Dra i bilden när som helst för att se dig omkring."),
    "da": ("▶ Tur med Nikos", "Udforsk selv", "Automatisk tur", "Vi går til {name}", "Vi kører til {name}", "Turen er slut. Tak fordi du gik med Nikos!", "Undertekster", "Kaptajn Nikos", "Nikos tager dig fra stop til stop og fortæller historien. Træk i billedet når som helst for at se dig omkring."),
    "no": ("▶ Tur med Nikos", "Utforsk selv", "Automatisk tur", "Vi går til {name}", "Vi kjører til {name}", "Turen er slutt. Takk for at du gikk med Nikos!", "Undertekster", "Kaptein Nikos", "Nikos tar deg fra stopp til stopp og forteller historien. Dra i bildet når som helst for å se deg rundt."),
    "fi": ("▶ Kierros Nikoksen kanssa", "Tutki itse", "Automaattinen kierros", "Kävellään kohteeseen: {name}", "Ajetaan kohteeseen: {name}", "Kierros päättyi. Kiitos, että kävelit Nikoksen kanssa!", "Tekstitys", "Kapteeni Nikos", "Nikos vie sinut pysäkiltä toiselle ja kertoo tarinan. Voit vetää kuvaa milloin tahansa ja katsella ympärillesi."),
}
PLAYER_KEYS = ("start", "explore", "auto", "walk", "drive", "end", "cc", "captain", "intro")
SAIL_TXT = {"en": "Sailing to {name}", "he": "מפליגים אל {name}", "el": "Πλέουμε προς: {name}", "fr": "En bateau vers {name}",
            "de": "Mit dem Boot zu: {name}", "it": "In barca verso {name}", "es": "Navegando hacia {name}", "nl": "Varen naar {name}",
            "pl": "Płyniemy do: {name}", "cs": "Plujeme k: {name}", "hu": "Hajóval ide: {name}", "sv": "Vi seglar till {name}",
            "da": "Vi sejler til {name}", "no": "Vi seiler til {name}", "fi": "Purjehditaan kohteeseen: {name}"}   # stops marked "by": "boat"


STOPS_H = {"en": "The tour, stop by stop", "he": "הסיור, תחנה אחרי תחנה", "el": "Η περιήγηση, στάση προς στάση", "fr": "La visite, étape par étape",
           "de": "Die Tour, Station für Station", "it": "Il tour, tappa per tappa", "es": "El recorrido, parada a parada", "nl": "De tour, stop voor stop",
           "pl": "Wycieczka, przystanek po przystanku", "cs": "Prohlídka zastávku po zastávce", "hu": "A túra megállóról megállóra",
           "sv": "Turen, stopp för stopp", "da": "Turen, stop for stop", "no": "Turen, stopp for stopp", "fi": "Kierros pysäkki pysäkiltä"}


STATIC_IDS = (("hint", "drag"), ("listen", "listen"), ("auto", "auto"), ("prev", "prev"), ("next", "next"), ("source", "open"),
              ("start", "start"), ("explore", "explore"), ("intro-p", "intro"), ("book-h", "bookH"), ("more-h", "more"), ("mp-h", "more"), ("n-old", "oldTown"), ("n-car", "car"), ("n-guides", "guides"))


def static_ui(page, ui):
    """the player's buttons and headings already in the page's language in the HTML (the script sets the same words later)"""
    for el, key in STATIC_IDS:
        if isinstance(ui.get(key), str) and ui[key]:
            page = re.sub(r'(id="%s"[^>]*>)[^<]*' % el, lambda m: m.group(1) + esc(ui[key]), page, count=1)
    return page


def stops_html(stops):
    """every stop's name and Kapetan Nikos's text as plain page text, in the page's language (readable without the player, and by Google)"""
    return "".join('<li><h3>%s</h3>%s<p>%s</p></li>' % (esc(st["name"]), ('<p class="as-tag">%s</p>' % esc(st["tag"])) if st.get("tag") else "", esc(st["story"]))
                   for st in stops)


def build_tours(rh_dir, gyg_url, car_langs, languages):
    """Write every tour page; returns the list of page URLs (for the sitemap)."""
    tours = load_tours()
    if not tours:
        return []
    with open(os.path.join(TOUR_DIR, "_ui.json"), encoding="utf-8") as fh:
        extra = json.load(fh)
    with open(os.path.join(ROOT_DIR, "templates", "lindos-tour-i18n.json"), encoding="utf-8") as fh:
        base_ui = {k: v["ui"] for k, v in json.load(fh).items()}
    names = {k: v for k, v in languages}
    more_all = ([{"slug": s, "title": t, "n": OLDER_STOPS[s], "c": HOME_THEME.get(s)} for s, t in OLDER_TOURS]
                + [{"slug": t["slug"], "title": t["title"], "n": len(t["stops"]), "c": HOME_THEME.get(t["slug"], ("#0B2A4A", "#1B6C9E"))} for t in tours])
    urls, pages, datas = [], {}, {}
    for tour in tours:
        slug = tour["slug"]
        data = {"slug": slug, "stops": [{"embed": embed_url(s), "lat": s["lat"], "lon": s["lon"], "heading": s.get("heading", 0), "by": s.get("by")} for s in tour["stops"]],
                "more": [m for m in more_all if m["slug"] != slug]}
        i18n = {}
        for code in LANG_ORDER:
            rows = tour["text"].get(code)
            if not rows or code not in base_ui:
                continue
            ui = dict(base_ui["en"]); ui.update(base_ui[code])
            ui.update({k: extra.get(code, extra["en"])[k] for k in ("bookH", "bookP", "more")})
            ui.update(zip(PLAYER_KEYS, PLAYER_TXT.get(code, PLAYER_TXT["en"])))
            ui["sail"] = SAIL_TXT.get(code, SAIL_TXT["en"])
            ui.update(stopsN=HOME_TXT.get(code, HOME_TXT["en"])[2], audioGuide=HOME_TXT.get(code, HOME_TXT["en"])[3])
            ex = extra.get(code, extra["en"])
            place = tour["place"].get(code, tour["place"]["en"])
            links = {}
            if code != "en" and code in car_langs:
                links["car"] = "/%s/car-rental/" % code
            if code != "en" and os.path.isfile(os.path.join(rh_dir, code, "guides", "index.html")):
                links["guides"] = "/%s/guides/" % code
            guide = "/guides/%s/" % tour["guide"]
            if code != "en" and os.path.isfile(os.path.join(rh_dir, code, "guides", tour["guide"], "index.html")):
                guide = "/%s/guides/%s/" % (code, tour["guide"])
            cards = [{"k": ex["tour"][0], "t": ex["tour"][1].replace("{place}", place), "d": ex["tour"][2], "url": gyg_url(tour["gyg"], slug, code), "ext": True},
                     {"k": ex["car"][0], "t": ex["car"][1], "d": ex["car"][2], "url": links.get("car", "/car-rental/"), "ext": False},
                     {"k": ex["guide"][0], "t": ex["guide"][1], "d": ex["guide"][2], "url": guide, "ext": False}]
            if tour.get("nocar"):   # an island reached by boat: no rental-car card
                cards = [c for c in cards if c["k"] != ex["car"][0]]
            i18n[code] = {"name": names.get(code, code), "title": tour["title"].get(code, tour["title"]["en"]), "ui": ui, "links": links, "cards": cards,
                          "lindos": LINDOS_TITLE.get(code, "Lindos 360°"),
                          "embed": EMBED_TXT.get(code, EMBED_TXT["en"]), "tagline": TAGLINE.get(code, TAGLINE["en"]),
                          "offerTxt": OFFER_TXT.get(code, OFFER_TXT["en"]),
                          "offerPlace": None if slug in OFFER_NAMED else tour["title"].get(code, tour["title"]["en"]).replace(" 360°", "").replace("360°", "").strip(),
                          "car": (CAR_WHATSAPP + quote("Hi MY WAY! (via Rhodes Travellers) I'd like a quote for a rental car to visit %s. My dates are: "
                                                       % tour["title"]["en"].replace(" 360°", ""))) if slug in CAR_TOURS else None,
                          "stops": [{"name": n, "tag": g, "story": s, "audio": (st.get("audio") or {}).get(code),
                                     "offer": gyg_url((STOP_OFFERS.get(slug) or [])[i] if i < len(STOP_OFFERS.get(slug) or []) else tour["gyg"],
                                                      "%s-s%d" % (slug, i + 1), code)}
                                    for i, ((n, g, s), st) in enumerate(zip(rows, tour["stops"]))]}
        pages[slug], datas[slug] = i18n, data
    for tour in tours:
        slug, i18n = tour["slug"], pages[tour["slug"]]
        alts = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (HREFLANG.get(c, c), tour_url(slug, c)) for c in i18n)
        alts += '\n<link rel="alternate" hreflang="x-default" href="%s">' % tour_url(slug, "en")
        for code, T in i18n.items():
            url, title = tour_url(slug, code), T["title"]
            htitle = "%s: %s | Rhodes Travellers" % (title, TAGLINE.get(code, TAGLINE["en"]))
            if code == "en":
                desc = tour["desc"]
            else:
                first = T["stops"][0]["story"]
                if len(first) > 120:
                    first = first[:120].rsplit(" ", 1)[0] + "…"
                desc = "%s: %s · %s. %s" % (title, T["ui"]["stopsN"].replace("{n}", str(len(T["stops"]))), T["ui"]["audioGuide"], first)
            home = SITE + ("/" if code == "en" else "/%s/" % code)
            ld = {"@context": "https://schema.org", "@graph": [
                {"@type": "TouristTrip", "name": title, "description": desc, "url": url, "image": "%s/%s" % (SITE, tour_image(tour)),
                 "inLanguage": HREFLANG.get(code, code), "isAccessibleForFree": True, "touristType": "Sightseeing",
                 "provider": {"@type": "Organization", "name": "Rhodes Travellers", "url": SITE + "/"},
                 "itinerary": {"@type": "ItemList", "numberOfItems": len(T["stops"]), "itemListElement": [
                     {"@type": "ListItem", "position": i + 1, "item": {"@type": "TouristAttraction", "name": st["name"],
                      "geo": {"@type": "GeoCoordinates", "latitude": src["lat"], "longitude": src["lon"]}}}
                     for i, (st, src) in enumerate(zip(T["stops"], tour["stops"]))]}},
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Rhodes Travellers", "item": home},
                    {"@type": "ListItem", "position": 2, "name": T["ui"]["guides"], "item": SITE + T["links"].get("guides", "/guides/")},
                    {"@type": "ListItem", "position": 3, "name": title, "item": url}]}]}
            page = (PAGE.replace("__HTITLE__", esc(htitle)).replace("__TITLE__", esc(title)).replace("__DESC__", esc(desc))
                    .replace("__LANG__", HREFLANG.get(code, code)).replace("__CODE__", code).replace("__DIR__", "rtl" if code == "he" else "ltr")
                    .replace("__URL__", url).replace("__ALTS__", alts).replace("__IMAGE__", "%s/%s" % (SITE, tour_image(tour)))
                    .replace("__STOPS_H__", esc(STOPS_H.get(code, STOPS_H["en"]))).replace("__STOPS__", stops_html(T["stops"]))
                    .replace("__LD__", json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"))
                    .replace("__DATA__", json.dumps(datas[slug], ensure_ascii=False).replace("</", "<\\/"))
                    .replace("__I18N__", json.dumps(i18n, ensure_ascii=False).replace("</", "<\\/")))
            page = static_ui(page, T["ui"])
            folder = os.path.join(rh_dir, "guides", slug) if code == "en" else os.path.join(rh_dir, code, "guides", slug)
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as fh:
                fh.write(page)
            urls.append(url[len(SITE) + 1:])
    urls.append(build_embed_hub(rh_dir, tours, names))
    return urls


EMBED_FAQ = [
    ("Is it really free?", "Yes. There is no sign-up and no fee. We only ask that you keep the short link under the tour."),
    ("Will it slow down my page?", "No. The tour loads only when a visitor scrolls down to it."),
    ("Does it work on phones?", "Yes. The player fits the width of the page; on phones a height of about 520 pixels works well."),
    ("Can I change the size?", "Yes. Change the width and height in the code. 100% width and 560 pixels of height suit most pages."),
    ("Which website builders does it work with?", "Any that accepts an HTML or embed block: WordPress, Wix, Squarespace, Webflow, Shopify and plain HTML pages."),
    ("Who makes the tours?", "Rhodes Travellers, a community site for people travelling to Rhodes. The panoramas come from Google Maps and stay credited to their authors."),
]
EMBED_PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Rhodes 360° Virtual Tours to Embed on Your Website | Rhodes Travellers</title>
<meta name="description" content="Add a free 360° virtual tour of Rhodes, Lindos and more to your hotel, blog or travel site, with a narrated audio guide and captions in 15 languages. Copy one line of code.">
<link rel="canonical" href="https://rhodestravelers.com/embed/">
<meta property="og:type" content="website"><meta property="og:site_name" content="Rhodes Travellers">
<meta property="og:title" content="Free Rhodes 360° virtual tours for your website"><meta property="og:url" content="https://rhodestravelers.com/embed/">
<meta property="og:image" content="https://rhodestravelers.com/img/lindos.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon-64.png">
<script type="application/ld+json">__LD__</script>
<style>
:root{--ink:#102f46;--sea:#12677a;--paper:#f4f7f5;--line:#d6e2e1;--sun:#f3c784;--night:#0b2638;font:16px/1.55 Inter,system-ui,sans-serif}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink)}a{color:var(--sea)}
.top{display:flex;align-items:center;gap:1rem;background:var(--night);padding:.6rem clamp(.8rem,3vw,2.2rem)}.top a{display:flex;align-items:center;gap:.5rem;color:#fff;font-weight:700;text-decoration:none}
main{max-width:1100px;margin:auto;padding:clamp(1rem,3vw,2.2rem)}
h1{font:600 clamp(2rem,4.6vw,3.1rem)/1.1 Georgia,serif;margin:.4rem 0 .6rem}.lede{font-size:1.12rem;max-width:70ch;color:#314d5a;margin:0}
.steps{list-style:none;padding:0;margin:1.4rem 0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.8rem;counter-reset:s}
.steps li{background:#fff;border-radius:1rem;padding:1rem 1rem 1rem 3.4rem;position:relative;box-shadow:0 8px 26px #193c4d0d;counter-increment:s}
.steps li::before{content:counter(s);position:absolute;left:1rem;top:1rem;width:1.8rem;height:1.8rem;border-radius:50%;background:var(--night);color:#fff;display:grid;place-items:center;font-weight:700;font-size:.9rem}
.pick{display:flex;align-items:center;gap:.5rem;margin-inline-start:auto;color:#fff}.pick label{font-weight:600;font-size:.9rem}.grid{margin-top:1.6rem!important}
.pick select{min-height:44px;padding:.3rem .7rem;border-radius:.7rem;border:1px solid var(--line);font:inherit;background:#fff;color:var(--ink)}
.grid{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:1rem}
.card{background:#fff;border-radius:1.1rem;overflow:hidden;box-shadow:0 10px 30px #193c4d12;display:flex;flex-direction:column}
.head{position:relative;min-height:118px;padding:1rem;color:#fff;background:linear-gradient(135deg,var(--c1),var(--c2));display:grid;align-content:end;overflow:hidden}
.head::before{content:"360°";position:absolute;right:-6px;top:-14px;font:700 66px/1 Georgia,serif;color:#ffffff22}
.head b{font-size:1.15rem}.head small{opacity:.92}
.body{padding:1rem;display:flex;flex-direction:column;gap:.7rem;flex:1}
.body textarea{width:100%;font:12px/1.45 ui-monospace,Menlo,monospace;color:var(--ink);background:var(--paper);border:1px solid var(--line);border-radius:.6rem;padding:.6rem;resize:vertical;direction:ltr}
.row{display:flex;gap:.5rem;align-items:center;flex-wrap:wrap;margin-top:auto}
.btn{min-height:44px;padding:.45rem 1rem;border-radius:100px;border:1px solid var(--line);background:#fff;color:var(--ink);font:600 .95rem Inter,system-ui,sans-serif;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}
.btn.sun{background:var(--sun);border-color:var(--sun)}.btn:focus-visible{outline:3px solid var(--sea);outline-offset:2px}.ok{color:#1f7a4d;font-weight:700}
.faq{margin:2.4rem 0 0}.faq h2{font:600 1.7rem Georgia,serif}.faq details{background:#fff;border-radius:.9rem;padding:.8rem 1rem;margin:.5rem 0;box-shadow:0 6px 20px #193c4d0a}.faq summary{font-weight:700;cursor:pointer}.faq p{margin:.5rem 0 0;color:#314d5a}
footer{text-align:center;color:#617681;font-size:.85rem;margin:2rem 0 1rem}
@media(max-width:760px){.steps{grid-template-columns:1fr}}
</style>
</head>
<body>
<header class="top"><a href="/"><img src="/img/logo-160.webp" alt="" width="32" height="32">Rhodes Travellers</a><div class="pick"><label for="lang">Tour language</label><select id="lang"></select></div></header>
<main>
<h1>Free 360° tours of Rhodes for your website</h1>
<p class="lede">Give your guests a walk through Rhodes before they arrive. __N__ virtual tours with real 360° panoramas, a narrated audio guide and captions in 15 languages, free to embed on any hotel, blog or travel site.</p>
<ol class="steps"><li>Pick a tour, and the language of your visitors at the top of the page.</li><li>Copy the code.</li><li>Paste it into your page, in an HTML or embed block.</li></ol>
<ul class="grid" id="grid"></ul>
<section class="faq" aria-labelledby="faq-h"><h2 id="faq-h">Questions</h2>__FAQ__</section>
<footer>Panoramas © their authors on Google Maps · <a href="/">rhodestravelers.com</a></footer>
</main>
<script id="embed-data" type="application/json">__DATA__</script>
<script>
(function(){
const D=JSON.parse(document.getElementById('embed-data').textContent), sel=document.getElementById('lang'), grid=document.getElementById('grid');
const ex=v=>String(v).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
D.langs.forEach(([c,n])=>{ const o=document.createElement('option'); o.value=c; o.textContent=n; sel.appendChild(o); });
const pageUrl=(t,l)=>t.old?'https://rhodestravelers.com/guides/'+t.slug+'/'+(l==='en'?'':'?lang='+l):'https://rhodestravelers.com'+(l==='en'?'':'/'+l)+'/guides/'+t.slug+'/';
const src=(t,l)=>pageUrl(t,l)+(pageUrl(t,l).includes('?')?'&':'?')+'embed=1';
function code(t,l){ const title=t.title[l]||t.title.en; return '<iframe src="'+src(t,l)+'" width="100%" height="560" style="border:0;border-radius:12px;max-width:100%" title="'+ex(title)+'" loading="lazy" allow="fullscreen; autoplay" allowfullscreen></iframe>\n'
  +'<p style="margin:6px 0 0;font:14px/1.4 sans-serif"><a href="'+pageUrl(t,l)+'">'+ex(title+': '+(D.tagline[l]||D.tagline.en))+'</a> · Rhodes Travellers</p>'; }
function render(){ const l=sel.value; grid.innerHTML='';
  D.tours.forEach(t=>{ const li=document.createElement('li'); li.className='card';
    li.innerHTML='<div class="head" style="--c1:'+t.c[0]+';--c2:'+t.c[1]+'"><b></b><small></small></div><div class="body"><textarea rows="5" readonly spellcheck="false"></textarea><div class="row"><button class="btn sun" type="button">Copy code</button><a class="btn" target="_blank" rel="noopener">Preview ↗</a><span class="ok" role="status"></span></div></div>';
    li.querySelector('b').textContent=t.title[l]||t.title.en; li.querySelector('small').textContent=t.n+' stops · audio guide';
    const ta=li.querySelector('textarea'); ta.value=code(t,l); ta.setAttribute('aria-label','Embed code: '+(t.title[l]||t.title.en));
    li.querySelector('a').href=src(t,l);
    li.querySelector('button').onclick=async()=>{ try{ await navigator.clipboard.writeText(ta.value); }catch(e){ ta.select(); document.execCommand('copy'); } const ok=li.querySelector('.ok'); ok.textContent='Copied ✓'; setTimeout(()=>ok.textContent='',2500); };
    grid.appendChild(li); }); }
sel.onchange=render; render();
})();
</script>
</body>
</html>
"""


def build_embed_hub(rh_dir, tours, names):
    """/embed/: every tour with its embed code, for hotels, blogs and travel sites."""
    items = [{"slug": slug, "title": title, "n": OLDER_STOPS[slug], "c": HOME_THEME.get(slug), "old": True} for slug, title in OLDER_TOURS]
    items += [{"slug": t["slug"], "title": t["title"], "n": len(t["stops"]), "c": HOME_THEME.get(t["slug"], ("#0B2A4A", "#1B6C9E"))} for t in tours]
    data = {"tours": items, "tagline": TAGLINE, "langs": [[c, names.get(c, c)] for c in LANG_ORDER]}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": "Free Rhodes 360° virtual tours to embed on your website", "url": SITE + "/embed/",
         "publisher": {"@type": "Organization", "name": "Rhodes Travellers", "url": SITE + "/"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in EMBED_FAQ]}]}
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (esc(q), esc(a)) for q, a in EMBED_FAQ)
    page = (EMBED_PAGE.replace("__N__", {5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten"}.get(len(items), str(len(items)))).replace("__FAQ__", faq)
            .replace("__LD__", json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"))
            .replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")))
    folder = os.path.join(rh_dir, "embed")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(page)
    return "embed/"


# --- home page: one section that gathers every 360° tour -------------------------------------
HOME_TXT = {
    "en": ("Rhodes in 360°", "Step into real 360° panoramas with Kapetan Nikos as your guide. Free, on any phone, in 15 languages.", "{n} stops", "Audio guide", "New"),
    "he": ("רודוס ב־360°", "נכנסים לפנורמות 360° אמיתיות, וקפטן ניקוס מדריך. בחינם, מכל טלפון, ב־15 שפות.", "{n} תחנות", "הדרכה קולית", "חדש"),
    "el": ("Η Ρόδος σε 360°", "Μπείτε σε αληθινά πανοράματα 360° με ξεναγό τον καπετάν Νίκο. Δωρεάν, από κάθε κινητό, σε 15 γλώσσες.", "{n} στάσεις", "Ηχητική ξενάγηση", "Νέο"),
    "fr": ("Rhodes à 360°", "Entrez dans de vrais panoramas à 360° avec le capitaine Nikos pour guide. Gratuit, sur tout téléphone, en 15 langues.", "{n} étapes", "Audioguide", "Nouveau"),
    "de": ("Rhodos in 360°", "Tauchen Sie in echte 360°-Panoramen ein, mit Kapitän Nikos als Guide. Kostenlos, auf jedem Handy, in 15 Sprachen.", "{n} Stationen", "Audioguide", "Neu"),
    "it": ("Rodi a 360°", "Entra in veri panorami a 360° con il capitano Nikos come guida. Gratis, da qualsiasi telefono, in 15 lingue.", "{n} tappe", "Audioguida", "Nuovo"),
    "es": ("Rodas en 360°", "Entra en auténticos panoramas de 360° con el capitán Nikos como guía. Gratis, desde cualquier móvil, en 15 idiomas.", "{n} paradas", "Audioguía", "Nuevo"),
    "nl": ("Rhodos in 360°", "Stap in echte 360°-panorama's met kapitein Nikos als gids. Gratis, op elke telefoon, in 15 talen.", "{n} stops", "Audiogids", "Nieuw"),
    "pl": ("Rodos w 360°", "Wejdź w prawdziwe panoramy 360° z kapitanem Nikosem jako przewodnikiem. Za darmo, na każdym telefonie, w 15 językach.", "Przystanki: {n}", "Audioprzewodnik", "Nowość"),
    "cs": ("Rhodos v 360°", "Vstupte do skutečných 360° panoramat s kapitánem Nikosem jako průvodcem. Zdarma, na každém telefonu, v 15 jazycích.", "Zastávky: {n}", "Audioprůvodce", "Nové"),
    "hu": ("Rodosz 360°-ban", "Lépj be valódi 360°-os panorámákba, Nikosz kapitánnyal mint idegenvezetővel. Ingyen, bármilyen telefonon, 15 nyelven.", "{n} megálló", "Hangos idegenvezetés", "Új"),
    "sv": ("Rhodos i 360°", "Kliv in i riktiga 360°-panoramor med kapten Nikos som guide. Gratis, i alla mobiler, på 15 språk.", "{n} stopp", "Ljudguide", "Nytt"),
    "da": ("Rhodos i 360°", "Træd ind i ægte 360°-panoramaer med kaptajn Nikos som guide. Gratis, på enhver mobil, på 15 sprog.", "{n} stop", "Lydguide", "Nyt"),
    "no": ("Rhodos i 360°", "Gå inn i ekte 360°-panoramaer med kaptein Nikos som guide. Gratis, på alle mobiler, på 15 språk.", "{n} stopp", "Lydguide", "Nytt"),
    "fi": ("Rodos 360°-kuvina", "Astu aitoihin 360°-panoraamoihin kapteeni Nikoksen opastuksella. Ilmaiseksi, millä tahansa puhelimella, 15 kielellä.", "{n} pysähdystä", "Ääniopas", "Uusi"),
}
OLDER_STOPS = {"rhodes-immersive-360": 13, "lindos-immersive-360": 7}
HOME_THEME = {   # a colour per tour, so the tiles read apart without photos
    "rhodes-immersive-360": ("#7E5A26", "#C9974F"), "lindos-immersive-360": ("#0B4F80", "#3F9AD6"),
    "butterfly-valley-360": ("#2C5A35", "#6E9F4A"), "seven-springs-360": ("#0D5C58", "#2E9E93"),
    "filerimos-360": ("#4F4470", "#8C78B5"), "rhodes-villages-360": ("#8A3A26", "#D0774F"),
    "monolithos-360": ("#5B2A4E", "#E0864A"), "symi-360": ("#1E5470", "#E3A34F"),
    "anthony-quinn-bay-360": ("#0E5E6F", "#3FB6C4"), "kallithea-springs-360": ("#1F4E79", "#7FB3D5"),
    "tsambika-360": ("#8A5A1E", "#E8B86D"), "prasonisi-360": ("#155E63", "#F2C14E"),
}
COVER_LOCAL = {   # cover photo per tile: photos already on the site (img/<name>-800.webp)
    "rhodes-immersive-360": "knights", "lindos-immersive-360": "lindos", "butterfly-valley-360": "petaloudes",
    "symi-360": "symi", "anthony-quinn-bay-360": "aqbay", "kallithea-springs-360": "kallithea",
    "tsambika-360": "tsambika", "prasonisi-360": "prasonisi"}
COVER_COMMONS = {   # the rest come from Wikimedia Commons: (file, author, licence)
    "seven-springs-360": ("Epta Piges, Rhodes May 2016 - the dam 02.jpg", "Kritzolina", "CC BY-SA 4.0"),
    "filerimos-360": ("Filerimos Cross 18 m high on Filerimos Hill 267 m high Kremasti Rhodes 7 September 2017.jpg", "Pjotr Mahhonin", "CC BY-SA 4.0"),
    "rhodes-villages-360": ("Rhodos, Koskinou, Houses&Streets.jpg", "Georg Karl Ell", "CC BY-SA 4.0"),
    "monolithos-360": ("Monolithos - panoramio.jpg", "Pavel Vlček", "CC BY-SA 3.0")}
CREDIT_LBL = {"en": "Photo credits", "he": "קרדיטים לצילומים", "el": "Πηγές φωτογραφιών", "fr": "Crédits photo", "de": "Bildnachweise",
              "it": "Crediti fotografici", "es": "Créditos de las fotos", "nl": "Fotoverantwoording", "pl": "Autorzy zdjęć", "cs": "Autoři fotografií",
              "hu": "Fotók forrása", "sv": "Fotografer", "da": "Fotokreditering", "no": "Fotokreditering", "fi": "Kuvien lähteet"}
_COVERS = {}


def tour_image(tour):
    """The photo for a tour's link preview and structured data: its own Commons cover when there is one."""
    slug = tour["slug"]
    if slug in COVER_COMMONS and (cover_src(slug) or "").startswith("img/"):
        return "img/t360-%s.jpg" % slug
    return tour["image"]


def commons_page(name):
    return "https://commons.wikimedia.org/wiki/File:" + quote(name.replace(" ", "_"))


def cover_src(slug):
    """Path (under the site root) or URL of a tile's cover photo, or None. Commons photos are saved once per build as img/t360-<slug>-800.webp."""
    if slug in _COVERS:
        return _COVERS[slug]
    src = None
    if slug in COVER_LOCAL:
        src = "img/%s-800.webp" % COVER_LOCAL[slug]
    elif slug in COVER_COMMONS:
        name = COVER_COMMONS[slug][0]
        url = "https://commons.wikimedia.org/wiki/Special:FilePath/%s?width=800" % quote(name.replace(" ", "_"))
        rel = "img/t360-%s-800.webp" % slug
        out = os.path.join(ROOT_DIR, "site", rel)
        share = os.path.join(ROOT_DIR, "site", "img", "t360-%s.jpg" % slug)   # 1200px JPEG for link previews (og:image)
        try:
            if not (os.path.exists(out) and os.path.exists(share)):
                import io
                import urllib.request
                from PIL import Image
                req = urllib.request.Request(url.replace("width=800", "width=1200"), headers={"User-Agent": "RhodesTravelersBuild/1.0 (https://rhodestravelers.com)"})
                im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=30).read())).convert("RGB")
                im.thumbnail((1200, 1200))
                im.save(share, "JPEG", quality=82, optimize=True, progressive=True)
                im.thumbnail((800, 800))
                im.save(out, "WEBP", quality=78)
            src = rel
        except Exception as e:   # no network or no Pillow: show the photo straight from Commons
            print("cover %s: %s" % (slug, e))
            src = url
    _COVERS[slug] = src
    return src


HOME_CSS = """
.t360-head{display:flex;gap:14px;align-items:center}
.t360-head img{width:56px;height:56px;border-radius:50%;border:2px solid var(--stone-tint);flex:none}
.t360{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.t360 a:first-child{grid-column:span 2}
@media (max-width:1000px){.t360{grid-template-columns:repeat(2,minmax(0,1fr))}}
.t360 a{position:relative;display:grid;align-content:end;gap:6px;min-height:168px;padding:18px 18px 16px;border-radius:18px;color:#fff;text-decoration:none;overflow:hidden;background:linear-gradient(135deg,var(--c1),var(--c2));box-shadow:0 1px 2px rgba(0,0,0,.08)}
.t360 a::before{content:"360°";position:absolute;inset-inline-end:-6px;top:-18px;font:700 84px/1 Georgia,serif;letter-spacing:-.04em;color:rgba(255,255,255,.13);pointer-events:none}
.t360 a svg{position:absolute;top:16px;inset-inline-start:18px;width:34px;height:34px;opacity:.95}
.t360 a b{font-size:21px;line-height:1.2}
.t360 a small{font-size:14px;opacity:.92}
.t360 a .t360-new{position:absolute;top:18px;inset-inline-end:16px;background:#fff;color:var(--ink);font-size:11px;font-weight:700;border-radius:999px;padding:2px 9px}
.t360 a:hover,.t360 a:focus-visible{transform:translateY(-2px);box-shadow:0 8px 22px rgba(0,0,0,.18)}
.t360 a{transition:transform .15s,box-shadow .15s}
@media (max-width:760px){.t360 a:first-child{grid-column:auto}.t360{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:72%;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:8px}.t360 a{scroll-snap-align:start;min-height:150px}}
@media (prefers-reduced-motion:reduce){.t360 a{transition:none}.t360 a:hover{transform:none}}
.t360 a.ph>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}
.t360 a.ph::after{content:"";position:absolute;inset:0;z-index:0;background:linear-gradient(to top,rgba(0,0,0,.78) 0%,rgba(0,0,0,.35) 48%,rgba(0,0,0,.08) 75%,rgba(0,0,0,.25) 100%)}
.t360 a.ph::before{z-index:1;color:rgba(255,255,255,.22)}
.t360 a.ph>svg,.t360 a.ph>b,.t360 a.ph>small,.t360 a.ph>.t360-new{position:relative;z-index:2}
.t360 a.ph>svg{position:absolute;filter:drop-shadow(0 1px 3px rgba(0,0,0,.5))}
.t360 a.ph>.t360-new{position:absolute}
.t360 a.ph>b{text-shadow:0 1px 6px rgba(0,0,0,.45)}
.t360-credits{margin-top:10px;color:var(--muted);font-size:12.5px}
.t360-credits a{color:inherit}
.t360-credits summary{cursor:pointer}
"""
RING = ('<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="#fff" stroke-width="2"><ellipse cx="17" cy="17" rx="15" ry="6.5"/>'
        '<path d="M17 4v8M14 9l3 3 3-3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="17" cy="17" r="2.2" fill="#fff" stroke="none"/></svg>')


MAP_SPOTS = {   # each tour on the illustrated cover (img/places/rhodes-360-cover.webp): spot at the foot of the place (x %, y %), name in an empty patch of sky, sea or trees (x %, y %)
    "lindos-immersive-360": (15, 20.5, 6, 10), "monolithos-360": (29, 23, 29.5, 3.5), "filerimos-360": (45.5, 23.5, 37.5, 5.5),
    "rhodes-immersive-360": (63, 29.5, 55, 9), "tsambika-360": (80, 22, 88, 14), "symi-360": (91, 47.5, 91, 57),
    "kallithea-springs-360": (46.5, 47.5, 46.5, 55.5), "butterfly-valley-360": (13, 64.5, 12, 54), "seven-springs-360": (28, 74, 33, 59),
    "rhodes-villages-360": (47, 84, 47, 95), "anthony-quinn-bay-360": (68, 77, 69, 93), "prasonisi-360": (85, 80, 93, 89)}
START_TXT = {"en": "Start the tour", "he": "להתחיל את הסיור", "el": "Ξεκινήστε την περιήγηση", "fr": "Commencer la visite", "de": "Tour starten",
             "it": "Inizia il tour", "es": "Empezar el recorrido", "nl": "Start de tour", "pl": "Rozpocznij wycieczkę", "cs": "Začít prohlídku",
             "hu": "Túra indítása", "sv": "Starta turen", "da": "Start turen", "no": "Start turen", "fi": "Aloita kierros"}
MAP_BF = ('<svg viewBox="0 0 40 30" aria-hidden="true"><g class="wl"><path d="M20 15C13 3 3 1 2 9c-1 6 9 8 18 6z" fill="#F28C1E" stroke="#2B1A0C" stroke-width="1.5"/>'
          '<path d="M20 16c-7 1-13 5-11 10 2 4 9-2 11-10z" fill="#E36E12" stroke="#2B1A0C" stroke-width="1.5"/></g>'
          '<g class="wr"><path d="M20 15c7-12 17-14 18-6 1 6-9 8-18 6z" fill="#F28C1E" stroke="#2B1A0C" stroke-width="1.5"/>'
          '<path d="M20 16c7 1 13 5 11 10-2 4-9-2-11-10z" fill="#E36E12" stroke="#2B1A0C" stroke-width="1.5"/></g>'
          '<ellipse cx="20" cy="16" rx="1.2" ry="6.5" fill="#2B1A0C"/></svg>')
MAP_CSS = """
.t360-map{position:relative;margin:0 0 18px;border-radius:22px;overflow:hidden;box-shadow:0 18px 40px -22px rgba(11,42,74,.55);background:#2a8fc4}
.t360-map .sc{overflow-x:auto;scrollbar-width:none}
.t360-map .sc::-webkit-scrollbar{display:none}
.t360-map .in{position:relative;min-width:860px;aspect-ratio:2/1;overflow:hidden}
.t360-map .kb{position:absolute;inset:0;animation:t360kb 38s ease-in-out infinite alternate;transform-origin:50% 45%}
@keyframes t360kb{from{transform:scale(1)}to{transform:scale(1.07) translate(-1.2%,.6%)}}
.t360-map .kb>img{position:absolute;inset:0;width:100%;height:100%;display:block}
/* living scene */
.t360-map .gull{position:absolute;width:5.5%;top:6%;left:-8%;opacity:.95;animation:t360g 24s linear infinite;pointer-events:none}
.t360-map .gull.b{width:4%;top:13%;animation-duration:31s;animation-delay:-14s}
.t360-map .gull img{width:100%;display:block;animation:t360flap .9s ease-in-out infinite alternate}
@keyframes t360g{from{transform:translate(0,0)}50%{transform:translate(900%,30%)}to{transform:translate(1900%,-10%)}}
@keyframes t360flap{from{transform:scaleY(1)}to{transform:scaleY(.55)}}
.t360-map .bf{position:absolute;width:2.2%;pointer-events:none;animation:t360bf 7s ease-in-out infinite}
.t360-map .bf svg{width:100%;display:block}
.t360-map .bf .wl{transform-origin:20px 15px;animation:t360w .28s ease-in-out infinite alternate}
.t360-map .bf .wr{transform-origin:20px 15px;animation:t360w .28s ease-in-out infinite alternate-reverse}
@keyframes t360w{from{transform:scaleX(1)}to{transform:scaleX(.25)}}
@keyframes t360bf{0%{transform:translate(0,0) rotate(-8deg)}25%{transform:translate(120%,-90%) rotate(10deg)}50%{transform:translate(240%,-20%) rotate(-6deg)}75%{transform:translate(110%,70%) rotate(8deg)}to{transform:translate(0,0) rotate(-8deg)}}
.t360-map .gl{position:absolute;width:.9%;aspect-ratio:1;border-radius:50%;background:radial-gradient(#fff,rgba(255,255,255,0) 70%);pointer-events:none;animation:t360gl 3.2s ease-in-out infinite;opacity:0}
@keyframes t360gl{0%,100%{opacity:0;transform:scale(.4)}50%{opacity:.95;transform:scale(1.3)}}
.t360-map .fall{position:absolute;pointer-events:none;background:repeating-linear-gradient(180deg,rgba(255,255,255,0) 0 6px,rgba(255,255,255,.55) 6px 9px);background-size:100% 30px;animation:t360f .7s linear infinite;mix-blend-mode:screen;opacity:.7;border-radius:2px}
@keyframes t360f{from{background-position:0 0}to{background-position:0 30px}}
.t360-map .kite{position:absolute;width:1.6%;pointer-events:none;animation:t360k 4s ease-in-out infinite alternate}
@keyframes t360k{from{transform:translate(0,0) rotate(-10deg)}to{transform:translate(60%,-60%) rotate(12deg)}}
/* spots */
.t360-map a.spot{position:absolute;width:30px;height:30px;margin:-15px 0 0 -15px;border-radius:50%;display:grid;place-items:center;color:#fff;text-decoration:none;z-index:3;
  background:rgba(11,42,74,.6);border:2px solid #fff;box-shadow:0 0 0 3px rgba(63,154,214,.45),0 4px 10px rgba(0,0,0,.4);transition:transform .2s,background .2s}
.t360-map a.spot svg{width:19px;height:19px}
.t360-map a.spot::after{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid rgba(255,255,255,.8);animation:t360p 2.4s ease-out infinite;animation-delay:calc(var(--n)*.2s)}
@keyframes t360p{from{transform:scale(.8);opacity:.9}to{transform:scale(1.7);opacity:0}}
.t360-map a.spot.on,.t360-map a.spot:hover,.t360-map a.spot:focus-visible{background:#0B4F80;transform:scale(1.15);z-index:5}
.t360-map a.lab{position:absolute;z-index:4;transform:translate(-50%,-50%);padding:4px 10px;border-radius:999px;background:rgba(14,26,43,.8);color:#fff;text-decoration:none;
  font:700 12.5px/1.25 var(--sans,system-ui);white-space:nowrap;box-shadow:0 3px 10px rgba(0,0,0,.3);transition:background .2s,transform .2s}
.t360-map a.lab.on,.t360-map a.lab:hover,.t360-map a.lab:focus-visible{background:#0B4F80;transform:translate(-50%,-50%) scale(1.08)}
.t360-map svg.lines{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:2;overflow:visible}
.t360-map svg.lines line{stroke:rgba(255,255,255,.9);stroke-width:1.6;stroke-dasharray:4 3;vector-effect:non-scaling-stroke;filter:drop-shadow(0 0 1px rgba(0,0,0,.6))}
.t360-map svg.lines line.on{stroke:#FFE9A8;stroke-width:2.6;stroke-dasharray:none}
.t360-map a.spot .glow{position:absolute;left:50%;top:50%;width:150px;height:150px;margin:-95px 0 0 -75px;border-radius:50%;pointer-events:none;
  background:radial-gradient(rgba(255,244,200,.55),rgba(255,244,200,0) 65%);opacity:0;transition:opacity .4s;z-index:-1}
.t360-map a.spot.on .glow,.t360-map a.spot:hover .glow{opacity:1}
/* preview card: the real place, panning like a 360° view */
.t360-card{position:absolute;z-index:6;width:220px;border-radius:16px;overflow:hidden;background:#0E1A2B;color:#fff;box-shadow:0 22px 48px -16px rgba(0,0,0,.7),0 0 0 3px #fff;
  opacity:0;visibility:hidden;transform:translateY(8px) scale(.97);transition:opacity .2s,transform .25s,visibility 0s .25s}
.t360-card.show{opacity:1;visibility:visible;transform:none;transition:opacity .2s,transform .25s}
.t360-card .ph{position:relative;height:124px;overflow:hidden}
.t360-card .ph img{position:absolute;top:0;left:0;height:100%;width:170%;max-width:none;object-fit:cover;animation:t360pan 9s ease-in-out infinite alternate}
@keyframes t360pan{from{transform:translateX(0)}to{transform:translateX(-41%)}}
.t360-card .ph i{position:absolute;top:8px;inset-inline-start:8px;padding:2px 8px;border-radius:999px;background:rgba(0,0,0,.55);font:700 11px/1.4 var(--sans,system-ui);font-style:normal}
.t360-card .tx{padding:10px 12px 12px;display:grid;gap:3px}
.t360-card b{font-size:15px;line-height:1.25}
.t360-card small{font-size:12.5px;opacity:.8}
.t360-card .wa{display:block;text-align:center;padding:7px 10px;border-radius:10px;background:#1C9E4F;color:#fff;font-weight:700;font-size:13px;text-decoration:none}
.t360-card .wa[hidden]{display:none}
.t360-card .go{margin-top:6px;display:block;text-align:center;padding:8px 10px;border-radius:10px;background:linear-gradient(135deg,#0B4F80,#3F9AD6);color:#fff;font-weight:700;font-size:13.5px;text-decoration:none}
@media (max-width:700px){
.t360-map{border-radius:18px;background:#0E1A2B}
.t360-map .in{min-width:640px}
.t360-map a.spot{width:26px;height:26px;margin:-13px 0 0 -13px}
.t360-map a.spot svg{width:16px;height:16px}
.t360-map a.lab{font-size:11.5px;padding:3px 8px}
.t360-map a.spot .glow{width:120px;height:120px;margin:-75px 0 0 -60px}
.t360-card{position:relative;width:auto;left:auto!important;top:auto!important;bottom:auto!important;translate:none!important;border-radius:0;box-shadow:none;
  display:grid;grid-template-columns:42% 1fr;opacity:1;visibility:visible;transform:none;transition:none}
.t360-card .ph{height:auto;min-height:150px}
.t360-card .tx{padding:10px 12px 12px;align-content:center}
.t360-card b{font-size:15.5px}
.t360-card .go,.t360-card .wa{padding:9px 8px;font-size:13px}
.t360-card .go{margin-top:4px}
}
@media (prefers-reduced-motion:reduce){.t360-map *,.t360-map *::after{animation:none!important}.t360-map .gull,.t360-map .bf,.t360-map .kite{display:none}}
"""
MAP_JS = r"""<script>addEventListener("DOMContentLoaded",function(){
var m=document.querySelector(".t360-map");if(!m)return;
var s=m.querySelector(".sc"),dots=[].slice.call(m.querySelectorAll("a.spot[data-img]")),cw=null,card=m.querySelector(".t360-card"),ci=card.querySelector("img"),cb=card.querySelector("b"),cs=card.querySelector("small"),cg=card.querySelector(".go");
var touch=matchMedia("(hover: none)").matches,phone=matchMedia("(max-width: 700px)"),k=-1,busy=false,seen=false,cur=null;
var calm=matchMedia("(prefers-reduced-motion: reduce)").matches;
if(s.scrollWidth>s.clientWidth){s.scrollLeft=(s.scrollWidth-s.clientWidth)/2*(getComputedStyle(s).direction==="rtl"?-1:1)}
function on(d){var k2=d&&d.dataset.k;[].forEach.call(m.querySelectorAll("[data-k]"),function(x){x.classList.toggle("on",x.dataset.k===k2)})}
function pan(d){   /* phones: bring the place to the middle of the picture, sideways only */
  var sr=s.getBoundingClientRect(),dr=d.getBoundingClientRect(),dx=dr.left+dr.width/2-(sr.left+sr.width/2);
  if(Math.abs(dx)>8)s.scrollBy({left:dx,behavior:calm?"auto":"smooth"});
}
function fill(d){
  on(d);cur=d;ci.src=d.dataset.img;cb.textContent=d.getAttribute("aria-label");cs.textContent=d.dataset.n;cg.href=d.href;cw=cw||card.querySelector(".wa");if(d.dataset.car){cw.href=d.dataset.car;cw.hidden=false}else cw.hidden=true;
}
function show(d){
  fill(d);var cs2=card.style;
  if(phone.matches){cs2.left=cs2.top=cs2.bottom=cs2.translate="";pan(d)}
  else{var mr=m.getBoundingClientRect(),dr=d.getBoundingClientRect(),cx=dr.left+dr.width/2-mr.left,cy=dr.top+dr.height/2-mr.top,r=cx<mr.width/2;
    cs2.bottom="";cs2.left=(r?cx+32:cx-32)+"px";var hh=card.offsetHeight/2+10;cs2.top=Math.min(Math.max(cy,hh),mr.height-hh)+"px";cs2.translate=(r?"0":"-100%")+" -50%"}
  card.classList.add("show");
}
function hide(){if(!phone.matches){card.classList.remove("show");cur=null}}
dots.forEach(function(d){
  var els=[d].concat([].slice.call(m.querySelectorAll('a.lab[data-k="'+d.dataset.k+'"]')));
  els.forEach(function(e2){
    e2.addEventListener("mouseenter",function(){if(!touch){busy=true;show(d)}});
    e2.addEventListener("focus",function(){if(!touch){busy=true;show(d)}});
    e2.addEventListener("click",function(e){if((touch||phone.matches)&&cur!==d){e.preventDefault();busy=true;show(d)}});
  });
});
m.addEventListener("mouseleave",function(){if(!touch){busy=false;hide()}});
card.addEventListener("mouseenter",function(){busy=true});
s.addEventListener("touchstart",function(){busy=true},{passive:true});
m.addEventListener("click",function(e){if(touch&&!phone.matches&&!e.target.closest("a.spot,a.lab")&&!e.target.closest(".t360-card")){busy=false;hide()}});
if(phone.matches){var first=dots.filter(function(d){return d.dataset.k==="rhodes-immersive-360"})[0]||dots[0];k=dots.indexOf(first);fill(first);card.classList.add("show")}
function tick(){if(busy||!seen||document.hidden)return;k=(k+1)%dots.length;if(phone.matches)show(dots[k]);else on(dots[k])}
if("IntersectionObserver" in window)new IntersectionObserver(function(es){seen=es[0].isIntersecting},{threshold:.5}).observe(m);else seen=true;
if(!calm)setInterval(tick,phone.matches?3600:2600);
});</script>"""


def map_html(lang, root, tiles):
    car_lbl = OFFER_TXT.get(lang, OFFER_TXT["en"])[2]
    dots, labs, lines = [], [], []
    for n, (slug, title, href, src, stops) in enumerate(tiles):
        if slug not in MAP_SPOTS:
            continue
        x, y, lx, ly = MAP_SPOTS[slug]
        name = title.get(lang, title["en"]).replace("360°", "").strip(" ·-")
        en = title["en"].replace(" 360°", "")
        car = "" if slug == "symi-360" else CAR_WHATSAPP + quote("Hi MY WAY! (via Rhodes Travellers) I'd like a quote for a rental car to visit %s. My dates are: " % en)
        dots.append('<a class="spot" href="%s" data-k="%s" data-img="%s" data-n="%s" data-car="%s" style="left:%s%%;top:%s%%;--n:%d" aria-label="%s"><span class="glow"></span>%s</a>'
                    % (href, slug, esc(src or ""), esc(stops), esc(car), x, y, n, esc(name), RING))
        labs.append('<a class="lab" href="%s" data-k="%s" style="left:%s%%;top:%s%%" dir="auto" tabindex="-1">%s</a>' % (href, slug, lx, ly, esc(name)))
        lines.append('<line data-k="%s" x1="%s" y1="%s" x2="%s" y2="%s"/>' % (slug, x * 2, y, lx * 2, ly))
    dots = labs + dots
    dots.insert(0, '<svg class="lines" viewBox="0 0 200 100" preserveAspectRatio="none" aria-hidden="true">%s</svg>' % "".join(lines))
    p = root + "img/places/"
    life = ('<span class="gull"><img src="%scover-gull-a.webp" alt="" width="123" height="49" loading="lazy"></span>'
            '<span class="gull b"><img src="%scover-gull-a.webp" alt="" width="123" height="49" loading="lazy"></span>' % (p, p)
            + "".join('<span class="bf" style="left:%s%%;top:%s%%;animation-delay:%ss;animation-duration:%ss">%s</span>' % (x, y, d, t, MAP_BF)
                      for x, y, d, t in ((9, 56, 0, 7), (17, 62, -2.5, 8.5), (6, 70, -5, 6.5)))
            + "".join('<span class="gl" style="left:%s%%;top:%s%%;animation-delay:%ss"></span>' % (x, y, d)
                      for x, y, d in ((5, 40, 0), (60, 58, -.8), (75, 88, -1.6), (92, 60, -2.2), (38, 93, -.4), (96, 30, -1.2), (55, 95, -2.8), (70, 50, -2)))
            + '<span class="fall" style="left:24.6%;top:64.5%;width:8.4%;height:6%"></span><span class="fall" style="left:10.6%;top:67%;width:3.4%;height:7%"></span>'
            + "".join('<svg class="kite" style="left:%s%%;top:%s%%;animation-delay:%ss" viewBox="0 0 20 20" aria-hidden="true"><path d="M2 12C4 4 16 4 18 12" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/></svg>' % (x, y, d, c)
                      for x, y, d, c in ((80.5, 63, 0, "#FF5A36"), (93, 66, -1.5, "#FFB020"), (88, 61, -2.6, "#1E9BD7"))))
    card = ('<div class="t360-card" aria-hidden="true"><div class="ph"><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACw=" decoding="async"><i>360°</i></div>'
            '<div class="tx"><b></b><small></small><a class="go" href="#">%s ▶</a><a class="wa" href="#" target="_blank" rel="noopener" hidden>%s · WhatsApp</a></div></div>'
            % (esc(START_TXT.get(lang, START_TXT["en"])), esc(car_lbl)))
    return ('<div class="t360-map"><div class="sc"><div class="in"><div class="kb"><img src="%srhodes-360-cover.webp" srcset="%srhodes-360-cover-s.webp 1200w, %srhodes-360-cover.webp 2048w" '
            'sizes="(max-width: 900px) 860px, 1200px" alt="" width="2048" height="1024" loading="lazy" decoding="async">%s%s</div></div></div>%s</div>%s'
            % (p, p, p, life, "".join(dots), card, MAP_JS))


def home_section(lang, root):
    """The 'Rhodes in 360°' section for the home page in one language (root is '' or '../')."""
    h2, sub, stops_t, audio, new = HOME_TXT.get(lang, HOME_TXT["en"])
    tiles = [(s, t, OLDER_STOPS[s], False) for s, t in OLDER_TOURS] + [(t["slug"], t["title"], len(t["stops"]), t.get("new", True)) for t in load_tours()]
    cards, spots = [], []
    for slug, title, n, is_new in tiles:
        c1, c2 = HOME_THEME.get(slug, ("#0B2A4A", "#1B6C9E"))
        href = "%sguides/%s/?lang=%s" % (root, slug, lang) if slug == "rhodes-immersive-360" else tour_url(slug, lang)[len(SITE):]
        src = cover_src(slug)
        img = ""
        if src:
            src = src if src.startswith("http") else root + src
            img = '<img src="%s" alt="" width="800" height="600" loading="lazy" decoding="async">' % esc(src)
        spots.append((slug, title, href, src, "%s · %s" % (stops_t.replace("{n}", str(n)), audio)))
        cards.append('<a href="%s"%s style="--c1:%s;--c2:%s">%s%s%s<b>%s</b><small>%s · %s</small></a>'
                     % (href, ' class="ph"' if img else "", c1, c2, img, RING, '<span class="t360-new">%s</span>' % esc(new) if is_new else "",
                        esc(title.get(lang, title["en"])), esc(stops_t.replace("{n}", str(n))), esc(audio)))
    credits = "; ".join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (commons_page(f), esc("%s, %s" % (who, lic)))
                        for slug, (f, who, lic) in COVER_COMMONS.items() if cover_src(slug))
    return ('  <section class="section wrap" id="tours-360">\n    <div class="section-head"><div class="t360-head"><img src="%simg/nikos-face.webp" alt="" width="56" height="56" loading="lazy">'
            '<div><h2>%s</h2><p>%s</p></div></div></div>\n    %s\n    <div class="t360">%s</div>\n    %s\n  </section>\n<style>%s</style>\n'
            % (root, esc(h2), esc(sub), map_html(lang, root, spots), "".join(cards),
               '<details class="t360-credits"><summary>%s</summary>%s</details>' % (esc(CREDIT_LBL.get(lang, CREDIT_LBL["en"])), credits) if credits else "",
               HOME_CSS + MAP_CSS))
