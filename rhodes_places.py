"""Partner businesses on Rhodes: /places/<slug>/ (English), /he/places/<slug>/ and /de/places/<slug>/.

Every partner is labelled "Partner" (they are commercial partners of Rhodes Travellers), and every link to them is
rel="sponsored". Links to their own websites carry UTM tags so the business can see visits from this site.
Facts (address, phone, hours) come from each business's own website; descriptions are ours.
"""
import html
import json
import os
from urllib.parse import quote

import rhodes_articles as RA

esc = lambda s: html.escape(str(s), quote=True)
UTM = "utm_source=rhodestravelers&utm_medium=referral&utm_campaign=partner"

AREA = {"ialyssos": {"en": "Ialyssos", "he": "איאליסוס", "de": "Ialyssos", "el": "Ιαλυσός", "hu": "Ialüszosz"},
        "ixia": {"en": "Ixia", "he": "איקסיה", "de": "Ixia", "el": "Ιξιά", "hu": "Ixia"}}

PLACES = [
    {
        "slug": "el-greco", "name": "El Greco", "area": "ialyssos", "type": "Restaurant", "cuisine": "Greek", "kind": "restaurant",
        "address": "Ialisou 477, Ialysos 851 01, Rhodes, Greece", "phone": "+30 2241 092867",
        "hours": "10:00-23:30", "schema_hours": "Mo-Su 10:00-23:30",
        "site": "https://el-greco-f2b33256.base44.app/", "photos": 5,
        "tiktok": "https://www.tiktok.com/@el.greco.ixia.rho", "videos": ["7643549177967824150", "7639992228634479894", "7527777637960387862"],
        "alts": ["A table full of Greek dishes at El Greco", "Grilled meat platter with pitta and salad", "A Greek mezze plate", "The terrace of El Greco", "Pitta, dips and Greek starters"],
        "text": {
            "en": ("A Greek restaurant in Ialyssos", "El Greco is a Greek restaurant on Ialisou Street in Ialyssos, on the north-west coast a short drive from Rhodes Town and the airport. The kitchen cooks traditional Greek dishes from family recipes, with fresh local ingredients.", "Open every day from 10:00 to 23:30, so it works for a late breakfast, a long lunch or dinner."),
            "he": ("מסעדה יוונית באיאליסוס", "El Greco היא מסעדה יוונית ברחוב איאליסו באיאליסוס, בחוף הצפון-מערבי, נסיעה קצרה מהעיר רודוס ומשדה התעופה. המטבח מבשל מנות יווניות מסורתיות לפי מתכונים משפחתיים, עם חומרי גלם מקומיים טריים.", "פתוחה כל יום מ-10:00 עד 23:30, כך שהיא מתאימה לארוחת בוקר מאוחרת, לצהריים ארוכים או לארוחת ערב."),
            "de": ("Griechisches Restaurant in Ialyssos", "El Greco ist ein griechisches Restaurant in der Ialisou-Straße in Ialyssos, an der Nordwestküste, nur eine kurze Fahrt von Rhodos-Stadt und dem Flughafen entfernt. Die Küche kocht traditionelle griechische Gerichte nach Familienrezepten, mit frischen Zutaten aus der Region.", "Täglich von 10:00 bis 23:30 Uhr geöffnet – für ein spätes Frühstück, ein langes Mittagessen oder das Abendessen."),
        },
    },
    {
        "slug": "rock-island", "name": "Rock Island", "area": "ialyssos", "type": "BarOrPub", "kind": "bar",
        "address": "Leof. Iraklidon 80, Ialysos 851 01, Rhodes, Greece", "phone": "+30 693 9134061",
        "email": "rockislandrhodes@gmail.com", "hours": "18:00-01:30", "schema_hours": "Mo-Su 18:00-01:30",
        "site": "https://rock-island-e5afb895.base44.app/", "photos": 4,
        "alts": ["Live music on stage at Rock Island", "The Rock Island band", "Rock Island from the street at night", "A cocktail at the Rock Island bar"],
        "text": {
            "en": ("Live rock bar in Ialyssos", "Rock Island is a rock bar on Iraklidon Avenue, the main road through Ialyssos and Ixia. A live band plays every night, from 60s and 70s classics to modern rock, and you can ask for your favourite songs. Entry is free and the drinks are cold.", "Open every evening from 18:00 to 01:30. To get a table, call ahead."),
            "he": ("בר רוק עם הופעות חיות באיאליסוס", "Rock Island הוא בר רוק בשדרות איראקלידון, הכביש הראשי של איאליסוס ואיקסיה. להקה חיה מנגנת כל ערב, מקלאסיקות של שנות ה-60 וה-70 ועד רוק עכשווי, ואפשר לבקש את השירים האהובים עליכם. הכניסה חופשית והמשקאות קרים.", "פתוח כל ערב מ-18:00 עד 01:30. כדי לקבל שולחן, התקשרו מראש."),
            "de": ("Rockbar mit Livemusik in Ialyssos", "Rock Island ist eine Rockbar an der Iraklidon-Allee, der Hauptstraße durch Ialyssos und Ixia. Jeden Abend spielt eine Liveband – von Klassikern der 60er und 70er bis zu modernem Rock – und du kannst dir deine Lieblingssongs wünschen. Der Eintritt ist frei, die Getränke sind kalt.", "Jeden Abend von 18:00 bis 01:30 Uhr geöffnet. Für einen Tisch ruf vorher an."),
        },
    },
    {
        "slug": "ixia-beach", "name": "IXIA Beach", "area": "ixia", "type": "Restaurant", "cuisine": "Greek", "kind": "beach", "every_day": False,
        "address": "Ixia Beach, Ixia, Rhodes, Greece", "locality": "Ixia", "phone": "+30 693 913 4061", "email": "beachixia@gmail.com",
        "hours": "09:00-18:30", "schema_hours": "",
        "site": "https://ixia-media-e515a93d.base44.app/", "instagram": "https://www.instagram.com/rhodes_ixia_beach/", "photos": 5,
        "alts": ["Sunbeds and straw umbrellas on Ixia beach", "Burgers, fries and drinks on the beach", "A burger with a sea view", "Coffee by the sea", "An Aperol spritz on the beach"],
        "text": {
            "en": ("Beach bar and restaurant on Ixia beach", "IXIA Beach is a beach bar and restaurant right on the sand at Ixia, on the north-west coast close to Rhodes Town. Rent a sunbed and umbrella, and order a Greek salad, a burger, coffee or a cocktail with a view of the sea.", "Open from 09:00 to 18:30. Opening days depend on the season, so call ahead outside the summer."),
            "he": ("בר-מסעדה על חוף איקסיה", "IXIA Beach הוא בר-מסעדה על החול בחוף איקסיה, בחוף הצפון-מערבי, קרוב לעיר רודוס. אפשר לשכור מיטת שיזוף ושמשייה, ולהזמין סלט יווני, המבורגר, קפה או קוקטייל מול הים.", "פתוח מ-09:00 עד 18:30. ימי הפתיחה תלויים בעונה, אז מחוץ לקיץ כדאי להתקשר מראש."),
            "de": ("Strandbar und Restaurant am Strand von Ixia", "IXIA Beach ist eine Strandbar mit Restaurant direkt am Strand von Ixia, an der Nordwestküste nahe Rhodos-Stadt. Miete eine Liege mit Sonnenschirm und bestell einen griechischen Salat, einen Burger, Kaffee oder einen Cocktail mit Blick aufs Meer.", "Geöffnet von 09:00 bis 18:30 Uhr. Die Öffnungstage hängen von der Saison ab – außerhalb des Sommers ruf am besten vorher an."),
        },
    },
    {
        "slug": "da-romeo", "name": "Da Romeo", "area": "ialyssos", "type": "Restaurant", "cuisine": ["Greek", "Italian", "Mexican"], "kind": "multi",
        "address": "Leof. Iraklidon 185, Ialysos 851 01, Rhodes, Greece", "phone": "+30 2241 093344",
        "hours": "10:00-23:30", "schema_hours": "Mo-Su 10:00-23:30",
        "site": "https://da-romeo-673de1f8.base44.app/", "instagram": "https://www.instagram.com/da_romeo_ixia_rhodes/", "photos": 5,
        "videos": ["ig:DcyyzhSMWJe"],
        "alts": ["A table of Greek and Italian dishes at Da Romeo", "Spaghetti with tomato and basil", "Tagliatelle with mushrooms", "A dessert at Da Romeo", "Da Romeo from the street in the evening"],
        "text": {
            "en": ("Greek, Italian and Mexican restaurant in Ialyssos", "Da Romeo is a restaurant on Iraklidon Avenue in Ialyssos, on the west coast near Ixia, with Greek, Italian and Mexican dishes on one à la carte menu, plus grills and Mediterranean plates. There are vegan and gluten-free options, a full bar and live music.", "Open every day from 10:00 to 23:30, from breakfast and brunch to dinner and late-night food. The restaurant is wheelchair accessible and takes credit cards."),
            "he": ("מסעדה יוונית, איטלקית ומקסיקנית באיאליסוס", "Da Romeo היא מסעדה בשדרות איראקלידון באיאליסוס, בחוף המערבי ליד איקסיה, עם מנות יווניות, איטלקיות ומקסיקניות בתפריט אחד, וגם גריל ומנות ים-תיכוניות. יש אפשרויות טבעוניות וללא גלוטן, בר מלא ומוזיקה חיה.", "פתוחה כל יום מ-10:00 עד 23:30, מארוחת בוקר ובראנץ' ועד ארוחת ערב ואוכל לשעות הלילה. המסעדה נגישה לכיסאות גלגלים ומקבלת כרטיסי אשראי."),
            "de": ("Griechisch, italienisch und mexikanisch in Ialyssos", "Da Romeo ist ein Restaurant an der Iraklidon-Allee in Ialyssos, an der Westküste nahe Ixia, mit griechischen, italienischen und mexikanischen Gerichten auf einer Karte, dazu Grill- und Mittelmeerküche. Es gibt vegane und glutenfreie Optionen, eine volle Bar und Livemusik.", "Täglich von 10:00 bis 23:30 Uhr geöffnet – vom Frühstück und Brunch bis zum Abendessen und späten Snack. Das Restaurant ist rollstuhlgerecht und nimmt Kreditkarten."),
        },
    },
    {
        "slug": "golden-fish", "name": "Golden Fish", "area": "ixia", "type": "Restaurant", "cuisine": ["Chinese", "Sushi"], "kind": "asian",
        "address": "Ixia, Rhodes, Greece", "locality": "Ixia", "phone": "+30 2241 092878",
        "hours": "17:00-01:00", "schema_hours": "Mo-Su 17:00-01:00",
        "maps_url": "https://www.google.com/maps/place/Golden+Fish/@36.4185257,28.1787269,17z/data=!3m1!4b1!4m5!3m4!1s0x149563b84ea1da93:0xa11332534c8fc316!8m2!3d36.4186346!4d28.1808964",
        "site": "https://golden-fish-9194ed50.base44.app/", "instagram": "https://www.instagram.com/golden_fish_rodos/", "photos": 5,
        "alts": ["Sushi and cocktails on the bar at Golden Fish", "A sushi roll with salmon", "A Chinese dish on a sizzling plate", "Cocktails at Golden Fish", "A sushi and sashimi platter"],
        "text": {
            "en": ("Chinese and sushi restaurant in Ixia", "Golden Fish is a Chinese restaurant in Ixia, on the north-west coast close to Rhodes Town, with a big choice of sushi alongside the Chinese kitchen. Sushi platters are made for sharing with family and friends, and the evening ends with the house cocktails.", "Open every day from 17:00 to 01:00. To book a table, call ahead."),
            "he": ("מסעדה סינית וסושי באיקסיה", "Golden Fish היא מסעדה סינית באיקסיה, בחוף הצפון-מערבי קרוב לעיר רודוס, עם מבחר גדול של סושי לצד המטבח הסיני. מגשי הסושי מתאימים לשיתוף עם המשפחה והחברים, ואת הערב סוגרים עם הקוקטיילים של הבית.", "פתוחה כל יום מ-17:00 עד 01:00. להזמנת שולחן, התקשרו מראש."),
            "de": ("Chinesisches Restaurant mit Sushi in Ixia", "Golden Fish ist ein chinesisches Restaurant in Ixia, an der Nordwestküste nahe Rhodos-Stadt, mit einer großen Sushi-Auswahl neben der chinesischen Küche. Die Sushi-Platten sind zum Teilen mit Familie und Freunden gemacht, und der Abend endet mit den Cocktails des Hauses.", "Täglich von 17:00 bis 01:00 Uhr geöffnet. Für einen Tisch ruf vorher an."),
        },
    },
]

