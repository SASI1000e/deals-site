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
        "slug": "el-greco", "name": "El Greco", "area": "ialyssos", "type": "Restaurant", "cuisine": "Greek", "kind": "restaurant", "cat": "food",
        "hl": ["greek_food", "every_day", "local", "near_airport"],
        "address": "Ialisou 477, Ialysos 851 01, Rhodes, Greece", "phone": "+30 2241 092867",
        "hours": "10:00-23:30", "schema_hours": "Mo-Su 10:00-23:30",
        "site": "https://el-greco-f2b33256.base44.app/", "photos": 8,
        "tiktok": "https://www.tiktok.com/@el.greco.ixia.rho",
        "videos": ["tt:7643549177967824150", "tt:7639992228634479894", "tt:7527777637960387862", "tt:7700463297597820182", "tt:7696186338684570902", "tt:7683523578955844886"],
        "text": {
            "en": ("A Greek restaurant in Ialyssos", "El Greco is a Greek restaurant on Ialisou Street in Ialyssos, on the north-west coast a short drive from Rhodes Town and the airport. The kitchen cooks traditional Greek dishes from family recipes, with fresh local ingredients.", "Open every day from 10:00 to 23:30, so it works for a late breakfast, a long lunch or dinner."),
            "he": ("מסעדה יוונית באיאליסוס", "El Greco היא מסעדה יוונית ברחוב איאליסו באיאליסוס, בחוף הצפון-מערבי, נסיעה קצרה מהעיר רודוס ומשדה התעופה. המטבח מבשל מנות יווניות מסורתיות לפי מתכונים משפחתיים, עם חומרי גלם מקומיים טריים.", "פתוחה כל יום מ-10:00 עד 23:30, כך שהיא מתאימה לארוחת בוקר מאוחרת, לצהריים ארוכים או לארוחת ערב."),
            "de": ("Griechisches Restaurant in Ialyssos", "El Greco ist ein griechisches Restaurant in der Ialisou-Straße in Ialyssos, an der Nordwestküste, nur eine kurze Fahrt von Rhodos-Stadt und dem Flughafen entfernt. Die Küche kocht traditionelle griechische Gerichte nach Familienrezepten, mit frischen Zutaten aus der Region.", "Täglich von 10:00 bis 23:30 Uhr geöffnet – für ein spätes Frühstück, ein langes Mittagessen oder das Abendessen."),
        },
    },
    {
        "slug": "rock-island", "name": "Rock Island", "area": "ialyssos", "type": "BarOrPub", "kind": "bar", "cat": "night",
        "hl": ["live_band", "free_entry", "requests", "cocktails"],
        "address": "Leof. Iraklidon 80, Ialysos 851 01, Rhodes, Greece", "phone": "+30 693 9134061",
        "email": "rockislandrhodes@gmail.com", "hours": "18:00-01:30", "schema_hours": "Mo-Su 18:00-01:30",
        "site": "https://rock-island-e5afb895.base44.app/", "photos": 9,
        "instagram": "https://www.instagram.com/_rock___island/", "facebook": "https://www.facebook.com/profile.php?id=61575164305881",
        "youtube": "https://www.youtube.com/@RockIslandRhodes",
        "videos": ["yt:v47vz3Sh0_s", "yt:gCjdA-zHFzg", "yt:cbAXBNcP46Q", "yt:SMSy5PDGs7g"],
        "text": {
            "en": ("Live rock bar in Ialyssos", "Rock Island is a rock bar on Iraklidon Avenue, the main road through Ialyssos and Ixia. A live band plays every night, from 60s and 70s classics to modern rock, and you can ask for your favourite songs. Entry is free and the drinks are cold.", "Open every evening from 18:00 to 01:30. To get a table, call ahead."),
            "he": ("בר רוק עם הופעות חיות באיאליסוס", "Rock Island הוא בר רוק בשדרות איראקלידון, הכביש הראשי של איאליסוס ואיקסיה. להקה חיה מנגנת כל ערב, מקלאסיקות של שנות ה-60 וה-70 ועד רוק עכשווי, ואפשר לבקש את השירים האהובים עליכם. הכניסה חופשית והמשקאות קרים.", "פתוח כל ערב מ-18:00 עד 01:30. כדי לקבל שולחן, התקשרו מראש."),
            "de": ("Rockbar mit Livemusik in Ialyssos", "Rock Island ist eine Rockbar an der Iraklidon-Allee, der Hauptstraße durch Ialyssos und Ixia. Jeden Abend spielt eine Liveband – von Klassikern der 60er und 70er bis zu modernem Rock – und du kannst dir deine Lieblingssongs wünschen. Der Eintritt ist frei, die Getränke sind kalt.", "Jeden Abend von 18:00 bis 01:30 Uhr geöffnet. Für einen Tisch ruf vorher an."),
        },
    },
    {
        "slug": "ixia-beach", "name": "IXIA Beach", "area": "ixia", "type": "Restaurant", "cuisine": "Greek", "kind": "beach", "cat": "beach", "every_day": False,
        "hl": ["on_beach", "sunbeds", "coffee", "cocktails"],
        "address": "Ixia Beach, Ixia, Rhodes, Greece", "locality": "Ixia", "phone": "+30 693 913 4061", "email": "beachixia@gmail.com",
        "hours": "09:00-18:30", "schema_hours": "",
        "site": "https://ixia-media-e515a93d.base44.app/", "instagram": "https://www.instagram.com/rhodes_ixia_beach/", "photos": 9,
        "text": {
            "en": ("Beach bar and restaurant on Ixia beach", "IXIA Beach is a beach bar and restaurant right on the sand at Ixia, on the north-west coast close to Rhodes Town. Rent a sunbed and umbrella, and order a Greek salad, a burger, coffee or a cocktail with a view of the sea.", "Open from 09:00 to 18:30. Opening days depend on the season, so call ahead outside the summer."),
            "he": ("בר-מסעדה על חוף איקסיה", "IXIA Beach הוא בר-מסעדה על החול בחוף איקסיה, בחוף הצפון-מערבי, קרוב לעיר רודוס. אפשר לשכור מיטת שיזוף ושמשייה, ולהזמין סלט יווני, המבורגר, קפה או קוקטייל מול הים.", "פתוח מ-09:00 עד 18:30. ימי הפתיחה תלויים בעונה, אז מחוץ לקיץ כדאי להתקשר מראש."),
            "de": ("Strandbar und Restaurant am Strand von Ixia", "IXIA Beach ist eine Strandbar mit Restaurant direkt am Strand von Ixia, an der Nordwestküste nahe Rhodos-Stadt. Miete eine Liege mit Sonnenschirm und bestell einen griechischen Salat, einen Burger, Kaffee oder einen Cocktail mit Blick aufs Meer.", "Geöffnet von 09:00 bis 18:30 Uhr. Die Öffnungstage hängen von der Saison ab – außerhalb des Sommers ruf am besten vorher an."),
        },
    },
    {
        "slug": "da-romeo", "name": "Da Romeo", "area": "ialyssos", "type": "Restaurant", "cuisine": ["Greek", "Italian", "Mexican"], "kind": "multi", "cat": "food",
        "hl": ["multi_cuisine", "vegan", "live_music", "all_day", "wheelchair", "cards"],
        "address": "Leof. Iraklidon 185, Ialysos 851 01, Rhodes, Greece", "phone": "+30 2241 093344",
        "hours": "10:00-23:30", "schema_hours": "Mo-Su 10:00-23:30",
        "site": "https://da-romeo-673de1f8.base44.app/", "instagram": "https://www.instagram.com/da_romeo_ixia_rhodes/", "photos": 5,
        "videos": ["ig:DcyyzhSMWJe"],
        "text": {
            "en": ("Greek, Italian and Mexican restaurant in Ialyssos", "Da Romeo is a restaurant on Iraklidon Avenue in Ialyssos, on the west coast near Ixia, with Greek, Italian and Mexican dishes on one à la carte menu, plus grills and Mediterranean plates. There are vegan and gluten-free options, a full bar and live music.", "Open every day from 10:00 to 23:30, from breakfast and brunch to dinner and late-night food. The restaurant is wheelchair accessible and takes credit cards."),
            "he": ("מסעדה יוונית, איטלקית ומקסיקנית באיאליסוס", "Da Romeo היא מסעדה בשדרות איראקלידון באיאליסוס, בחוף המערבי ליד איקסיה, עם מנות יווניות, איטלקיות ומקסיקניות בתפריט אחד, וגם גריל ומנות ים-תיכוניות. יש אפשרויות טבעוניות וללא גלוטן, בר מלא ומוזיקה חיה.", "פתוחה כל יום מ-10:00 עד 23:30, מארוחת בוקר ובראנץ' ועד ארוחת ערב ואוכל לשעות הלילה. המסעדה נגישה לכיסאות גלגלים ומקבלת כרטיסי אשראי."),
            "de": ("Griechisch, italienisch und mexikanisch in Ialyssos", "Da Romeo ist ein Restaurant an der Iraklidon-Allee in Ialyssos, an der Westküste nahe Ixia, mit griechischen, italienischen und mexikanischen Gerichten auf einer Karte, dazu Grill- und Mittelmeerküche. Es gibt vegane und glutenfreie Optionen, eine volle Bar und Livemusik.", "Täglich von 10:00 bis 23:30 Uhr geöffnet – vom Frühstück und Brunch bis zum Abendessen und späten Snack. Das Restaurant ist rollstuhlgerecht und nimmt Kreditkarten."),
        },
    },
    {
        "slug": "golden-fish", "name": "Golden Fish", "area": "ixia", "type": "Restaurant", "cuisine": ["Chinese", "Sushi"], "kind": "asian", "cat": "food",
        "hl": ["chinese", "sushi", "cocktails", "late"],
        "address": "Ixia, Rhodes, Greece", "locality": "Ixia", "phone": "+30 2241 092878",
        "hours": "17:00-01:00", "schema_hours": "Mo-Su 17:00-01:00",
        "maps_url": "https://www.google.com/maps/place/Golden+Fish/@36.4185257,28.1787269,17z/data=!3m1!4b1!4m5!3m4!1s0x149563b84ea1da93:0xa11332534c8fc316!8m2!3d36.4186346!4d28.1808964",
        "site": "https://golden-fish-9194ed50.base44.app/", "instagram": "https://www.instagram.com/golden_fish_rodos/", "facebook": "https://www.facebook.com/Goldenfishixiarodos", "photos": 10,
        "text": {
            "en": ("Chinese and sushi restaurant in Ixia", "Golden Fish is a Chinese restaurant in Ixia, on the north-west coast close to Rhodes Town, with a big choice of sushi alongside the Chinese kitchen. Sushi platters are made for sharing with family and friends, and the evening ends with the house cocktails.", "Open every day from 17:00 to 01:00. To book a table, call ahead."),
            "he": ("מסעדה סינית וסושי באיקסיה", "Golden Fish היא מסעדה סינית באיקסיה, בחוף הצפון-מערבי קרוב לעיר רודוס, עם מבחר גדול של סושי לצד המטבח הסיני. מגשי הסושי מתאימים לשיתוף עם המשפחה והחברים, ואת הערב סוגרים עם הקוקטיילים של הבית.", "פתוחה כל יום מ-17:00 עד 01:00. להזמנת שולחן, התקשרו מראש."),
            "de": ("Chinesisches Restaurant mit Sushi in Ixia", "Golden Fish ist ein chinesisches Restaurant in Ixia, an der Nordwestküste nahe Rhodos-Stadt, mit einer großen Sushi-Auswahl neben der chinesischen Küche. Die Sushi-Platten sind zum Teilen mit Familie und Freunden gemacht, und der Abend endet mit den Cocktails des Hauses.", "Täglich von 17:00 bis 01:00 Uhr geöffnet. Für einen Tisch ruf vorher an."),
        },
    },
]

UI = {
    "en": {"area": "Ialyssos", "partner": "Sponsored", "hours": "Opening hours", "daily": "Every day", "phone": "Phone", "address": "Address",
           "call": "Call", "dir": "Directions", "web": "Website", "home": "Rhodes trip planner", "places": "Recommended in Rhodes",
           "note": "Sponsored: a business that works with Rhodes Travellers. Opening hours can change, especially outside the summer season, so call ahead.",
           "videos": "Videos", "play": "Play video", "tt": "TikTok", "vnote": "Videos play from TikTok when you press play.", "kind": {"restaurant": "Greek restaurant", "bar": "Live rock bar", "beach": "Beach bar & restaurant", "multi": "Greek, Italian & Mexican", "asian": "Chinese & sushi"}, "insta": "Instagram"},
    "he": {"area": "איאליסוס", "partner": "ממומן", "hours": "שעות פתיחה", "daily": "כל יום", "phone": "טלפון", "address": "כתובת",
           "call": "התקשרו", "dir": "ניווט", "web": "לאתר", "home": "מתכנן הטיול לרודוס", "places": "מומלצים ברודוס",
           "note": "ממומן: עסק שעובד עם Rhodes Travellers. שעות הפתיחה יכולות להשתנות, במיוחד מחוץ לעונת הקיץ, אז כדאי להתקשר מראש.",
           "videos": "סרטונים", "play": "הפעלת הסרטון", "tt": "טיקטוק", "vnote": "הסרטונים נטענים מטיקטוק כשלוחצים על הפעלה.", "kind": {"restaurant": "מסעדה יוונית", "bar": "בר רוק עם הופעות חיות", "beach": "בר-מסעדה על החוף", "multi": "יווני, איטלקי ומקסיקני", "asian": "סיני וסושי"}, "insta": "אינסטגרם"},
    "de": {"area": "Ialyssos", "partner": "Anzeige", "hours": "Öffnungszeiten", "daily": "Täglich", "phone": "Telefon", "address": "Adresse",
           "call": "Anrufen", "dir": "Route", "web": "Website", "home": "Rhodos-Reiseplaner", "places": "Empfehlungen auf Rhodos",
           "note": "Anzeige: ein Unternehmen, das mit Rhodes Travellers zusammenarbeitet. Öffnungszeiten können sich ändern, besonders außerhalb der Sommersaison – ruf am besten vorher an.",
           "videos": "Videos", "play": "Video abspielen", "tt": "TikTok", "vnote": "Die Videos werden erst beim Abspielen von TikTok geladen.", "kind": {"restaurant": "Griechisches Restaurant", "bar": "Rockbar mit Livemusik", "beach": "Strandbar & Restaurant", "multi": "Griechisch, italienisch & mexikanisch", "asian": "Chinesisch & Sushi"}, "insta": "Instagram"},
}