UI = {
    "en": {"area": "Ialyssos", "partner": "Partner", "hours": "Opening hours", "daily": "Every day", "phone": "Phone", "address": "Address",
           "call": "Call", "dir": "Directions", "web": "Website", "home": "Rhodes trip planner", "places": "Recommended in Rhodes",
           "note": "Partner: a business that works with Rhodes Travellers. Opening hours can change, especially outside the summer season, so call ahead.",
           "videos": "Videos", "play": "Play video", "tt": "TikTok", "vnote": "Videos play from TikTok when you press play.", "kind": {"restaurant": "Greek restaurant", "bar": "Live rock bar", "beach": "Beach bar & restaurant", "multi": "Greek, Italian & Mexican", "asian": "Chinese & sushi"}, "insta": "Instagram"},
    "he": {"area": "איאליסוס", "partner": "שותף", "hours": "שעות פתיחה", "daily": "כל יום", "phone": "טלפון", "address": "כתובת",
           "call": "התקשרו", "dir": "ניווט", "web": "לאתר", "home": "מתכנן הטיול לרודוס", "places": "מומלצים ברודוס",
           "note": "שותף: עסק שעובד עם Rhodes Travellers. שעות הפתיחה יכולות להשתנות, במיוחד מחוץ לעונת הקיץ, אז כדאי להתקשר מראש.",
           "videos": "סרטונים", "play": "הפעלת הסרטון", "tt": "טיקטוק", "vnote": "הסרטונים נטענים מטיקטוק כשלוחצים על הפעלה.", "kind": {"restaurant": "מסעדה יוונית", "bar": "בר רוק עם הופעות חיות", "beach": "בר-מסעדה על החוף", "multi": "יווני, איטלקי ומקסיקני", "asian": "סיני וסושי"}, "insta": "אינסטגרם"},
    "de": {"area": "Ialyssos", "partner": "Partner", "hours": "Öffnungszeiten", "daily": "Täglich", "phone": "Telefon", "address": "Adresse",
           "call": "Anrufen", "dir": "Route", "web": "Website", "home": "Rhodos-Reiseplaner", "places": "Empfehlungen auf Rhodos",
           "note": "Partner: ein Unternehmen, das mit Rhodes Travellers zusammenarbeitet. Öffnungszeiten können sich ändern, besonders außerhalb der Sommersaison – ruf am besten vorher an.",
           "videos": "Videos", "play": "Video abspielen", "tt": "TikTok", "vnote": "Die Videos werden erst beim Abspielen von TikTok geladen.", "kind": {"restaurant": "Griechisches Restaurant", "bar": "Rockbar mit Livemusik", "beach": "Strandbar & Restaurant", "multi": "Griechisch, italienisch & mexikanisch", "asian": "Chinesisch & Sushi"}, "insta": "Instagram"},
}

# ---- other languages: templates/places_i18n/<lang>.json (page frame, labels and partner texts) ----
_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates", "places_i18n")
if os.path.isdir(_DIR):
    for _fn in sorted(os.listdir(_DIR)):
        _l = _fn[:-5]
        if not _fn.endswith(".json") or _l in UI or _l == "en":
            continue
        _d = json.load(open(os.path.join(_DIR, _fn), encoding="utf-8"))
        UI[_l] = _d["ui"]
        for _p in PLACES:
            _t = _d["places"].get(_p["slug"])
            if _t:
                _p["text"][_l] = (_t["title"], _t["text1"], _t["text2"])
                _p.setdefault("alts_l", {})[_l] = _t["alts"]
        _s = _d["shell"]
        _nav = list(_s["nav"])
        try:   # keep the menu names the rest of the site already uses
            import rhodes_fly as _RY
            _nav[3] = _RY.T[_l]["nav"]
        except Exception:
            pass
        _extra = {"el": ('<link rel="stylesheet" href="{r}fonts/fonts-el.css">',
                         ':root { --display: "Noto Serif Display", serif; --text: "Noto Sans", system-ui, sans-serif; }')}.get(_l, ("", ""))
        RA.LOC.setdefault(_l, dict(_s, nav=tuple(_nav), legal=tuple(_s["legal"]), dir="ltr", own_a11y=False, head_extra=_extra[0], style=_extra[1]))