# ---- other languages: templates/places_i18n/<lang>.json (page frame, labels and partner texts) ----
_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates", "places_i18n")
if os.path.isdir(_DIR):
    for _fn in sorted(os.listdir(_DIR)):
        _l = _fn[:-5]
        if not _fn.endswith(".json") or _l in UI or _l == "en" or _fn.startswith("extra_"):
            continue
        _d = json.load(open(os.path.join(_DIR, _fn), encoding="utf-8"))
        UI[_l] = _d["ui"]
        for _p in PLACES:
            _t = _d["places"].get(_p["slug"])
            if _t:
                _p["text"][_l] = (_t["title"], _t["text1"], _t["text2"])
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
        # guide-page labels for this language (written with the guide translations): templates/articles/<lang>/guide_ui.json
        _g = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates", "articles", _l, "guide_ui.json")
        if os.path.isfile(_g) and _l not in ("he", "de"):
            _gu = json.load(open(_g, encoding="utf-8"))
            _gu["car"] = tuple(_gu["car"])
            _gu.setdefault("gyg", {"fr": "fr-fr", "it": "it-it", "es": "es-es", "nl": "nl-nl", "sv": "sv-se", "no": "no-no", "da": "da-dk", "fi": "fi-fi",
                                   "pl": "pl-pl", "cs": "cs-cz", "hu": "hu-hu", "el": "el-gr"}.get(_l, "en-gb") + "/")
            _gu.setdefault("exp", {"fr": "www.expedia.fr", "it": "www.expedia.it", "es": "www.expedia.es", "nl": "www.expedia.nl", "sv": "www.expedia.se",
                                   "no": "www.expedia.no", "da": "www.expedia.dk", "fi": "www.expedia.fi"}.get(_l, "www.expedia.com"))
            _gu.setdefault("og_locale", {"no": "nb_NO", "da": "da_DK", "sv": "sv_SE", "cs": "cs_CZ", "el": "el_GR"}.get(_l, "%s_%s" % (_l, _l.upper())))
            RA.LOC[_l].update(_gu)
            if _gu.get("faq"):
                RA.FAQ_TITLES = RA.FAQ_TITLES + (_gu["faq"].lower(),)



# ---- extra labels (menu tab, categories, sections, highlight chips): templates/places_i18n/extra_<lang>.json ----
EX = {}
if os.path.isdir(_DIR):
    for _fn in os.listdir(_DIR):
        if _fn.startswith("extra_") and _fn.endswith(".json"):
            EX[_fn[6:-5]] = json.load(open(os.path.join(_DIR, _fn), encoding="utf-8"))


def ex(lang, *keys):
    """A label in this language, falling back to English."""
    for d in (EX.get(lang, {}), EX.get("en", {})):
        v = d
        for k in keys:
            v = v.get(k) if isinstance(v, dict) else None
        if v:
            return v
    return keys[-1]


for _l in list(RA.LOC):
    RA.LOC[_l]["places_nav"] = ex(_l, "nav")

CATS = ["food", "night", "beach"]   # order of the filter tabs; add a new key here (and in extra_*.json "cats") for new kinds of business
PLATFORM = {"tt": "TikTok", "yt": "YouTube", "ig": "Instagram"}
BACK = {"en": "Back", "he": "חזרה", "de": "Zurück", "fr": "Retour", "it": "Indietro", "es": "Volver", "nl": "Terug", "sv": "Tillbaka",
        "no": "Tilbake", "da": "Tilbage", "fi": "Takaisin", "pl": "Wróć", "cs": "Zpět", "hu": "Vissza", "el": "Πίσω"}