CSS = """
  .pl-hero { position: relative; min-height: clamp(320px, 52vh, 520px); display: flex; align-items: flex-end; color: #fff; background: #0B2A4A center / cover no-repeat; }
  .pl-hero::before { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,28,50,.15) 30%, rgba(8,28,50,.88)); }
  .pl-hero .wrap { position: relative; padding-top: 30px; padding-bottom: 28px; width: 100%; }
  .pl-back { display: inline-flex; align-items: center; gap: 6px; margin-bottom: 14px; padding: 7px 14px; border-radius: 999px; background: rgba(255,255,255,.92); color: #0B2A4A; font-weight: 700; font-size: 14.5px; text-decoration: none; }
  .pl-back:hover { background: #fff; }
  .pl-back:focus-visible { outline: 3px solid var(--bloom); outline-offset: 2px; }
  .pl-hero .crumbs { font-size: 14px; color: rgba(255,255,255,.85); margin-bottom: 12px; }
  .pl-hero .crumbs a { color: #fff; }
  .pl-id { display: flex; align-items: center; gap: 16px; }
  .pl-logo { width: 84px; height: 84px; border-radius: 50%; object-fit: cover; border: 3px solid #fff; background: #fff; flex-shrink: 0; }
  .pl-hero h1 { font-family: var(--display); font-weight: 400; font-size: clamp(36px, 6vw, 64px); line-height: 1.02; margin: 6px 0 4px; }
  .pl-hero .pl-kind { color: rgba(255,255,255,.9); font-size: 18px; margin: 0; }
  .pl-main { max-width: 1100px; margin: 0 auto; padding: 30px 20px 10px; display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 28px; align-items: start; }
  .pl-text { font-size: 18px; line-height: 1.7; }
  .pl-text p { margin: 0 0 14px; }
  .pl-side { position: sticky; top: 76px; }
  .pl-facts { display: grid; gap: 12px; background: var(--surface); border: 1px solid var(--line); border-radius: 18px; padding: 20px; font-size: 16px; box-shadow: 0 10px 28px rgba(11,42,74,.08); }
  .pl-facts b { display: block; font-size: 13px; color: var(--muted); font-weight: 700; }
  .pl-btns { display: grid; gap: 8px; margin-top: 6px; }
  .pl-btns a { text-decoration: none; justify-content: center; }
  .pl-gal { max-width: 1100px; margin: 10px auto 0; padding: 0 20px; display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 10px; }
  .pl-gal img { width: 100%; height: auto; aspect-ratio: 4 / 3; object-fit: cover; border-radius: 14px; display: block; }
  .pl-videos { max-width: 1100px; margin: 26px auto 0; padding: 0 20px; }
  .pl-videos h2 { font-family: var(--display); font-weight: 400; font-size: 30px; margin: 0 0 12px; }
  .pl-vids { display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 12px; }
  .pl-vid, .pl-vframe { width: 100%; aspect-ratio: 9 / 16; border-radius: 16px; border: 0; }
  .pl-vid { position: relative; cursor: pointer; background: #0B2A4A center / cover no-repeat; }
  .pl-vid::before { content: ""; position: absolute; inset: 0; border-radius: 16px; background: rgba(8,28,50,.35); }
  .pl-vid span { position: relative; display: grid; place-items: center; width: 64px; height: 64px; margin: auto; border-radius: 50%; background: rgba(255,255,255,.92); color: #0B2A4A; font-size: 26px; }
  .pl-vid:hover span { background: #fff; }
  .pl-vid:focus-visible { outline: 3px solid var(--bloom); outline-offset: 3px; }
  .pl-vframe { background: #000; }
  .pl-vframe.ig { aspect-ratio: auto; height: 640px; background: #fff; border: 1px solid var(--line); }
  .pl-vnote { font-size: 13.5px; color: var(--muted); margin: 10px 0 0; }
  .pl-note { max-width: 1100px; margin: 16px auto 0; padding: 0 20px; font-size: 13.5px; color: var(--muted); }
  @media (max-width: 800px) { .pl-main { grid-template-columns: 1fr; } .pl-side { position: static; } .pl-logo { width: 64px; height: 64px; } }
  .pl-top { background: var(--aegean); color: #fff; padding: 40px 0 34px; }
  .pl-top .crumbs a { color: #fff; }
  .pl-top h1 { font-family: var(--display); font-weight: 400; font-size: clamp(36px, 6vw, 60px); line-height: 1.05; margin: 10px 0 8px; }
  .pl-tag { display: inline-block; background: #FFE08A; color: #4A3500; font-size: 12.5px; font-weight: 800; border-radius: 999px; padding: 3px 10px; }
  .pl-kind { color: rgba(255,255,255,.85); font-size: 18px; margin: 0; }
  .pl-body { max-width: 760px; margin: 0 auto; padding: 28px 20px 10px; font-size: 18px; line-height: 1.7; }
  .pl-facts { display: grid; gap: 10px; background: var(--surface); border: 1px solid var(--line); border-radius: 16px; padding: 18px 20px; margin: 20px 0; font-size: 16px; }
  .pl-facts b { display: inline-block; min-width: 120px; }
  .pl-btns { display: flex; flex-wrap: wrap; gap: 10px; margin: 18px 0; }
  .pl-btns a { text-decoration: none; }
  .pl-note { font-size: 13.5px; color: var(--muted); }
"""