CSS = """
  /* ---- business page: a mini-site per partner ---- */
  .pl { --night: #071A2E; --glass: rgba(255,255,255,.12); --glass-line: rgba(255,255,255,.22); }
  .pl-hero { position: relative; min-height: 92vh; min-height: 92svh; display: flex; align-items: flex-end; color: #fff; background: var(--night); overflow: hidden; isolation: isolate; }
  .pl-slides { position: absolute; inset: 0; z-index: -2; }
  .pl-slides i { position: absolute; inset: -4%; background: center / cover no-repeat; opacity: 0; animation: plFade 21s infinite, plDrift 21s infinite ease-in-out; }
  .pl-slides i:nth-child(1) { animation-delay: -1.1s; }
  .pl-slides i:nth-child(2) { animation-delay: 6s; } .pl-slides i:nth-child(3) { animation-delay: 13s; }
  .pl-slides i:only-child { animation: plDrift 21s infinite alternate ease-in-out; opacity: 1; }
  @keyframes plFade { 0% { opacity: 0; } 5% { opacity: 1; } 33% { opacity: 1; } 39% { opacity: 0; } 100% { opacity: 0; } }
  @keyframes plDrift { 0% { transform: scale(1.02) translate(0, 0); } 40% { transform: scale(1.12) translate(-1.5%, -1%); } 100% { transform: scale(1.12) translate(-1.5%, -1%); } }
  .pl-hero::before { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(180deg, rgba(7,26,46,.55) 0%, rgba(7,26,46,0) 26%, rgba(7,26,46,.15) 50%, rgba(7,26,46,.92) 100%), linear-gradient(90deg, rgba(7,26,46,.55), rgba(7,26,46,0) 60%); }
  [dir="rtl"] .pl-hero::before { background: linear-gradient(180deg, rgba(7,26,46,.55) 0%, rgba(7,26,46,0) 26%, rgba(7,26,46,.15) 50%, rgba(7,26,46,.92) 100%), linear-gradient(270deg, rgba(7,26,46,.55), rgba(7,26,46,0) 60%); }
  .pl-top { position: absolute; top: 0; inset-inline: 0; display: flex; justify-content: space-between; align-items: center; gap: 12px; padding: 20px max(20px, calc((100% - 1200px) / 2)); }
  .pl-back { display: inline-flex; align-items: center; gap: 8px; padding: 9px 16px; border-radius: 999px; background: var(--glass); border: 1px solid var(--glass-line); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); color: #fff; font-weight: 700; font-size: 14.5px; text-decoration: none; }
  .pl-back:hover { background: rgba(255,255,255,.22); }
  .pl-top .crumbs { font-size: 13.5px; color: rgba(255,255,255,.8); }
  .pl-top .crumbs a { color: #fff; }
  .pl-hero-in { width: 100%; max-width: 1200px; margin: 0 auto; padding: 0 20px clamp(36px, 7vh, 72px); }
  .pl-id { display: flex; align-items: center; gap: 14px; margin-bottom: 18px; }
  .pl-logo-wrap { display: grid; justify-items: center; gap: 6px; flex-shrink: 0; }
  .pl-logo { width: 74px; height: 74px; border-radius: 50%; object-fit: cover; border: 2px solid rgba(255,255,255,.9); background: #fff; box-shadow: 0 10px 30px rgba(0,0,0,.35); }
  .pl-tag { display: inline-block; background: var(--aegean, #0E2A47); color: #fff; font-size: 10.5px; font-weight: 800; letter-spacing: .02em; border-radius: 999px; padding: 2px 8px; }
  .pl-hero .pl-tag { background: rgba(7,26,46,.75); border: 1px solid var(--glass-line); }
  .pl-kind { color: rgba(255,255,255,.9); font-size: 17px; margin: 0; font-weight: 600; }
  .pl-hero h1 { font-family: var(--display); font-weight: 400; font-size: clamp(56px, 11vw, 148px); line-height: .9; letter-spacing: -.02em; margin: 0 0 22px; text-wrap: balance; text-shadow: 0 6px 40px rgba(0,0,0,.35); }
  .pl-lede { max-width: 46ch; font-size: clamp(17px, 1.6vw, 20px); line-height: 1.55; color: rgba(255,255,255,.92); margin: 0 0 26px; }
  .pl-cta { display: flex; flex-wrap: wrap; gap: 10px; }
  .pl-hchips { display: flex; flex-wrap: wrap; gap: 8px; margin: 0 0 26px; padding: 0; list-style: none; }
  .pl-hchips li { padding: 6px 14px; border-radius: 999px; background: var(--glass); border: 1px solid var(--glass-line); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); font-size: 14.5px; font-weight: 600; }
  .pl-cta a { text-decoration: none; justify-content: center; min-height: 50px; padding-inline: 22px; font-size: 16px; }
  .pl-glassbtn { display: inline-flex; align-items: center; gap: 8px; border-radius: 999px; background: var(--glass); border: 1px solid var(--glass-line); backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); color: #fff; font-weight: 700; }
  .pl-glassbtn:hover { background: rgba(255,255,255,.24); }
  /* sticky section bar */
  .pl-bar { position: sticky; top: 56px; z-index: 40; background: rgba(255,255,255,.82); backdrop-filter: saturate(1.4) blur(16px); -webkit-backdrop-filter: saturate(1.4) blur(16px); border-bottom: 1px solid var(--line); }
  .pl-bar-in { max-width: 1200px; margin: 0 auto; padding: 0 20px; display: flex; align-items: center; gap: 6px; min-height: 58px; overflow-x: auto; scrollbar-width: none; }
  .pl-bar-in::-webkit-scrollbar { display: none; }
  .pl-bar b { font-family: var(--display); font-weight: 400; font-size: 21px; color: var(--aegean); margin-inline-end: 14px; white-space: nowrap; }
  .pl-bar a { white-space: nowrap; color: var(--ink); text-decoration: none; font-weight: 600; font-size: 15px; padding: 8px 12px; border-radius: 999px; }
  .pl-bar a:hover, .pl-bar a.on { background: var(--sea-tint); color: var(--aegean); }
  .pl-bar .pl-bar-call { margin-inline-start: auto; background: var(--bloom); color: #fff; padding: 8px 16px; }
  .pl-bar .pl-bar-call:hover { background: var(--bloom); filter: brightness(1.08); color: #fff; }
  /* facts band */
  .pl-facts { background: var(--night); color: #fff; }
  .pl-facts-in { max-width: 1200px; margin: 0 auto; padding: 34px 20px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 24px; }
  .pl-facts-in > div { border-inline-start: 1px solid rgba(255,255,255,.18); padding-inline-start: 18px; }
  .pl-facts b { display: block; font-size: 13px; font-weight: 700; color: rgba(255,255,255,.6); margin-bottom: 6px; }
  .pl-facts span, .pl-facts a { font-size: 18px; color: #fff; line-height: 1.4; }
  .pl-facts bdi, .pl-hchips bdi, .pl-loc-card bdi { white-space: nowrap; }
  .pl-facts a { text-decoration: none; border-bottom: 1px solid rgba(255,255,255,.35); }
  .pl-follow { display: flex; flex-wrap: wrap; gap: 6px; }
  .pl-facts .pl-follow a { font-size: 14px; font-weight: 700; border: 1px solid rgba(255,255,255,.3); border-radius: 999px; padding: 5px 12px; }
  .pl-facts .pl-follow a:hover { background: rgba(255,255,255,.12); }
  /* sections */
  .pl-sec { max-width: 1200px; margin: 0 auto; padding: clamp(56px, 8vw, 96px) 20px 0; scroll-margin-top: 120px; }
  .pl-sec h2, .pl-more h2 { font-family: var(--display); font-weight: 400; font-size: clamp(34px, 4.6vw, 56px); line-height: 1; letter-spacing: -.01em; margin: 0 0 26px; color: var(--aegean); }
  .pl-about { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, .95fr); gap: clamp(28px, 5vw, 72px); align-items: center; }
  .pl-about .big { font-family: var(--display); font-size: clamp(21px, 1.9vw, 25px); line-height: 1.45; color: var(--ink); margin: 0 0 20px; }
  .pl-about p { font-size: 18px; line-height: 1.75; margin: 0 0 22px; color: var(--ink); }
  .pl-hl { display: flex; flex-wrap: wrap; gap: 8px; margin: 0; padding: 0; list-style: none; }
  .pl-hl li { background: var(--sea-tint); color: var(--aegean); border-radius: 999px; padding: 8px 15px; font-weight: 700; font-size: 14.5px; }
  .pl-hl li::before { content: "✓ "; color: var(--sea); }
  .pl-collage { position: relative; aspect-ratio: 4 / 4.4; }
  .pl-collage img { position: absolute; object-fit: cover; border-radius: 22px; box-shadow: 0 24px 60px rgba(7,26,46,.22); }
  .pl-collage img:first-child { top: 0; inset-inline-end: 0; width: 84%; height: 86%; }
  .pl-collage img:last-child { width: 48%; height: 46%; inset-inline-start: 0; bottom: 0; border: 6px solid var(--bg); }
  /* bento gallery */
  .pl-gal { display: grid; grid-template-columns: repeat(4, 1fr); grid-auto-rows: clamp(140px, 17vw, 220px); grid-auto-flow: dense; gap: 10px; }
  .pl-gal button { position: relative; padding: 0; border: 0; border-radius: 16px; overflow: hidden; cursor: zoom-in; background: var(--line); }
  .pl-gal button:nth-child(6n+1) { grid-column: span 2; grid-row: span 2; }
  .pl-gal button:nth-child(6n+4) { grid-row: span 2; }
  .pl-gal button:nth-child(6n+5) { grid-column: span 2; }
  .pl-gal img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .6s cubic-bezier(.2,.7,.2,1); }
  .pl-gal button:hover img { transform: scale(1.06); }
  .pl-gal button:focus-visible { outline: 3px solid var(--bloom); outline-offset: 3px; }
  /* video reel */
  .pl-reelwrap { position: relative; }
  .pl-vids { display: grid; grid-auto-flow: column; grid-auto-columns: clamp(220px, 24vw, 280px); gap: 14px; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: 8px; scrollbar-width: thin; }
  .pl-vids.wide { grid-auto-columns: clamp(300px, 46vw, 560px); }
  .pl-vids > * { scroll-snap-align: start; }
  .pl-vid, .pl-vframe { width: 100%; aspect-ratio: 9 / 16; border-radius: 20px; border: 0; }
  .pl-vids.wide .pl-vid, .pl-vids.wide .pl-vframe { aspect-ratio: 16 / 9; }
  .pl-vid { position: relative; cursor: pointer; background: #0B2A4A center / cover no-repeat; overflow: hidden; transition: transform .3s ease; }
  .pl-vid:hover { transform: translateY(-4px); }
  .pl-vid::before { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(7,26,46,0) 40%, rgba(7,26,46,.7)); }
  .pl-vid span { position: relative; display: grid; place-items: center; width: 64px; height: 64px; margin: auto; border-radius: 50%; background: rgba(255,255,255,.2); border: 1px solid rgba(255,255,255,.5); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); color: #fff; font-size: 22px; }
  .pl-vid small { position: absolute; inset-inline-start: 14px; bottom: 12px; color: #fff; font-weight: 700; font-size: 13px; }
  .pl-vid:focus-visible { outline: 3px solid var(--bloom); outline-offset: 3px; }
  .pl-vframe { background: #000; }
  .pl-vframe.ig { aspect-ratio: auto; height: 620px; background: #fff; border: 1px solid var(--line); }
  .pl-arrows { display: flex; gap: 8px; justify-content: flex-end; margin: -64px 0 22px; }
  .pl-arrows button { width: 44px; height: 44px; border-radius: 50%; border: 1px solid var(--line); background: var(--surface); color: var(--aegean); font-size: 20px; cursor: pointer; }
  .pl-arrows button:hover { border-color: var(--sea); }
  .pl-small { font-size: 13.5px; color: var(--muted); margin: 12px 0 0; }
  /* location */
  .pl-loc { position: relative; border-radius: 26px; overflow: hidden; min-height: 440px; background: var(--sea-tint) center / cover no-repeat; display: grid; align-items: end; }
  .pl-loc::before { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(7,26,46,.15), rgba(7,26,46,.6)); }
  .pl-loc iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
  .pl-loc.on::before { display: none; }
  .pl-loc-card { position: relative; z-index: 2; margin: 20px; max-width: 380px; background: var(--surface); border-radius: 20px; padding: 22px; box-shadow: 0 20px 50px rgba(7,26,46,.3); display: grid; gap: 12px; }
  .pl-loc-card h3 { margin: 0; font-family: var(--display); font-weight: 400; font-size: 26px; color: var(--aegean); }
  .pl-loc-card p { margin: 0; font-size: 15.5px; }
  .pl-btns { display: flex; flex-wrap: wrap; gap: 8px; }
  .pl-btns a, .pl-btns button { text-decoration: none; justify-content: center; }
  .pl-more { max-width: 1200px; margin: 0 auto; padding: clamp(56px, 8vw, 96px) 20px 0; }
  .pl-biz { max-width: 1160px; margin: 48px auto 0; display: flex; align-items: center; justify-content: space-between; gap: 16px 24px; flex-wrap: wrap; padding: 22px 26px; border-radius: 20px; background: var(--sea-tint); box-shadow: inset 0 0 0 1px var(--line); }
  .pl-biz b { display: block; font: 700 20px var(--display); color: var(--aegean); }
  .pl-biz span { color: var(--ink); font-size: 15.5px; }
  .wrap .pl-biz { margin-left: 0; margin-right: 0; }
  main > .pl-biz { margin-left: 20px; margin-right: 20px; }
  @media (min-width: 1200px) { main > .pl-biz { margin-left: auto; margin-right: auto; } }
  .pl-note { max-width: 1200px; margin: 18px auto 0; padding: 0 20px 90px; font-size: 13px; color: var(--muted); }
  .pl-dock { display: none; }
  @media (prefers-reduced-motion: reduce) { .pl-slides i { animation: none; opacity: 1; } .pl-slides i:not(:first-child) { display: none; } .pl-gal img, .pl-vid { transition: none; } }
  /* cards (index + "more") */
  .plc-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px; }
  .plc { display: grid; text-decoration: none; color: var(--ink); background: var(--surface); border: 1px solid var(--line); border-radius: 18px; overflow: hidden; transition: transform .2s ease, box-shadow .2s ease; }
  .plc:hover { transform: translateY(-3px); box-shadow: 0 14px 32px rgba(11,42,74,.14); }
  .plc[hidden] { display: none; }
  .plc-img { display: block; aspect-ratio: 16 / 10; overflow: hidden; }
  .plc-img img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .plc-b { display: grid; gap: 8px; padding: 12px 14px 14px; }
  .plc-top { display: flex; align-items: center; gap: 10px; }
  .plc-logo-wrap { display: grid; justify-items: center; gap: 3px; flex-shrink: 0; }
  .plc-logo { width: 46px; height: 46px; border-radius: 50%; object-fit: cover; border: 2px solid var(--line); margin-top: -34px; background: #fff; }
  .plc-logo-wrap .pl-tag { font-size: 9.5px; padding: 1px 6px; }
  .plc-top b { display: block; font-size: 18px; }
  .plc-top small { color: var(--muted); font-size: 13.5px; }
  .plc-hl { display: flex; flex-wrap: wrap; gap: 5px; }
  .plc-hl span { font-size: 12px; font-weight: 700; color: var(--aegean); background: var(--sea-tint); border-radius: 999px; padding: 2px 9px; }
  .plc-meta { font-size: 13.5px; color: var(--muted); }
  /* index page */
  .pli-top { background: var(--aegean); color: #fff; padding: 38px 0 30px; }
  .pli-top .crumbs a { color: #fff; }
  .pli-top h1 { font-family: var(--display); font-weight: 400; font-size: clamp(36px, 6vw, 60px); line-height: 1.05; margin: 10px 0 8px; }
  .pli-top p { color: rgba(255,255,255,.88); font-size: 18px; max-width: 60ch; margin: 0; }
  .pli-tabs { display: flex; gap: 8px; flex-wrap: wrap; margin: 24px 0 18px; }
  .pli-tabs button { border: 1.5px solid var(--line); background: var(--surface); color: var(--aegean); font: 700 15px var(--text); padding: 8px 16px; border-radius: 999px; cursor: pointer; }
  .pli-tabs button[aria-pressed="true"] { background: var(--aegean); border-color: var(--aegean); color: #fff; }
  .pli-tabs small { opacity: .7; font-weight: 600; }
  /* lightbox */
  .lb { position: fixed; inset: 0; z-index: 200; background: rgba(5,15,28,.94); display: grid; place-items: center; }
  .lb[hidden] { display: none; }
  .lb img { max-width: 92vw; max-height: 86vh; border-radius: 10px; }
  .lb button { position: absolute; border: 0; background: rgba(255,255,255,.14); color: #fff; width: 48px; height: 48px; border-radius: 50%; font-size: 22px; cursor: pointer; }
  .lb button:hover { background: rgba(255,255,255,.28); }
  .lb .lb-x { top: 16px; inset-inline-end: 16px; }
  .lb .lb-p { left: 16px; top: 50%; } .lb .lb-n { right: 16px; top: 50%; }
  @media (max-width: 860px) {
    .pl-hero { min-height: 88vh; min-height: 88svh; }
    .pl-top .crumbs { display: none; }
    .pl-logo { width: 60px; height: 60px; }
    .pl-facts-in { grid-template-columns: 1fr 1fr; gap: 20px 16px; padding: 26px 20px; }
    .pl-about { grid-template-columns: 1fr; }
    .pl-collage { max-width: 520px; width: 100%; }
    .pl-gal { grid-template-columns: repeat(2, 1fr); grid-auto-rows: 140px; }
    .pl-gal button:nth-child(6n+1), .pl-gal button:nth-child(6n+5) { grid-column: span 2; }
    .pl-gal button:nth-child(6n+1) { grid-row: span 2; }
    .pl-arrows { display: none; }
    .pl-bar { top: 56px; }
    .pl-bar .pl-bar-call { display: none; }
    .pl-loc { min-height: 380px; }
    .pl-dock { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; position: fixed; left: 12px; right: 12px; bottom: calc(12px + env(safe-area-inset-bottom)); z-index: 60; }
    .pl-dock a { justify-content: center; box-shadow: 0 10px 30px rgba(8,28,50,.35); }
    body:has(.pl-dock) .rt-a11y-btn { bottom: 84px !important; }
  }
"""