def link(p, lang):
    return p["site"] + ("&" if "?" in p["site"] else "?") + UTM + "&utm_content=" + lang


def maps(p):
    if p.get("maps_url"):
        return p["maps_url"]
    return "https://www.google.com/maps/search/?api=1&query=" + quote(p["name"] + ", " + p["address"])


BACK = {"en": "Back", "he": "חזרה", "de": "Zurück", "fr": "Retour", "it": "Indietro", "es": "Volver", "nl": "Terug", "sv": "Tillbaka",
        "no": "Tilbake", "da": "Tilbage", "fi": "Takaisin", "pl": "Wróć", "cs": "Zpět", "hu": "Vissza", "el": "Πίσω"}


def body(p, lang, root, img):
    u, (kind_line, d1, d2) = UI[lang], p["text"][lang]
    gal = "".join('<img src="%splaces/%s-%d.webp" alt="%s" loading="lazy" width="800" height="600">' % (img, p["slug"], i, esc(p.get("alts_l", {}).get(lang, p["alts"])[i]))
                  for i in range(1, p["photos"]))
    tel = p["phone"].replace(" ", "")
    return """<main id="main">
<div class="pl-hero" style="background-image:url('%splaces/%s-0.webp')"><div class="wrap">
  <a class="pl-back" href="%s#partners" onclick="if (document.referrer.indexOf(location.origin) === 0 &amp;&amp; history.length > 1) { history.back(); return false; }"><span aria-hidden="true">%s</span> %s</a>
  <div class="crumbs"><a href="%s">%s</a> › %s</div>
  <div class="pl-id"><img class="pl-logo" src="%splaces/%s-logo.webp" alt="" width="84" height="84">
    <div><span class="pl-tag">%s</span><h1>%s</h1><p class="pl-kind">%s · %s</p></div></div>
</div></div>
<div class="pl-main">
  <div class="pl-text"><p>%s</p><p>%s</p></div>
  <aside class="pl-side"><div class="pl-facts">
    <div><b>%s</b>%s<bdi dir="ltr">%s</bdi></div>
    <div><b>%s</b><a href="tel:%s"><bdi dir="ltr">%s</bdi></a></div>
    <div><b>%s</b><bdi dir="ltr">%s</bdi></div>
    <div class="pl-btns">
      <a class="btn btn-bloom" href="tel:%s">%s</a>
      <a class="btn btn-line" href="%s" target="_blank" rel="sponsored noopener">%s</a>
      <a class="btn btn-line" href="%s" target="_blank" rel="sponsored noopener">%s</a>%s
    </div>
  </div></aside>
</div>
<div class="pl-gal">%s</div>
%s
<p class="pl-note">%s</p>
</main>""" % (img, p["slug"], root, "→" if lang == "he" else "←", esc(BACK.get(lang, "Back")), root, esc(u["home"]), esc(u["places"]), img, p["slug"], esc(u["partner"]), esc(p["name"]), esc(u["kind"][p["kind"]]), esc(AREA[p["area"]].get(lang, AREA[p["area"]]["en"])),
              esc(d1), esc(d2), esc(u["hours"]), (esc(u["daily"]) + " · ") if p.get("every_day", True) else "", esc(p["hours"].replace("-", "–")),
              esc(u["phone"]), esc(tel), esc(p["phone"]), esc(u["address"]), esc(p["address"]),
              esc(tel), esc(u["call"]), esc(maps(p)), esc(u["dir"]), esc(link(p, lang)), esc(u["web"]),
              (('\n      <a class="btn btn-line" href="%s" target="_blank" rel="sponsored noopener">%s</a>' % (esc(p["instagram"]), esc(u["insta"]))) if p.get("instagram") else "") +
              (('\n      <a class="btn btn-line" href="%s" target="_blank" rel="sponsored noopener">%s</a>' % (esc(p["tiktok"]), esc(u["tt"]))) if p.get("tiktok") else ""),
              gal, videos(p, lang, img), esc(u["note"]))


def videos(p, lang, img):
    """TikTok videos behind a click: nothing loads from TikTok until the visitor presses play."""
    if not p.get("videos"):
        return ""
    u = UI[lang]
    ig = all(v.startswith("ig:") for v in p["videos"])
    items = "".join(
        '<button type="button" class="pl-vid" data-id="%s" style="background-image:url(\'%splaces/%s-%d.webp\')" aria-label="%s %d"><span aria-hidden="true">▶</span></button>'
        % (v, img, p["slug"], (i % (p["photos"] - 1)) + 1, esc(u["play"]), i + 1) for i, v in enumerate(p["videos"]))
    return """<section class="pl-videos"><h2>%s</h2><div class="pl-vids">%s</div><p class="pl-vnote">%s <a href="%s" target="_blank" rel="sponsored noopener">%s ↗</a></p></section>
<script>
document.querySelectorAll(".pl-vid").forEach(function (b) {
  b.addEventListener("click", function () {
    var f = document.createElement("iframe");
    var id = b.dataset.id;
    f.src = id.indexOf("ig:") === 0 ? "https://www.instagram.com/reel/" + id.slice(3) + "/embed/" : "https://www.tiktok.com/player/v1/" + id + "?music_info=1&description=1";
    if (id.indexOf("ig:") === 0) f.className = "pl-vframe ig";
    f.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture"; f.allowFullscreen = true; f.title = b.getAttribute("aria-label");
    if (!f.className) f.className = "pl-vframe"; b.replaceWith(f);
  });
});
</script>""" % (esc(u["videos"]), items, esc(u["vnote"].replace(u["tt"], u["insta"]) if ig else u["vnote"]),
                 esc(p["instagram"] if ig else p["tiktok"]), esc(u["insta"] if ig else u["tt"]))