def maps(p):
    if p.get("maps_url"):
        return p["maps_url"]
    return "https://www.google.com/maps/search/?api=1&query=" + quote(p["name"] + ", " + p["address"])


def map_embed(p):
    q = p.get("geo") or (p["name"] + ", " + p["address"])
    return "https://maps.google.com/maps?q=" + quote(q) + "&z=16&output=embed"


def area(p, lang):
    return AREA[p["area"]].get(lang, AREA[p["area"]]["en"])


def card(p, lang, href, img):
    u = UI[lang]
    hl = "".join("<span>%s</span>" % esc(ex(lang, "hl", k)) for k in p.get("hl", [])[:3])
    return ('<a class="plc" href="%s" data-cat="%s"><span class="plc-img"><img src="%splaces/%s-1-s.webp" alt="" loading="lazy" width="640" height="400"></span>'
            '<span class="plc-b"><span class="plc-top"><span class="plc-logo-wrap"><img class="plc-logo" src="%splaces/%s-logo.webp" alt="" width="46" height="46"><span class="pl-tag">%s</span></span>'
            '<span><b>%s</b><small>%s · %s</small></span></span><span class="plc-hl">%s</span><span class="plc-meta">🕒 <bdi dir="ltr">%s</bdi></span></span></a>'
            % (esc(href), p["cat"], img, p["slug"], img, p["slug"], esc(u["partner"]), esc(p["name"]), esc(u["kind"][p["kind"]]), esc(area(p, lang)), hl,
               esc(p["hours"].replace("-", "–"))))