def schema(p, url, lang):
    d = {"@context": "https://schema.org", "@type": p["type"], "name": p["name"], "url": url, "telephone": p["phone"],
         "address": {"@type": "PostalAddress", "streetAddress": p["address"].split(",")[0], "addressLocality": p.get("locality", "Ialysos"), "postalCode": "85101", "addressCountry": "GR"},
         "sameAs": [p["site"]] + ([p["instagram"]] if p.get("instagram") else []) + ([p["tiktok"]] if p.get("tiktok") else []), "description": p["text"][lang][1],
         "image": url.split("/places/")[0].rsplit("/he", 1)[0].rsplit("/de", 1)[0] + "/img/places/%s-0.jpg" % p["slug"]}
    if p.get("schema_hours"):
        d["openingHours"] = p["schema_hours"]
    if p.get("cuisine"):
        d["servesCuisine"] = p["cuisine"]
    return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False).replace("</", "<\\/")


def build_places(css, site, site_dir):
    site, urls = site.rstrip("/"), []
    for p in PLACES:
        alts = "".join('<link rel="alternate" hreflang="%s" href="%s/%splaces/%s/">\n' % (l, site, "" if l == "en" else l + "/", p["slug"]) for l in UI)
        alts += '<link rel="alternate" hreflang="x-default" href="%s/places/%s/">\n' % (site, p["slug"])
        for lang in UI:
            url = "%s/%splaces/%s/" % (site, "" if lang == "en" else lang + "/", p["slug"])
            title = "%s – %s | Rhodes Travellers" % (p["name"], p["text"][lang][0])
            desc = p["text"][lang][1][:155]
            head = alts + schema(p, url, lang) + '<meta property="og:image" content="%s/img/places/%s-0.jpg">\n' % (site, p["slug"])
            if lang == "en":
                page = RA.page_shell(css + CSS, title, desc, url, head, body(p, lang, "../../", "../../img/"), "../../")
                out = os.path.join(site_dir, "places", p["slug"])
            else:
                page = RA.page_shell_loc(lang, css + CSS, title, desc, url, head, body(p, lang, "../../", "../../../img/"))
                out = os.path.join(site_dir, lang, "places", p["slug"])
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
                f.write(page)
            urls.append(url)
    return urls


def cards(lang, prefix):
    """Small partner cards for the home page. prefix = path to the places folder for this language."""
    u = UI.get(lang)
    return "".join(
        '<a class="pl-card" href="%s%s/"><span class="pl-tag">%s</span><b>%s</b><small>%s · Ialyssos</small><small><bdi dir="ltr">%s</bdi></small></a>'
        % (prefix, p["slug"], esc((u or UI["en"])["partner"]), esc(p["name"]), esc(u["kind"][p["kind"]]) if u else "%%KIND_%s%%" % p["kind"],
           esc(p["hours"].replace("-", "–"))) for p in PLACES)