def videos(p, lang, img):
    """Videos behind a click: nothing loads from TikTok, YouTube or Instagram until the visitor presses play."""
    vids = p.get("videos") or []
    if not vids:
        return ""
    u = UI[lang]
    kinds = {v.split(":")[0] for v in vids}
    wide = kinds == {"yt"}
    items = "".join(
        '<button type="button" class="pl-vid" data-v="%s" style="background-image:url(\'%splaces/%s-%d-s.webp\')" aria-label="%s %d"><span aria-hidden="true">▶</span><small>%s</small></button>'
        % (esc(v), img, p["slug"], i % p["photos"], esc(u["play"]), i + 1, PLATFORM[v.split(":")[0]]) for i, v in enumerate(vids))
    plat = " / ".join(PLATFORM[k] for k in sorted(kinds))
    arrows = ('<div class="pl-arrows"><button type="button" data-d="-1" aria-label="%s">%s</button><button type="button" data-d="1" aria-label="%s">%s</button></div>'
              % (esc(ex(lang, "sec", "prev")), "→" if lang == "he" else "‹", esc(ex(lang, "sec", "next")), "←" if lang == "he" else "›")) if len(vids) > 3 else ""
    return '<section class="pl-sec" id="videos"><h2>%s</h2>%s<div class="pl-vids%s">%s</div><p class="pl-small">%s</p></section>' % (
        esc(ex(lang, "sec", "videos")), arrows, " wide" if wide else "", items, esc(ex(lang, "sec", "vnote").replace("{p}", plat)))


def follow(p, lang):
    links = [(p.get(k), n) for k, n in (("instagram", "Instagram"), ("tiktok", "TikTok"), ("youtube", "YouTube"), ("facebook", "Facebook"))]
    links = [(h, n) for h, n in links if h]
    if not links:
        return ""
    return '<div><b>%s</b><div class="pl-follow">%s</div></div>' % (esc(ex(lang, "sec", "follow")), "".join(
        '<a href="%s" target="_blank" rel="sponsored noopener">%s</a>' % (esc(h), n) for h, n in links))


JS = """<script>
(function () {
  // gallery lightbox
  var btns = [].slice.call(document.querySelectorAll(".pl-gal button")), lb = document.getElementById("lb"), im = lb && lb.querySelector("img"), cur = 0, opener = null;
  function show(i) { cur = (i + btns.length) % btns.length; im.src = btns[cur].dataset.full; im.alt = btns[cur].querySelector("img").alt; }
  function open(i) { opener = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = "hidden"; lb.querySelector(".lb-x").focus(); }
  function close() { lb.hidden = true; document.body.style.overflow = ""; if (opener) opener.focus(); }
  btns.forEach(function (b, i) { b.addEventListener("click", function () { open(i); }); });
  if (lb) {
    lb.querySelector(".lb-x").addEventListener("click", close);
    lb.querySelector(".lb-p").addEventListener("click", function () { show(cur - 1); });
    lb.querySelector(".lb-n").addEventListener("click", function () { show(cur + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) { if (lb.hidden) return; if (e.key === "Escape") close(); if (e.key === "ArrowRight") show(cur + 1); if (e.key === "ArrowLeft") show(cur - 1); });
    var sx = null; lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) { if (sx == null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1)); sx = null; });
  }
  // videos load only on play
  document.querySelectorAll(".pl-vid").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.dataset.v, k = v.slice(0, 2), id = v.slice(3), f = document.createElement("iframe");
      f.src = k === "yt" ? "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0" : k === "ig" ? "https://www.instagram.com/reel/" + id + "/embed/" : "https://www.tiktok.com/player/v1/" + id + "?music_info=1&description=1";
      f.className = "pl-vframe" + (k === "ig" ? " ig" : ""); f.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture"; f.allowFullscreen = true; f.title = b.getAttribute("aria-label");
      b.replaceWith(f);
    });
  });
  // map loads only on request
  var mb = document.querySelector("[data-map]");
  if (mb) mb.addEventListener("click", function () { var box = document.querySelector(".pl-loc"), f = document.createElement("iframe"); f.src = mb.dataset.map; f.title = mb.textContent; f.loading = "lazy"; box.appendChild(f); box.classList.add("on"); mb.remove(); });
  // video reel arrows
  var reel = document.querySelector(".pl-vids");
  document.querySelectorAll(".pl-arrows button").forEach(function (b) {
    b.addEventListener("click", function () { var d = +b.dataset.d * (document.dir === "rtl" ? -1 : 1); reel.scrollBy({ left: d * reel.clientWidth * 0.8, behavior: "smooth" }); });
  });
  // highlight the section you're reading in the sticky bar
  var links = [].slice.call(document.querySelectorAll(".pl-bar-in a[href^='#']"));
  if ("IntersectionObserver" in window && links.length) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) links.forEach(function (a) { a.classList.toggle("on", a.getAttribute("href") === "#" + e.target.id); }); }); }, { rootMargin: "-45% 0px -50% 0px" });
    links.forEach(function (a) { var t = document.querySelector(a.getAttribute("href")); if (t) io.observe(t); });
  }
})();
</script>"""


def body(p, lang, root, img, idx):
    """root = this language's home page, idx = this language's /places/ page (both relative)."""
    u, (kind_line, d1, d2) = UI[lang], p["text"][lang]
    tel = p["phone"].replace(" ", "")
    n = p["photos"]
    alt = "%s, %s" % (p["name"], u["kind"][p["kind"]])
    gal = "".join('<button type="button" data-full="%splaces/%s-%d.webp" aria-label="%s %d"><img src="%splaces/%s-%d-s.webp" alt="%s" loading="lazy"></button>'
                  % (img, p["slug"], i, esc(ex(lang, "sec", "view")), i + 1, img, p["slug"], i, esc(alt)) for i in range(n))
    hours = (esc(u["daily"]) + " · " if p.get("every_day", True) else "") + '<bdi dir="ltr">%s</bdi>' % esc(p["hours"].replace("-", "–"))
    hl = "".join("<li>%s</li>" % esc(ex(lang, "hl", k)) for k in p.get("hl", []))
    others = [o for o in PLACES if o["slug"] != p["slug"]]
    others.sort(key=lambda o: (o["cat"] != p["cat"]))
    more = "".join(card(o, lang, "%s%s/" % (idx, o["slug"]), img) for o in others[:3])
    arrow_back, arrow_prev, arrow_next = ("→", "→", "←") if lang == "he" else ("←", "‹", "›")
    return """<main id="main" class="pl">
<header class="pl-hero">
  <div class="pl-slides" aria-hidden="true">%(slides)s</div>
  <div class="pl-top">
    <a class="pl-back" href="%(idx)s" onclick="if (document.referrer.indexOf(location.origin) === 0 &amp;&amp; history.length > 1) { history.back(); return false; }"><span aria-hidden="true">%(ab)s</span> %(back)s</a>
    <div class="crumbs"><a href="%(root)s">%(home)s</a> › <a href="%(idx)s">%(places)s</a></div>
  </div>
  <div class="pl-hero-in">
    <div class="pl-id">
      <div class="pl-logo-wrap"><img class="pl-logo" src="%(img)splaces/%(slug)s-logo.webp" alt="" width="74" height="74"><span class="pl-tag">%(partner)s</span></div>
      <p class="pl-kind">%(kline)s</p>
    </div>
    <h1>%(name)s</h1>
    <ul class="pl-hchips"><li>🕒 %(hours)s</li>%(hchips)s</ul>
    <div class="pl-cta"><a class="btn btn-bloom" href="tel:%(tel)s">📞 %(call)s</a><a class="pl-glassbtn" href="%(maps)s" target="_blank" rel="sponsored noopener">🧭 %(dir)s</a>%(vbtn)s</div>
  </div>
</header>
<nav class="pl-bar" aria-label="%(name)s"><div class="pl-bar-in"><b>%(name)s</b>
  <a href="#about">%(s_about)s</a><a href="#photos">%(s_photos)s</a>%(vnav)s<a href="#location">%(s_loc)s</a>
  <a class="pl-bar-call" href="tel:%(tel)s">📞 %(call)s</a></div></nav>
<section class="pl-facts" aria-label="%(name)s"><div class="pl-facts-in">
  <div><b>%(l_hours)s</b><span>%(hours)s</span></div>
  <div><b>%(l_addr)s</b><span><bdi dir="ltr">%(address)s</bdi></span></div>
  <div><b>%(l_phone)s</b><a href="tel:%(tel)s"><bdi dir="ltr">%(phone)s</bdi></a></div>
  %(follow)s
</div></section>
<section class="pl-sec" id="about"><div class="pl-about">
  <div><h2>%(s_about)s</h2><p class="big">%(d1)s</p><p>%(d2)s</p><ul class="pl-hl">%(hl)s</ul></div>
  <div class="pl-collage" aria-hidden="true"><img src="%(img)splaces/%(slug)s-%(c1)d.webp" alt="" loading="lazy"><img src="%(img)splaces/%(slug)s-%(c2)d-s.webp" alt="" loading="lazy"></div>
</div></section>
<section class="pl-sec" id="photos"><h2>%(s_photos)s</h2><div class="pl-gal">%(gal)s</div></section>
%(videos)s
<section class="pl-sec" id="location"><h2>%(s_loc)s</h2>
  <div class="pl-loc" style="background-image:url('%(img)splaces/%(slug)s-%(c3)d.webp')">
    <div class="pl-loc-card"><h3>%(name)s</h3><p><bdi dir="ltr">%(address)s</bdi></p><p>🕒 %(hours)s</p>
      <div class="pl-btns"><a class="btn btn-bloom" href="%(maps)s" target="_blank" rel="sponsored noopener">🧭 %(dir)s</a><button type="button" class="btn btn-line" data-map="%(embed)s">📍 %(s_map)s</button></div></div>
  </div>
  <p class="pl-small">%(s_mapnote)s</p></section>
<section class="pl-more"><h2>%(s_more)s</h2><div class="plc-grid">%(more)s</div></section>
%(biz)s
<p class="pl-note">%(note)s</p>
<div class="pl-dock"><a class="btn btn-bloom" href="tel:%(tel)s">📞 %(call)s</a><a class="btn btn-dock2" href="%(maps)s" target="_blank" rel="sponsored noopener">🧭 %(dir)s</a></div>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="%(s_photos)s"><img src="" alt="">
  <button type="button" class="lb-x" aria-label="%(s_close)s">✕</button><button type="button" class="lb-p" aria-label="%(s_prev)s">%(ap)s</button><button type="button" class="lb-n" aria-label="%(s_next)s">%(an)s</button></div>
</main>""" % {
        "slides": "".join('<i style="background-image:url(\'%splaces/%s-%d.webp\')"></i>' % (img, p["slug"], i) for i in range(min(3, n))),
        "kline": esc(kind_line), "hchips": "".join("<li>%s</li>" % esc(ex(lang, "hl", k)) for k in [k for k in p.get("hl", []) if k not in ("every_day", "all_day")][:2]),
        "vbtn": ('<a class="pl-glassbtn" href="#videos">▶ %s</a>' % esc(ex(lang, "sec", "videos"))) if p.get("videos") else "",
        "vnav": ('<a href="#videos">%s</a>' % esc(ex(lang, "sec", "videos"))) if p.get("videos") else "",
        "c1": 3 % n, "c2": 4 % n, "c3": 5 % n,
        "img": img, "biz": biz_cta(lang, img[:-4]), "slug": p["slug"], "idx": idx, "root": root, "ab": arrow_back, "ap": arrow_prev, "an": arrow_next, "back": esc(BACK.get(lang, "Back")),
        "home": esc(u["home"]), "places": esc(u["places"]), "partner": esc(u["partner"]), "name": esc(p["name"]), "kind": esc(u["kind"][p["kind"]]),
        "area": esc(area(p, lang)), "hours": hours, "hl": hl, "s_about": esc(ex(lang, "sec", "about")), "d1": esc(d1), "d2": esc(d2),
        "s_photos": esc(ex(lang, "sec", "photos")), "gal": gal, "videos": videos(p, lang, img), "s_loc": esc(ex(lang, "sec", "location")),
        "embed": esc(map_embed(p)), "s_map": esc(ex(lang, "sec", "map")), "address": esc(p["address"]), "s_mapnote": esc(ex(lang, "sec", "mapnote")),
        "l_hours": esc(u["hours"]), "l_phone": esc(u["phone"]), "l_addr": esc(u["address"]), "tel": esc(tel), "phone": esc(p["phone"]),
        "call": esc(u["call"]), "maps": esc(maps(p)), "dir": esc(u["dir"]), "follow": follow(p, lang), "s_more": esc(ex(lang, "sec", "more")), "more": more,
        "note": esc(u["note"]), "s_close": esc(ex(lang, "sec", "close")), "s_prev": esc(ex(lang, "sec", "prev")), "s_next": esc(ex(lang, "sec", "next"))}


def biz_cta(lang, root):
    """Invite Rhodes businesses to get in touch about advertising (links to the English /partner/ form)."""
    return ('<aside class="pl-biz"><div><b>%s</b><span>%s</span></div><a class="btn btn-bloom" href="%spartner/#contact">%s</a></aside>'
            % (esc(ex(lang, "biz", "q")), esc(ex(lang, "biz", "t")), root, esc(ex(lang, "biz", "b"))))


def index_body(lang, root, img):
    u = UI[lang]
    cats = [c for c in CATS if any(p["cat"] == c for p in PLACES)]
    tabs = '<button type="button" aria-pressed="true" data-c="all">%s <small>%d</small></button>' % (esc(ex(lang, "cats", "all")), len(PLACES))
    tabs += "".join('<button type="button" aria-pressed="false" data-c="%s">%s <small>%d</small></button>' % (c, esc(ex(lang, "cats", c)), sum(p["cat"] == c for p in PLACES)) for c in cats)
    grid = "".join(card(p, lang, "%s/" % p["slug"], img) for p in PLACES)
    return """<main id="main">
<div class="pli-top"><div class="wrap">
  <div class="crumbs"><a href="%s">%s</a></div>
  <h1>%s</h1>
  <p>%s</p>
</div></div>
<div class="wrap" style="padding-bottom:40px">
  <div class="pli-tabs" role="group" aria-label="%s">%s</div>
  <div class="plc-grid" id="plc">%s</div>
  %s
  <p class="pl-small">%s</p>
</div>
<script>
(function () {
  var tabs = document.querySelector(".pli-tabs"), cards = [].slice.call(document.querySelectorAll("#plc .plc"));
  function pick(c) {
    [].forEach.call(tabs.children, function (b) { b.setAttribute("aria-pressed", String(b.dataset.c === c)); });
    cards.forEach(function (a) { a.hidden = c !== "all" && a.dataset.cat !== c; });
  }
  tabs.addEventListener("click", function (e) { var b = e.target.closest("button"); if (!b) return; pick(b.dataset.c); history.replaceState(null, "", b.dataset.c === "all" ? location.pathname : "#" + b.dataset.c); });
  var h = location.hash.slice(1); if (h && tabs.querySelector('[data-c="' + h + '"]')) pick(h);
})();
</script>
</main>""" % (root, esc(u["home"]), esc(u["places"]), esc(ex(lang, "index_lede")), esc(u["places"]), tabs, grid, biz_cta(lang, img[:-4]), esc(u["note"]))


def schema(p, url, lang, site):
    d = {"@context": "https://schema.org", "@type": p["type"], "name": p["name"], "url": url, "telephone": p["phone"],
         "address": {"@type": "PostalAddress", "streetAddress": p["address"].split(",")[0], "addressLocality": p.get("locality", "Ialysos"), "postalCode": "85101", "addressCountry": "GR"},
         "sameAs": [x for x in (p.get("site"), p.get("instagram"), p.get("tiktok"), p.get("youtube"), p.get("facebook")) if x],
         "description": p["text"][lang][1], "image": ["%s/img/places/%s-%d.webp" % (site, p["slug"], i) for i in range(min(p["photos"], 4))]}
    if p.get("schema_hours"):
        d["openingHours"] = p["schema_hours"]
    if p.get("cuisine"):
        d["servesCuisine"] = p["cuisine"]
    return '<script type="application/ld+json">%s</script>' % json.dumps(d, ensure_ascii=False).replace("</", "<\\/")


def build_places(css, site, site_dir):
    site, urls = site.rstrip("/"), []
    langs = [l for l in UI if all(l in p["text"] for p in PLACES)]
    for p in PLACES + [None]:
        path = "places/" + (p["slug"] + "/" if p else "")
        alts = "".join('<link rel="alternate" hreflang="%s" href="%s/%s%s">\n' % (l, site, "" if l == "en" else l + "/", path) for l in langs)
        alts += '<link rel="alternate" hreflang="x-default" href="%s/%s">\n' % (site, path)
        for lang in langs:
            url = "%s/%s%s" % (site, "" if lang == "en" else lang + "/", path)
            deep = 2 if p else 1                      # folders below the language root
            root = "../" * deep
            img = "../" * (deep + (0 if lang == "en" else 1)) + "img/"
            if p:
                title = "%s – %s | Rhodes Travellers" % (p["name"], p["text"][lang][0])
                desc = p["text"][lang][1][:155]
                head = alts + schema(p, url, lang, site) + '<meta property="og:image" content="%s/img/places/%s-0.jpg">\n' % (site, p["slug"])
                main = body(p, lang, root, img, "../") + JS
            else:
                title = "%s | Rhodes Travellers" % UI[lang]["places"]
                desc = ex(lang, "index_lede")[:155]
                head = alts + '<meta property="og:image" content="%s/img/places/%s-0.jpg">\n' % (site, PLACES[0]["slug"])
                main = index_body(lang, root, img)
            if lang == "en":
                page = RA.page_shell(css + CSS, title, desc, url, head, main, "../" * deep)
            else:
                page = RA.page_shell_loc(lang, css + CSS, title, desc, url, head, main)
                if not p:   # the shell assumes three folders; the index is two deep
                    page = page.replace('"../../../', '"../../')
            out = os.path.join(site_dir, *(([] if lang == "en" else [lang]) + path.strip("/").split("/")))
            os.makedirs(out, exist_ok=True)
            with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
                f.write(page)
            urls.append(url)
    return urls
