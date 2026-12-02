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
        "slug": "el-greco", "name": "El Greco", "area": "ixia", "type": "Restaurant", "cuisine": "Greek", "kind": "restaurant", "cat": "food",
        "hl": ["greek_food", "dancing", "family", "veg_gf", "every_day", "local", "near_airport"],
        "address": "Ialisou 477, Ialysos 851 01, Rhodes, Greece", "phone": "+30 2241 092867",
        "hours": "11:00-23:30", "schema_hours": "Mo-Su 11:00-23:30",
        "site": "https://el-greco-f2b33256.base44.app/", "photos": 8,
        "tiktok": "https://www.tiktok.com/@el.greco.ixia.rho", "facebook": "https://www.facebook.com/profile.php?id=100057520865951",
        "videos": ["tt:7670874007356378390", "tt:7668822919786646806", "tt:7665837371073629463", "tt:7683523578955844886", "tt:7663869720050830614", "tt:7639992228634479894", "tt:7527777637960387862", "tt:7675439184441740546"], "pair": ["d1", "d2"], "gallery": ["d1", 0, "d2", 1, 2, 3, 4, 5, 6, 7],
        "text": {
            "en": ("A Greek restaurant in Ixia", "El Greco is a Greek restaurant on Ialisou Street in Ixia, on the north-west coast a short drive from Rhodes Town and the airport. The kitchen cooks traditional Greek dishes from family recipes, with fresh local ingredients. It is a family-run restaurant, with vegetarian, vegan and gluten-free options.", "Open every day from 11:00 to 23:30, so it works for a late breakfast, a long lunch or dinner. There is Greek music and dancing, and guests join in the traditional plate smashing."),
            "he": ("מסעדה יוונית באיקסיה", "El Greco היא מסעדה יוונית ברחוב איאליסו באיקסיה, בחוף הצפון-מערבי, נסיעה קצרה מהעיר רודוס ומשדה התעופה. המטבח מבשל מנות יווניות מסורתיות לפי מתכונים משפחתיים, עם חומרי גלם מקומיים טריים. זו מסעדה משפחתית, עם אפשרויות צמחוניות, טבעוניות וללא גלוטן.", "פתוחה כל יום מ-11:00 עד 23:30, כך שהיא מתאימה לארוחת בוקר מאוחרת, לצהריים ארוכים או לארוחת ערב. יש מוזיקה יוונית וריקודים, והאורחים מצטרפים לשבירת הצלחות המסורתית."),
            "de": ("Griechisches Restaurant in Ixia", "El Greco ist ein griechisches Restaurant in der Ialisou-Straße in Ixia, an der Nordwestküste, nur eine kurze Fahrt von Rhodos-Stadt und dem Flughafen entfernt. Die Küche kocht traditionelle griechische Gerichte nach Familienrezepten, mit frischen Zutaten aus der Region. Das Restaurant ist familiengeführt und bietet vegetarische, vegane und glutenfreie Optionen.", "Täglich von 11:00 bis 23:30 Uhr geöffnet – für ein spätes Frühstück, ein langes Mittagessen oder das Abendessen. Es gibt griechische Musik und Tanz, und die Gäste machen beim traditionellen Tellerzerschlagen mit."),
        },
    },
    {
        "slug": "rock-island", "name": "Rock Island", "area": "ixia", "type": "BarOrPub", "kind": "bar", "cat": "night",
        "hl": ["live_band", "free_entry", "requests", "cocktails"],
        "address": "Leof. Iraklidon 80, Ialysos 851 01, Rhodes, Greece", "phone": "+30 693 9134061", "phone2": "+30 694 633 6700",
        "email": "rockislandrhodes@gmail.com", "hours": "18:00-01:30", "schema_hours": "Mo-Su 18:00-01:30",
        "site": "https://rock-island-e5afb895.base44.app/", "photos": 9,
        "instagram": "https://www.instagram.com/_rock___island/", "facebook": "https://www.facebook.com/profile.php?id=61575164305881",
        "youtube": "https://www.youtube.com/@RockIslandRhodes",
        "videos": ["fb:3933071193656265", "fb:1034060845985812", "fb:1665434497871860", "fb:2453918485088408", "fb:1911933273098151", "fb:1532894654995979", "fb:949432398118231"],
        "yt_videos": ["yt:v47vz3Sh0_s", "yt:gCjdA-zHFzg", "yt:cbAXBNcP46Q", "yt:SMSy5PDGs7g"],
        "gallery": [1, "k-band", "v-live", "v-crowd", "k-front", "k-stage", 0, 2, 3, "k-guitar", 4, 5, 6, 7, 8],
        "text": {
            "en": ("Live rock bar in Ixia", "Rock Island is a rock bar on Iraklidon Avenue, the main road through Ixia. A live band plays every night, from 60s and 70s classics to modern rock, and you can ask for your favourite songs. Entry is free and the drinks are cold.", "Open every evening from 18:00 to 01:30. To get a table, call ahead."),
            "he": ("בר רוק עם הופעות חיות באיקסיה", "Rock Island הוא בר רוק בשדרות איראקלידון, הכביש הראשי של איקסיה. להקה חיה מנגנת כל ערב, מקלאסיקות של שנות ה-60 וה-70 ועד רוק עכשווי, ואפשר לבקש את השירים האהובים עליכם. הכניסה חופשית והמשקאות קרים.", "פתוח כל ערב מ-18:00 עד 01:30. כדי לקבל שולחן, התקשרו מראש."),
            "de": ("Rockbar mit Livemusik in Ixia", "Rock Island ist eine Rockbar an der Iraklidon-Allee, der Hauptstraße durch Ixia. Jeden Abend spielt eine Liveband – von Klassikern der 60er und 70er bis zu modernem Rock – und du kannst dir deine Lieblingssongs wünschen. Der Eintritt ist frei, die Getränke sind kalt.", "Jeden Abend von 18:00 bis 01:30 Uhr geöffnet. Für einen Tisch ruf vorher an."),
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
        "slug": "da-romeo", "name": "Da Romeo", "area": "ixia", "type": "Restaurant", "cuisine": ["Greek", "Italian", "Mexican"], "kind": "multi", "cat": "food",
        "hl": ["multi_cuisine", "vegan", "all_day", "wheelchair", "cards"],
        "address": "Leof. Iraklidon 185, Ialysos 851 01, Rhodes, Greece", "phone": "+30 2241 093344",
        "hours": "10:00-00:30", "schema_hours": "Mo-Su 10:00-00:30",
        "site": "https://da-romeo-673de1f8.base44.app/", "instagram": "https://www.instagram.com/da_romeo_ixia_rhodes/", "facebook": "https://www.facebook.com/daromeo.rhodes/", "gallery": [1, 0, 2, 3, 4], "photos": 5,
        "videos": ["ig:DbjFI6lsOZ5", "ig:DZc6iPSsCqf", "ig:DZaOaNqs6py", "ig:DZaLO-bsr50"],
        "text": {
            "en": ("Greek, Italian and Mexican restaurant in Ixia", "Da Romeo is a restaurant on Iraklidon Avenue in Ixia, on the west coast, with Greek, Italian and Mexican dishes on one à la carte menu, plus grills and Mediterranean plates. There are vegan and gluten-free options and a full bar.", "Open every day from 10:00 to 00:30, from breakfast and brunch to dinner and late-night food. The restaurant is wheelchair accessible and takes credit cards."),
            "he": ("מסעדה יוונית, איטלקית ומקסיקנית באיקסיה", "Da Romeo היא מסעדה בשדרות איראקלידון באיקסיה, בחוף המערבי, עם מנות יווניות, איטלקיות ומקסיקניות בתפריט אחד, וגם גריל ומנות ים-תיכוניות. יש אפשרויות טבעוניות וללא גלוטן ובר מלא.", "פתוחה כל יום מ-10:00 עד 00:30, מארוחת בוקר ובראנץ' ועד ארוחת ערב ואוכל לשעות הלילה. המסעדה נגישה לכיסאות גלגלים ומקבלת כרטיסי אשראי."),
            "de": ("Griechisch, italienisch und mexikanisch in Ixia", "Da Romeo ist ein Restaurant an der Iraklidon-Allee in Ixia, an der Westküste, mit griechischen, italienischen und mexikanischen Gerichten auf einer Karte, dazu Grill- und Mittelmeerküche. Es gibt vegane und glutenfreie Optionen und eine volle Bar.", "Täglich von 10:00 bis 00:30 Uhr geöffnet – vom Frühstück und Brunch bis zum Abendessen und späten Snack. Das Restaurant ist rollstuhlgerecht und nimmt Kreditkarten."),
        },
    },
    {
        "slug": "golden-fish", "name": "Golden Fish", "area": "ixia", "type": "Restaurant", "cuisine": ["Chinese", "Sushi"], "kind": "asian", "cat": "food",
        "hl": ["chinese", "sushi", "cocktails", "late"],
        "address": "Ixia, Rhodes, Greece", "locality": "Ixia", "phone": "+30 2241 092878",
        "hours": "17:00-01:00", "schema_hours": "Mo-Su 17:00-01:00",
        "maps_url": "https://www.google.com/maps/place/Golden+Fish/@36.4185257,28.1787269,17z/data=!3m1!4b1!4m5!3m4!1s0x149563b84ea1da93:0xa11332534c8fc316!8m2!3d36.4186346!4d28.1808964",
        "site": "https://golden-fish-9194ed50.base44.app/", "instagram": "https://www.instagram.com/golden_fish_rodos/", "facebook": "https://www.facebook.com/Goldenfishixiarodos", "photos": 10, "gallery": [3, 1, 6, 2, 9, 0, 4, 5, 7, 8],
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
PLATFORM = {"tt": "TikTok", "yt": "YouTube", "ig": "Instagram", "fb": "Facebook"}
BACK = {"en": "Back", "he": "חזרה", "de": "Zurück", "fr": "Retour", "it": "Indietro", "es": "Volver", "nl": "Terug", "sv": "Tillbaka",
        "no": "Tilbake", "da": "Tilbage", "fi": "Takaisin", "pl": "Wróć", "cs": "Zpět", "hu": "Vissza", "el": "Πίσω"}

CSS = """
  /* ---- business page as a magazine article; --p-acc = the business's own accent colour ---- */
  .pl { --paper: #FBF9F5; --pink: #1E2630; --pmuted: #6A7280; --pline: #E6E1D8; --p-acc: #1565D8; --p-acc-ink: #fff; background: var(--paper); color: var(--pink); }
  .mg-top { max-width: 1200px; margin: 0 auto; padding: 18px 20px 0; display: flex; align-items: center; gap: 14px; flex-wrap: wrap; font-size: 14px; color: var(--pmuted); }
  .pl-back { display: inline-flex; align-items: center; gap: 6px; padding: 7px 14px; border-radius: 999px; border: 1px solid var(--pline); background: #fff; color: var(--pink); font-weight: 700; text-decoration: none; }
  .pl-back:hover { border-color: var(--p-acc); }
  .mg-top .crumbs a { color: var(--pmuted); }
  .mg-head { max-width: 820px; margin: 0 auto; padding: clamp(30px, 5vw, 56px) 20px 28px; text-align: center; }
  .mg-kicker { display: inline-flex; align-items: center; gap: 10px; flex-wrap: wrap; justify-content: center; font-size: 13.5px; font-weight: 700; letter-spacing: .04em; color: var(--p-acc); margin-bottom: 16px; }
  .pl-tag { display: inline-block; background: var(--aegean, #0E2A47); color: #fff; font-size: 9px; font-weight: 700; letter-spacing: .03em; line-height: 1.5; border-radius: 999px; padding: 1px 6px; }
  .mg-head h1 { font-family: var(--display); font-weight: 400; font-size: clamp(46px, 8vw, 92px); line-height: 1; margin: 0 0 16px; color: var(--pink); }
  .pl.caps .mg-head h1 { text-transform: uppercase; letter-spacing: .01em; }
  .mg-stand { font-family: var(--display); font-size: clamp(21px, 2.4vw, 27px); line-height: 1.35; color: #3A4350; margin: 0 auto 22px; max-width: 34ch; }
  .mg-meta { display: flex; align-items: center; justify-content: center; gap: 12px; flex-wrap: wrap; font-size: 15px; color: var(--pmuted); }
  .mg-meta img { width: 44px; height: 44px; border-radius: 50%; object-fit: cover; border: 1px solid var(--pline); background: #fff; }
  .mg-meta span + span::before { content: "·"; margin-inline-end: 12px; }
  .mg-lead { max-width: 1200px; margin: 0 auto; padding: 0 20px; }
  .mg-lead img, .mg-wide img, .mg-pair img { width: 100%; display: block; object-fit: cover; border-radius: 6px; }
  .mg-lead img { aspect-ratio: 16 / 9; }
  figure { margin: 0; }
  figcaption { font-size: 13.5px; color: var(--pmuted); margin-top: 10px; }
  .mg-lead figcaption { text-align: center; }
  .mg-body { max-width: 690px; margin: 0 auto; padding: clamp(36px, 5vw, 56px) 20px 0; }
  .mg-body p { font-size: 19px; line-height: 1.8; margin: 0 0 24px; }
  .mg-body p.first::first-letter { float: inline-start; font-family: var(--display); font-size: 74px; line-height: .82; padding: 6px 12px 0 0; color: var(--p-acc); }
  [dir="rtl"] .mg-body p.first::first-letter { padding: 6px 0 0 12px; }
  .mg-quote { max-width: 760px; margin: 18px auto 40px; padding: 26px 20px; text-align: center; border-top: 2px solid var(--p-acc); border-bottom: 2px solid var(--p-acc); }
  .mg-quote b { display: block; font-size: 13px; font-weight: 800; letter-spacing: .06em; color: var(--p-acc); margin-bottom: 10px; }
  .mg-quote p { font-family: var(--display); font-size: clamp(22px, 2.6vw, 30px); line-height: 1.4; margin: 0; color: var(--pink); }
  .mg-pair { max-width: 1040px; margin: 8px auto 40px; padding: 0 20px; display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
  .mg-pair img { aspect-ratio: 4 / 5; }
  .mg-wide { max-width: 1200px; margin: 16px auto 0; padding: 0 20px; }
  .mg-wide img { aspect-ratio: 21 / 9; }
  .pl-sec { max-width: 1040px; margin: 0 auto; padding: clamp(48px, 6vw, 72px) 20px 0; scroll-margin-top: 70px; }
  .pl-sec h2, .pl-more h2 { font-family: var(--display); font-weight: 400; font-size: clamp(30px, 3.6vw, 40px); margin: 0 0 20px; color: var(--pink); }
  /* gallery */
  .pl-gal { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 10px; }
  .pl-gal button { padding: 0; border: 0; border-radius: 6px; overflow: hidden; cursor: zoom-in; background: var(--pline); aspect-ratio: 1 / 1; }
  .pl-gal img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .4s ease; }
  .pl-gal button:hover img { transform: scale(1.04); }
  .pl-gal button:focus-visible { outline: 3px solid var(--p-acc); outline-offset: 3px; }
  /* videos */
  .pl-vids { display: grid; grid-auto-flow: column; grid-auto-columns: clamp(210px, 23vw, 250px); gap: 12px; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: 8px; }
  .pl-vids.wide { grid-auto-columns: clamp(300px, 46vw, 520px); }
  .pl-vids > * { scroll-snap-align: start; }
  .pl-vid, .pl-vframe { width: 100%; aspect-ratio: 9 / 16; border-radius: 8px; border: 0; }
  .pl-vids.wide .pl-vid, .pl-vids.wide .pl-vframe { aspect-ratio: 16 / 9; }
  .pl-vid { position: relative; cursor: pointer; background: #111 center / cover no-repeat; overflow: hidden; }
  .pl-vid::before { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0) 50%, rgba(0,0,0,.6)); }
  .pl-vid span { position: relative; display: grid; place-items: center; width: 58px; height: 58px; margin: auto; border-radius: 50%; background: var(--p-acc); color: var(--p-acc-ink); font-size: 20px; box-shadow: 0 8px 24px rgba(0,0,0,.3); }
  .pl-vid small { position: absolute; inset-inline-start: 12px; bottom: 10px; color: #fff; font-weight: 700; font-size: 13px; }
  .pl-vid:focus-visible { outline: 3px solid var(--p-acc); outline-offset: 3px; }
  .pl-vframe { background: #000; }
  .pl-vframe.ig { aspect-ratio: auto; height: 600px; background: #fff; }
  .pl-arrows { display: flex; gap: 8px; margin: 14px 0 0; }
  .pl-arrows button { width: 42px; height: 42px; border-radius: 50%; border: 1px solid var(--pline); background: #fff; color: var(--pink); font-size: 20px; cursor: pointer; }
  .pl-small { font-size: 13.5px; color: var(--pmuted); margin: 12px 0 0; }
  /* good to know */
  .mg-info { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 0; background: #fff; border: 1px solid var(--pline); border-top: 4px solid var(--p-acc); border-radius: 8px; overflow: hidden; }
  .mg-facts { padding: 26px; display: grid; gap: 16px; align-content: start; }
  .mg-facts b { display: block; font-size: 12.5px; font-weight: 800; letter-spacing: .05em; color: var(--pmuted); margin-bottom: 3px; }
  .mg-facts span, .mg-facts a { font-size: 17px; color: var(--pink); text-decoration: none; }
  .mg-facts a:hover { color: var(--p-acc); }
  .pl-follow { display: flex; flex-wrap: wrap; gap: 6px; }
  .pl-follow a { font-size: 14px; font-weight: 700; border: 1px solid var(--pline); border-radius: 999px; padding: 5px 12px; }
  .pl-btns { display: flex; flex-wrap: wrap; gap: 10px; }
  .pl-btn { display: inline-flex; align-items: center; justify-content: center; gap: 8px; min-height: 46px; padding: 0 22px; border-radius: 999px; font: 700 15.5px var(--text); text-decoration: none; cursor: pointer; border: 0; }
  .pl-btn-acc { background: var(--p-acc); color: var(--p-acc-ink); }
  .pl-btn-acc:hover { filter: brightness(1.07); }
  .pl-btn-line { background: #fff; color: var(--pink); border: 1.5px solid var(--pline); }
  .pl-btn-line:hover { border-color: var(--p-acc); }
  .pl-loc { position: relative; min-height: 340px; display: grid; place-items: center; background-color: #F2EFE9; background-image: linear-gradient(var(--pline) 1px, transparent 1px), linear-gradient(90deg, var(--pline) 1px, transparent 1px); background-size: 32px 32px; }
  .pl-loc iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
  /* bottom */
  .pl-more { max-width: 1040px; margin: 0 auto; padding: clamp(48px, 6vw, 72px) 20px 0; }
  .pl-biz { max-width: 1000px; margin: 48px auto 0; display: flex; align-items: center; justify-content: space-between; gap: 16px 24px; flex-wrap: wrap; padding: 22px 26px; border-radius: 12px; background: var(--sea-tint); box-shadow: inset 0 0 0 1px var(--line); color: var(--ink); }
  .pl-biz b { display: block; font: 700 20px var(--display); color: var(--aegean); }
  .pl-biz span { color: var(--ink); font-size: 15.5px; }
  .wrap .pl-biz { margin-left: 0; margin-right: 0; }
  main > .pl-biz { margin-left: 20px; margin-right: 20px; }
  @media (min-width: 1040px) { main > .pl-biz { margin-left: auto; margin-right: auto; } }
  .pl-note { max-width: 1040px; margin: 18px auto 0; padding: 0 20px 90px; font-size: 13px; color: var(--pmuted, var(--muted)); }
  .pl .pl-call, .pl .pl-dock .pl-call, .gf .gf-btn.pl-call { background: #16A34A !important; border-color: #16A34A !important; color: #fff !important; }
  .pl .pl-call:hover, .gf .gf-btn.pl-call:hover { background: #128A3E !important; border-color: #128A3E !important; color: #fff !important; }
  .gf-btn .pl-pin { width: 16px; height: 16px; }
  .pl-pin { width: 18px; height: 18px; flex-shrink: 0; vertical-align: -3px; }
  .pl-dock { display: none; }
  /* ---- Golden Fish: same look as the restaurant's own site ---- */
  .gf { --gold: #FBBF24; --gold-d: #D9A21B; --p-acc: #FBBF24; --p-acc-ink: #0A0A0A; background: #000; color: #fff; font-family: "Inter", var(--text); font-weight: 300; }
  [dir="rtl"] .gf-k, [dir="rtl"] .gf-btn, [dir="rtl"] .gf-side small, [dir="rtl"] .gf-soc a { letter-spacing: .04em; }
  .gf em { font-family: "Playfair Display", Georgia, serif; font-style: italic; font-weight: 400; color: var(--gold); }
  .gf-k { font-size: 12.5px; font-weight: 400; letter-spacing: .28em; text-transform: uppercase; color: var(--gold); margin: 0 0 18px; }
  .gf-hero { position: relative; min-height: min(100vh, 860px); display: flex; align-items: center; overflow: hidden; isolation: isolate; }
  .gf-hero > img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: -2; }
  .gf-hero::before { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(90deg, rgba(0,0,0,.78), rgba(0,0,0,.35) 60%, rgba(0,0,0,.55)), linear-gradient(180deg, rgba(0,0,0,0) 60%, #000); }
  [dir="rtl"] .gf-hero::before { background: linear-gradient(270deg, rgba(0,0,0,.78), rgba(0,0,0,.35) 60%, rgba(0,0,0,.55)), linear-gradient(180deg, rgba(0,0,0,0) 60%, #000); }
  .gf-in { width: 100%; max-width: 1240px; margin: 0 auto; padding: 0 24px; }
  .gf-hero .gf-in { display: grid; grid-template-columns: minmax(0, 1fr) auto; align-items: center; gap: 40px; padding-top: 70px; padding-bottom: 70px; }
  .gf-top { position: absolute; top: 18px; inset-inline: 0; }
  .gf-top .gf-in { display: flex; align-items: center; gap: 12px; }
  .gf-back { display: inline-flex; align-items: center; gap: 6px; padding: 7px 14px; border-radius: 999px; border: 1px solid rgba(251,191,36,.45); color: var(--gold); font-weight: 400; font-size: 14px; text-decoration: none; letter-spacing: .04em; }
  .gf-back:hover { background: rgba(251,191,36,.1); }
  .gf-brand { display: inline-flex; align-items: center; gap: 10px; margin-inline-start: auto; }
  .gf-brand img { width: 44px; height: 44px; border-radius: 50%; object-fit: cover; border: 1px solid rgba(251,191,36,.5); }
  .gf-brand .pl-tag { background: rgba(251,191,36,.15); color: var(--gold); border: 1px solid rgba(251,191,36,.4); }
  .gf h1 { font-weight: 300; font-size: clamp(64px, 10vw, 128px); line-height: .95; letter-spacing: -.01em; margin: 0 0 26px; text-transform: uppercase; }
  .gf h1 em { display: block; text-transform: uppercase; }
  .gf-lede { font-size: clamp(18px, 1.7vw, 21px); line-height: 1.6; color: rgba(255,255,255,.75); max-width: 34ch; margin: 0 0 34px; }
  .gf-btns { display: flex; flex-wrap: wrap; gap: 12px; }
  .gf-btn { display: inline-flex; align-items: center; gap: 8px; padding: 14px 28px; border-radius: 999px; border: 1px solid var(--gold); color: var(--gold); text-decoration: none; font-size: 14px; font-weight: 400; letter-spacing: .18em; text-transform: uppercase; background: transparent; cursor: pointer; font-family: inherit; }
  .gf-btn:hover { background: var(--gold); color: #0A0A0A; }
  .gf-btn.solid { background: var(--gold); color: #0A0A0A; }
  .gf-btn.solid:hover { background: #fff; border-color: #fff; }
  .gf-side { border-inline-start: 1px solid rgba(255,255,255,.15); padding-inline-start: 26px; }
  .gf-side small { display: block; font-size: 11.5px; letter-spacing: .28em; text-transform: uppercase; color: rgba(255,255,255,.5); margin-bottom: 14px; }
  .gf-side a { display: flex; align-items: center; gap: 12px; color: #fff; text-decoration: none; font-size: 17px; padding: 8px 0; }
  .gf-side a::before { content: ""; width: 22px; height: 1px; background: var(--gold); transition: width .3s ease; }
  .gf-side a:hover::before { width: 40px; }
  .gf-sec { padding: clamp(70px, 10vw, 120px) 0; background: #0A0A0A; scroll-margin-top: 60px; }
  .gf-sec.black { background: #000; }
  .gf-h { text-align: center; margin-bottom: clamp(40px, 5vw, 64px); }
  .gf-h h2 { font-weight: 300; font-size: clamp(36px, 4.6vw, 52px); line-height: 1.1; margin: 0; }
  .gf-cards { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 26px; }
  .gf-card { background: #111; border: 1px solid rgba(255,255,255,.08); border-radius: 18px; overflow: hidden; transition: transform .35s ease, border-color .35s ease; }
  .gf-card:hover { transform: translateY(-6px); border-color: rgba(251,191,36,.4); }
  .gf-card { scroll-margin-top: 110px; }
  .gf-card:target { border-color: var(--gold); box-shadow: 0 0 0 2px var(--gold), 0 20px 50px rgba(251,191,36,.18); animation: gfPulse 1.6s ease 1; }
  @keyframes gfPulse { 0% { transform: scale(1); } 30% { transform: scale(1.03); } 100% { transform: scale(1); } }
  @media (prefers-reduced-motion: reduce) { .gf-card:target { animation: none; } }
  .gf-card img { width: 100%; aspect-ratio: 4 / 3; object-fit: cover; display: block; }
  .gf-card div { padding: 26px 26px 30px; }
  .gf-card h3 { font-weight: 300; font-size: 25px; margin: 0 0 12px; color: #fff; }
  .gf-card p { font-size: 15.5px; line-height: 1.7; color: rgba(255,255,255,.62); margin: 0; }
  .gf-band { position: relative; min-height: 640px; display: flex; align-items: center; overflow: hidden; isolation: isolate; }
  .gf-band > img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; z-index: -2; }
  .gf-band::before { content: ""; position: absolute; inset: 0; z-index: -1; background: linear-gradient(90deg, rgba(0,0,0,.85), rgba(0,0,0,.45)); }
  [dir="rtl"] .gf-band::before { background: linear-gradient(270deg, rgba(0,0,0,.85), rgba(0,0,0,.45)); }
  .gf-band h2 { font-weight: 300; font-size: clamp(48px, 7vw, 92px); line-height: 1; margin: 0 0 26px; }
  .gf-band h2 em { display: block; }
  .gf-band p { font-size: 18px; line-height: 1.75; color: rgba(255,255,255,.78); max-width: 52ch; margin: 0 0 16px; }
  .gf .pl-gal { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px; }
  .gf .pl-gal button { padding: 0; border: 0; border-radius: 14px; overflow: hidden; cursor: zoom-in; aspect-ratio: 4 / 3; background: #111; }
  .gf .pl-gal img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .6s ease; }
  .gf .pl-gal button:hover img { transform: scale(1.06); }
  .gf-visit { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 48px; align-items: center; }
  .gf .pl-loc { position: relative; border-radius: 18px; overflow: hidden; min-height: 380px; display: grid; place-items: center; background: #151515 center / cover no-repeat; border: 1px solid rgba(255,255,255,.08); }
  .gf .pl-loc::before { content: ""; position: absolute; inset: 0; background: rgba(0,0,0,.55); }
  .gf .pl-loc > button { position: relative; z-index: 1; }
  .gf .pl-loc iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; z-index: 2; }
  .gf-rows { display: grid; gap: 30px; }
  .gf-row { display: flex; gap: 18px; align-items: flex-start; }
  .gf-row i { flex-shrink: 0; display: grid; place-items: center; width: 50px; height: 50px; border-radius: 50%; background: rgba(251,191,36,.1); color: var(--gold); }
  .gf-row svg { width: 22px; height: 22px; }
  .gf-row h3 { font-weight: 400; font-size: 19px; margin: 0 0 6px; }
  .gf-row p, .gf-row a { margin: 0; font-size: 16px; color: rgba(255,255,255,.62); text-decoration: none; }
  .gf-row a.gold { color: var(--gold); font-size: 14.5px; display: inline-block; margin-top: 6px; }
  .gf-soc { display: flex; gap: 10px; padding-inline-start: 68px; }
  .gf-soc a { font-size: 13px; letter-spacing: .12em; text-transform: uppercase; color: var(--gold); border: 1px solid rgba(251,191,36,.35); border-radius: 999px; padding: 7px 14px; text-decoration: none; }
  .gf-foot { background: #0A0A0A; color: #fff; padding: 56px 0 90px; border-top: 1px solid rgba(255,255,255,.06); }
  .gf-foot .pl-more { padding-top: 0; max-width: 1240px; }
  .gf-foot .pl-more h2 { color: #fff; font-family: "Inter", var(--text); font-weight: 300; }
  .gf-foot .plc, .gf-foot .plc-b b { color: #fff; }
  .gf-foot .plc-kind, .gf-foot .plc-meta { color: rgba(255,255,255,.55); border-color: rgba(255,255,255,.1); }
  .gf-foot .plc-hl { color: rgba(255,255,255,.75); }
  .gf-foot .plc-meta i { color: var(--gold); }
  .gf-foot .pl-note { color: rgba(255,255,255,.45); }
  .gf .pl-small { color: rgba(255,255,255,.45); font-size: 13px; margin-top: 14px; }
  .gf .pl-sec { max-width: 1240px; margin: 0 auto; padding: clamp(70px, 10vw, 110px) 24px 0; background: #0A0A0A; }
  .gf #videos { max-width: none; padding-left: max(24px, calc((100% - 1192px) / 2)); padding-right: max(24px, calc((100% - 1192px) / 2)); padding-bottom: clamp(70px, 10vw, 110px); }
  .gf .pl-sec h2 { font-family: "Inter", var(--text); font-weight: 300; font-size: clamp(36px, 4.6vw, 52px); color: #fff; text-align: center; margin: 0 0 40px; }
  .gf .pl-vids { justify-content: safe center; }
  .gf .pl-vid span { background: var(--gold); color: #0A0A0A; }
  .gf .pl-arrows { justify-content: center; } .gf .pl-arrows button { background: #111; color: #fff; border-color: rgba(255,255,255,.2); }
  @media (max-width: 900px) {
    .gf-hero .gf-in { grid-template-columns: 1fr; text-align: center; justify-items: center; padding-top: 96px; }
    .gf-lede { margin-inline: auto; }
    .gf-btns { justify-content: center; }
    .gf-side { display: none; }
    .gf-cards, .gf-visit { grid-template-columns: 1fr; }
    .gf .pl-gal { grid-template-columns: 1fr 1fr; gap: 10px; }
    .gf-band { min-height: 520px; }
    .gf-soc { padding-inline-start: 0; }
    .gf .pl-dock .btn-bloom { background: var(--gold); color: #0A0A0A; border-color: var(--gold); }
  }
  /* desktop mosaic (carousel on phones) */
  .pl-mosaic { display: grid; grid-template-columns: 2fr 1fr 1fr; grid-template-rows: 1fr 1fr; gap: 8px; height: clamp(380px, 38vw, 520px); border-radius: 14px; overflow: hidden; }
  .pl-mo-t { position: relative; padding: 0; border: 0; margin: 0; cursor: zoom-in; overflow: hidden; background: #111; }
  .pl-mo-t:first-child { grid-row: 1 / 3; }
  .pl-mo-t img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .6s ease, filter .3s ease; }
  .pl-mo-t:hover img { transform: scale(1.04); filter: brightness(1.05); }
  .pl-mo-t:focus-visible { outline: 3px solid var(--p-acc, #1565D8); outline-offset: -3px; }
  .pl-mo-more { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; gap: 10px; background: rgba(0,0,0,.5); color: #fff; font-size: 26px; font-weight: 600; }
  .pl-mo-more svg { width: 26px; height: 26px; }
  .pl-mo-4 { grid-template-columns: 2fr 1fr 1fr; } .pl-mo-4 .pl-mo-t:nth-child(4) { grid-column: 2 / 4; }
  .pl-mo-3 { grid-template-columns: 2fr 1fr; } .pl-mo-2 { grid-template-columns: 1fr 1fr; grid-template-rows: 1fr; } .pl-mo-2 .pl-mo-t:first-child { grid-row: auto; }
  .pl-carwrap { display: none; }
  @media (max-width: 860px) { .pl-mosaic { display: none; } .pl-carwrap { display: block; } }
  /* photo carousel */
  .pl-car { position: relative; border-radius: 14px; overflow: hidden; background: #0d0d0d; }
  .pl-car-track { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; scroll-behavior: smooth; }
  .pl-car-track::-webkit-scrollbar { display: none; }
  .pl-car-slide { position: relative; flex: 0 0 100%; aspect-ratio: 16 / 9; scroll-snap-align: center; border: 0; padding: 0; margin: 0; cursor: zoom-in; overflow: hidden; background: #0d0d0d; display: grid; place-items: center; }
  .pl-car-bg { position: absolute; inset: -30px; background: center / cover no-repeat; filter: blur(28px) brightness(.55); transform: scale(1.1); }
  .pl-car-slide img { position: relative; max-width: 100%; max-height: 100%; width: auto; height: 100%; object-fit: contain; display: block; }
  .pl-car-nav { position: absolute; top: 50%; transform: translateY(-50%); width: 50px; height: 50px; border-radius: 50%; border: 1px solid rgba(255,255,255,.35); background: rgba(0,0,0,.35); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); color: #fff; font-size: 26px; line-height: 1; cursor: pointer; display: grid; place-items: center; transition: background .2s ease; }
  .pl-car-nav:hover { background: rgba(0,0,0,.6); }
  .pl-car-prev { left: 16px; } .pl-car-next { right: 16px; }
  .pl-car-count { position: absolute; bottom: 14px; inset-inline-end: 16px; padding: 4px 12px; border-radius: 999px; background: rgba(0,0,0,.5); color: #fff; font-size: 13.5px; letter-spacing: .04em; }
  .pl-car-thumbs { display: flex; gap: 10px; margin-top: 12px; overflow-x: auto; padding: 4px 2px 6px; scrollbar-width: thin; }
  .pl-car-thumbs button { flex: 0 0 96px; height: 64px; padding: 0; border: 0; border-radius: 8px; overflow: hidden; cursor: pointer; opacity: .55; outline: 2px solid transparent; outline-offset: 2px; transition: opacity .2s ease, outline-color .2s ease; background: #222; }
  .pl-car-thumbs button:hover { opacity: .85; }
  .pl-car-thumbs button[aria-current="true"] { opacity: 1; outline-color: var(--p-acc, #1565D8); }
  .gf .pl-car-thumbs button[aria-current="true"] { outline-color: var(--gold); }
  .pl-car-thumbs img { width: 100%; height: 100%; object-fit: cover; display: block; }
  .pl-car-slide:focus-visible, .pl-car-nav:focus-visible, .pl-car-thumbs button:focus-visible { outline: 3px solid var(--p-acc, #1565D8); outline-offset: -3px; }
  @media (max-width: 860px) { .pl-car-slide { aspect-ratio: 4 / 3; } .pl-car-nav { width: 40px; height: 40px; font-size: 22px; } .pl-car-prev { left: 10px; } .pl-car-next { right: 10px; } .pl-car-thumbs button { flex-basis: 72px; height: 50px; } }
  @media (prefers-reduced-motion: reduce) { .pl-car-track { scroll-behavior: auto; } }
  /* ---- Rock Island: 90s rock club ---- */
  .rk { --brick: #B3141B; --fire: #FF6A13; --volt: #FFC21A; --ink: #0B0908; --paper: #EFE6D2; background: #0B0908; color: #F4EFE6; font-family: var(--text); overflow-x: clip; }
  .rk-hand { font-family: "Permanent Marker", cursive; }
  .rk-stencil { font-family: "Bebas Neue", Impact, "Arial Narrow", sans-serif; font-weight: 400; letter-spacing: .02em; }
  [dir="rtl"] .rk-stencil { font-family: "Bebas Neue", var(--text); font-weight: 800; }
  .rk-hero { position: relative; background: #000; }
  .rk-hero > img { display: block; width: 100%; height: min(56vw, 56svh); object-fit: cover; object-position: center 38%; }
  .rk-hero::after { content: ""; position: absolute; inset: auto 0 0 0; height: 45%; background: linear-gradient(180deg, rgba(11,9,8,0), #0B0908); pointer-events: none; }
  .rk-heroband { position: absolute; z-index: 1; inset-inline-end: max(20px, calc((100% - 1180px) / 2)); bottom: -150px; width: min(22%, 300px); margin: 0; background: #fff; padding: 10px 10px 46px; transform: rotate(4deg); box-shadow: 10px 12px 0 rgba(0,0,0,.65); }
  .rk-heroband img { width: 100%; aspect-ratio: 16 / 10; object-fit: cover; display: block; }
  .rk-heroband figcaption { position: absolute; bottom: 10px; inset-inline: 0; text-align: center; color: #1a1a1a; font-size: 22px; }
  .rk-heroband::before { content: ""; position: absolute; top: -12px; left: 40%; width: 90px; height: 24px; background: rgba(255,240,200,.75); transform: rotate(-5deg); }
  .rk-top { position: absolute; top: 16px; inset-inline: 16px; display: flex; justify-content: space-between; align-items: center; z-index: 2; }
  .rk-back { display: inline-flex; align-items: center; gap: 6px; padding: 8px 15px; background: #0B0908; color: #fff; border: 2px solid #fff; font: 700 14px var(--text); text-decoration: none; text-transform: uppercase; letter-spacing: .06em; box-shadow: 4px 4px 0 var(--brick); }
  .rk-back:hover { transform: translate(-1px, -1px); box-shadow: 5px 5px 0 var(--brick); }
  .rk-top .pl-tag { background: var(--volt); color: #0B0908; border-radius: 0; font-weight: 800; transform: rotate(-3deg); }
  .rk-intro { position: relative; z-index: 2; max-width: 1180px; margin: -64px auto 0; padding: 0 20px 26px; padding-inline-end: calc(min(22%, 300px) + 50px); }
  .rk-intro h1 { margin: 0; font-size: clamp(46px, min(6.4vw, 10svh), 100px); line-height: .9; color: #fff; text-shadow: 4px 4px 0 var(--brick), 8px 8px 0 #000; text-transform: uppercase; }
  .rk-scrawl { display: inline-block; margin: 8px 0 0; font-size: clamp(22px, min(2.8vw, 4.4svh), 36px); color: var(--volt); transform: rotate(-4deg); text-shadow: 2px 2px 0 #000; }
  .rk-sub { margin: 8px 0 16px; font-size: 18px; color: #D9D1C3; max-width: 52ch; }
  .rk-btns { display: flex; flex-wrap: wrap; gap: 14px; }
  .rk-btn { display: inline-flex; align-items: center; gap: 8px; padding: 13px 22px; border: 3px solid #fff; background: #0B0908; color: #fff; font: 400 22px "Bebas Neue", Impact, sans-serif; letter-spacing: .08em; text-decoration: none; box-shadow: 5px 5px 0 var(--fire); transition: transform .15s ease, box-shadow .15s ease; }
  .rk-btn:hover { transform: translate(-2px, -2px); box-shadow: 7px 7px 0 var(--fire); }
  .rk .rk-btn.pl-call { background: #16A34A !important; border-color: #fff !important; color: #fff !important; }
  /* ticker */
  .rk-tape { position: relative; background: var(--volt); color: #0B0908; border-block: 3px solid #0B0908; transform: rotate(-1.2deg); margin: 18px -20px; overflow: hidden; box-shadow: 0 8px 0 rgba(0,0,0,.5); }
  .rk-tape div { display: flex; width: max-content; animation: rkTicker 30s linear infinite; }
  .rk-tape span { font: 400 30px "Bebas Neue", Impact, sans-serif; letter-spacing: .08em; padding: 8px 0; white-space: nowrap; }
  .rk-tape span::after { content: "★"; margin: 0 22px; color: var(--brick); }
  @keyframes rkTicker { from { transform: translateX(0); } to { transform: translateX(-50%); } }
  [dir="rtl"] .rk-tape div { animation-name: rkTickerR; } @keyframes rkTickerR { from { transform: translateX(0); } to { transform: translateX(50%); } }
  /* gig poster */
  .rk-sec { max-width: 1180px; margin: 0 auto; padding: clamp(56px, 8vw, 96px) 20px; scroll-margin-top: 70px; }
  .rk-h { margin: 0 0 28px; font-size: clamp(44px, 6vw, 76px); line-height: .9; color: #fff; text-transform: uppercase; }
  .rk-h .rk-hand { font-size: .5em; line-height: 1.2; color: var(--fire); display: block; width: max-content; text-transform: none; transform: rotate(-2deg); margin-bottom: 14px; }
  .rk-gig { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(28px, 5vw, 60px); align-items: center; }
  .rk-poster { position: relative; background: var(--paper); color: #0B0908; padding: 34px 30px 30px; transform: rotate(-2deg); box-shadow: 10px 12px 0 rgba(0,0,0,.6); background-image: radial-gradient(rgba(0,0,0,.06) 1px, transparent 1px); background-size: 4px 4px; }
  .rk-poster::before, .rk-poster::after { content: ""; position: absolute; top: -12px; width: 90px; height: 26px; background: rgba(255,240,200,.7); }
  .rk-poster::before { inset-inline-start: 20px; transform: rotate(-8deg); } .rk-poster::after { inset-inline-end: 20px; transform: rotate(7deg); }
  .rk-poster small { display: block; font: 400 20px "Bebas Neue", Impact, sans-serif; letter-spacing: .2em; color: var(--brick); }
  .rk-poster b { display: block; font: 400 clamp(60px, 8vw, 104px) / .85 "Bebas Neue", Impact, sans-serif; color: #0B0908; }
  .rk-poster b em { font-style: normal; color: var(--brick); }
  .rk-poster ul { list-style: none; margin: 18px 0 0; padding: 0; display: grid; gap: 6px; }
  .rk-poster li { font-size: 19px; font-weight: 700; border-top: 2px dashed rgba(0,0,0,.35); padding-top: 8px; }
  .rk-poster li bdi { font: 400 26px "Bebas Neue", Impact, sans-serif; letter-spacing: .05em; }
  .rk-stamp { position: absolute; inset-inline-end: 18px; bottom: 22px; font: 400 26px "Permanent Marker", cursive; color: var(--brick); border: 3px solid var(--brick); padding: 4px 12px; transform: rotate(-12deg); opacity: .9; }
  .rk-photo { position: relative; transform: rotate(2.5deg); }
  .rk-photo img { width: 100%; aspect-ratio: 4 / 3; object-fit: cover; display: block; border: 10px solid #fff; border-bottom-width: 54px; box-shadow: 10px 12px 0 rgba(0,0,0,.6); }
  .rk-photo figcaption { position: absolute; bottom: 12px; inset-inline: 0; text-align: center; color: #1a1a1a; font-size: 22px; }
  /* about + polaroids */
  .rk-about { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, .9fr); gap: clamp(28px, 5vw, 60px); align-items: start; }
  .rk-about p { font-size: 18.5px; line-height: 1.75; color: #E6DED0; margin: 0 0 18px; }
  .rk-tags { display: flex; flex-wrap: wrap; gap: 10px; margin: 10px 0 0; padding: 0; list-style: none; }
  .rk-tags li { font: 400 22px "Bebas Neue", Impact, sans-serif; letter-spacing: .06em; padding: 6px 14px; border: 2px solid var(--fire); color: var(--fire); transform: rotate(-1deg); }
  .rk-tags li:nth-child(even) { border-color: var(--volt); color: var(--volt); transform: rotate(1.5deg); }
  .rk-pols { position: relative; min-height: 460px; }
  .rk-pol { position: absolute; width: 62%; background: #fff; padding: 10px 10px 44px; box-shadow: 8px 10px 0 rgba(0,0,0,.6); }
  .rk-pol img { width: 100%; aspect-ratio: 1; object-fit: cover; object-position: 50% 30%; display: block; }
  .rk-pol span { position: absolute; bottom: 10px; inset-inline: 0; text-align: center; color: #222; font: 400 20px "Permanent Marker", cursive; }
  .rk-pol::before { content: ""; position: absolute; top: -12px; left: 35%; width: 80px; height: 24px; background: rgba(255,240,200,.75); transform: rotate(-4deg); }
  .rk-pol:nth-child(1) { top: 0; inset-inline-start: 0; transform: rotate(-6deg); }
  .rk-pol:nth-child(2) { top: 150px; inset-inline-end: 0; transform: rotate(5deg); }
  /* VHS videos */
  .rk .pl-sec { max-width: 1180px; margin: 0 auto; padding: clamp(56px, 8vw, 96px) 20px 0; }
  .rk .pl-sec h2 { font: 400 clamp(44px, 6vw, 76px) / .9 "Bebas Neue", Impact, sans-serif; color: #fff; text-transform: uppercase; margin: 0 0 28px; }
  .rk .pl-vid { border-radius: 4px; border: 3px solid #fff; box-shadow: 6px 6px 0 var(--brick); filter: contrast(1.05) saturate(1.1); }
  .rk .pl-vid::after { content: "● REC"; position: absolute; top: 10px; inset-inline-start: 12px; color: #FF2B2B; font: 400 20px "Bebas Neue", Impact, sans-serif; letter-spacing: .1em; text-shadow: 0 0 6px rgba(255,0,0,.6); }
  .rk .pl-vid span { background: var(--volt); color: #0B0908; border-radius: 0; transform: rotate(-4deg); }
  .rk .pl-vid small { font: 400 18px "Bebas Neue", Impact, sans-serif; letter-spacing: .1em; }
  .rk .pl-arrows button { background: #0B0908; color: #fff; border: 2px solid #fff; border-radius: 0; box-shadow: 3px 3px 0 var(--brick); }
  .rk .pl-small { color: #9C9385; }
  .rk .pl-vframe.ig, .rk .pl-vframe { background: #000; }
  /* photos */
  .rk .pl-mo-t img, .rk .pl-car-thumbs img { object-position: 50% 25%; }
  .rk .pl-mosaic { border-radius: 0; border: 3px solid #fff; box-shadow: 10px 10px 0 var(--brick); }
  .rk .pl-car { border-radius: 0; border: 3px solid #fff; }
  .rk .pl-car-thumbs button[aria-current="true"] { outline-color: var(--volt); }
  /* backstage pass */
  .rk-visit { display: grid; grid-template-columns: minmax(0, .9fr) minmax(0, 1.1fr); gap: 34px; align-items: stretch; }
  .rk-pass { position: relative; background: linear-gradient(160deg, #1C1A18, #0F0E0D); border: 3px solid #fff; padding: 28px 24px 24px; box-shadow: 10px 10px 0 var(--fire); }
  .rk-pass::before { content: ""; position: absolute; top: 14px; left: 50%; width: 56px; height: 12px; margin-left: -28px; border-radius: 999px; background: #0B0908; box-shadow: inset 0 0 0 2px #555; }
  .rk-pass-h { text-align: center; margin: 14px 0 20px; }
  .rk-pass-h b { display: block; font: 400 46px/.9 "Bebas Neue", Impact, sans-serif; color: var(--volt); letter-spacing: .06em; }
  .rk-pass-h span { font: 400 18px "Permanent Marker", cursive; color: var(--fire); }
  .rk-pass dl { margin: 0; display: grid; gap: 14px; }
  .rk-pass dt { font: 400 17px "Bebas Neue", Impact, sans-serif; letter-spacing: .14em; color: #9C9385; }
  .rk-pass dd { margin: 2px 0 0; font-size: 17px; color: #fff; }
  .rk-pass dd a { color: #fff; }
  .rk-pass .pl-follow { margin-top: 6px; }
  .rk-pass .pl-follow a { border-radius: 0; border: 2px solid #fff; color: #fff; font-size: 13px; letter-spacing: .08em; text-transform: uppercase; }
  .rk-pass .rk-btns { margin-top: 20px; }
  .rk .pl-loc { position: relative; min-height: 380px; border: 3px solid #fff; box-shadow: 10px 10px 0 var(--brick); }
  .rk .pl-loc iframe { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; filter: grayscale(.3) contrast(1.05); }
  .rk-foot { background: #0F0E0D; border-top: 3px solid var(--brick); padding: 56px 0 90px; margin-top: 40px; }
  .rk-foot .pl-more { padding-top: 0; }
  .rk-foot .pl-more h2 { font: 400 46px "Bebas Neue", Impact, sans-serif; color: #fff; }
  .rk-foot .plc, .rk-foot .plc-b b { color: #fff; }
  .rk-foot .plc-kind, .rk-foot .plc-meta { color: rgba(255,255,255,.55); border-color: rgba(255,255,255,.12); }
  .rk-foot .plc-hl { color: rgba(255,255,255,.78); }
  .rk-foot .pl-note { color: rgba(255,255,255,.45); }
  @media (max-width: 860px) {
    .rk-hero > img { height: auto; aspect-ratio: 2000 / 878; }
    .rk-intro { margin-top: 0; padding-top: 14px; padding-inline-end: calc(40% + 20px); min-height: 0; }
    .rk-intro h1 { font-size: clamp(36px, 10.5vw, 64px); }
    .rk-sub { font-size: 15px; }
    .rk-btns { gap: 10px; margin-inline-end: calc(-40% - 0px); }
    .rk-btn { padding: 10px 14px; font-size: 19px; }
    .rk-heroband { inset-inline-end: 14px; bottom: -150px; width: 38%; padding: 6px 6px 28px; box-shadow: 6px 7px 0 rgba(0,0,0,.65); }
    .rk-heroband figcaption { font-size: 15px; bottom: 5px; }
    .rk-heroband::before { width: 54px; height: 16px; top: -8px; }
    .rk-gig, .rk-about, .rk-visit { grid-template-columns: 1fr; }
    .rk-pols { min-height: 380px; }
    .rk-tape span { font-size: 24px; }
    .rk .pl-dock .btn-bloom { background: #16A34A; color: #fff; }
  }
  @media (prefers-reduced-motion: reduce) { .rk-tape div { animation: none; } }
  /* cards (index + "more"), magazine style */
  .plc-grid { display: flex; flex-wrap: wrap; justify-content: center; gap: 30px 22px; }
  .plc { display: flex; flex-direction: column; text-decoration: none; color: #1E2630; flex: 0 1 calc((100% - 44px) / 3); min-width: 0; }
  @media (max-width: 960px) { .plc { flex-basis: calc((100% - 22px) / 2); } }
  @media (max-width: 600px) { .plc { flex-basis: 100%; } }
  .plc[hidden] { display: none; }
  .plc-img { position: relative; display: block; aspect-ratio: 4 / 3; border-radius: 8px; overflow: hidden; background: #E6E1D8; }
  .plc-img > img:first-child { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .5s ease; }
  .plc:hover .plc-img > img:first-child { transform: scale(1.04); }
  .plc-img .pl-tag { position: absolute; top: 12px; inset-inline-start: 12px; background: rgba(14,42,71,.85); }
  .plc-img .plc-logo { position: absolute; bottom: 12px; inset-inline-start: 12px; width: 52px; height: 52px; border-radius: 50%; object-fit: cover; border: 2px solid #fff; background: #fff; box-shadow: 0 4px 14px rgba(0,0,0,.25); }
  .plc-b { display: flex; flex-direction: column; gap: 6px; padding: 14px 2px 0; flex: 1; }
  .plc-b b { font-family: var(--display); font-weight: 400; font-size: 27px; line-height: 1.1; color: #1E2630; }
  .plc:hover .plc-b b { text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; }
  .plc-kind { font-size: 15px; color: #6A7280; }
  .plc-hl { font-size: 14.5px; color: #3A4350; line-height: 1.5; }
  .plc-meta { margin-top: auto; padding-top: 10px; border-top: 1px solid #E6E1D8; font-size: 14px; color: #6A7280; display: flex; justify-content: space-between; gap: 10px; }
  .plc-meta i { font-style: normal; font-weight: 700; color: #1E2630; }
  /* index page */
  .pli { background: #FBF9F5; color: #1E2630; }
  .pli-top { max-width: 820px; margin: 0 auto; padding: clamp(36px, 6vw, 64px) 20px 8px; text-align: center; }
  .pli-top .crumbs { font-size: 14px; color: #6A7280; }
  .pli-top .crumbs a { color: #6A7280; }
  .pli-top h1 { font-family: var(--display); font-weight: 400; font-size: clamp(44px, 7vw, 80px); line-height: 1; margin: 14px 0 14px; color: #1E2630; }
  .pli-top p { font-family: var(--display); color: #3A4350; font-size: clamp(19px, 2vw, 23px); line-height: 1.45; margin: 0 auto; max-width: 40ch; }
  .pli-tabs { display: flex; gap: 6px; flex-wrap: wrap; justify-content: center; margin: 28px 0 34px; padding-bottom: 18px; border-bottom: 1px solid #E6E1D8; }
  .pli-tabs button { display: inline-flex; align-items: center; gap: 7px; border: 0; background: transparent; color: #3A4350; font: 600 16px var(--text); padding: 8px 14px; border-radius: 999px; cursor: pointer; }
  .pli-ic { flex-shrink: 0; opacity: .85; }
  .pli-tabs button:hover { background: #F0ECE4; }
  .pli-tabs button[aria-pressed="true"] { background: #1E2630; color: #fff; }
  .pli-tabs small { opacity: .6; font-weight: 600; }
  /* lightbox */
  .lb { position: fixed; inset: 0; z-index: 200; background: rgba(5,15,28,.94); display: grid; place-items: center; }
  .lb[hidden] { display: none; }
  .lb img { max-width: 92vw; max-height: 86vh; border-radius: 10px; }
  .lb button { position: absolute; border: 0; background: rgba(255,255,255,.14); color: #fff; width: 48px; height: 48px; border-radius: 50%; font-size: 22px; cursor: pointer; }
  .lb button:hover { background: rgba(255,255,255,.28); }
  .lb .lb-x { top: 16px; inset-inline-end: 16px; }
  .lb .lb-p { left: 16px; top: 50%; } .lb .lb-n { right: 16px; top: 50%; }
  @media (max-width: 860px) {
    .mg-body p { font-size: 18px; }
    .mg-pair { grid-template-columns: 1fr 1fr; gap: 8px; }
    .mg-wide img { aspect-ratio: 4 / 3; }
    .mg-lead { padding: 0; } .mg-lead img { border-radius: 0; aspect-ratio: 4 / 3; } .mg-lead figcaption { padding: 0 20px; }
    .pl-gal { grid-template-columns: 1fr 1fr 1fr; gap: 6px; }
    .mg-info { grid-template-columns: 1fr; }
    .pl-loc { min-height: 260px; }
    .pl-dock { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; position: fixed; left: 12px; right: 12px; bottom: calc(12px + env(safe-area-inset-bottom)); z-index: 60; }
    .pl-dock a { justify-content: center; box-shadow: 0 10px 30px rgba(0,0,0,.3); }
    .pl .pl-dock .btn-bloom { background: var(--p-acc); color: var(--p-acc-ink); border-color: var(--p-acc); }
    body:has(.pl-dock) .rt-a11y-btn { bottom: 84px !important; }
  }
  @media (prefers-reduced-motion: reduce) { .pl-gal img { transition: none; } }
"""


# Each partner page uses colours that match the business's own website.
THEMES = {
    "el-greco":    {"dark": False, "caps": False, "v": "--p-acc:#B8860B;--p-acc-ink:#FFFFFF"},
    "rock-island": {"dark": False,  "caps": True,  "v": "--p-acc:#D3123F;--p-acc-ink:#FFFFFF"},
    "ixia-beach":  {"dark": False, "caps": False, "v": "--p-acc:#0A7FBA;--p-acc-ink:#FFFFFF"},
    "da-romeo":    {"dark": False, "caps": False, "v": "--p-acc:#C9661A;--p-acc-ink:#FFFFFF"},
    "golden-fish": {"dark": False,  "caps": False, "v": "--p-acc:#A9821C;--p-acc-ink:#FFFFFF"},
}
ICON = {
    "clock": '<path d="M12 7v5l3 2"/><circle cx="12" cy="12" r="9"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "food": '<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 3c-1.7 0-3 2.2-3 5s1.3 4 3 4v9"/>',
    "night": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
    "beach": '<path d="M12 3a9 9 0 0 0-9 9h18a9 9 0 0 0-9-9zM12 12v9M8 21h8"/>',
}


def icon(k):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % ICON[k]


def maps(p):
    if p.get("maps_url"):
        return p["maps_url"]
    return "https://www.google.com/maps/search/?api=1&query=" + quote(p["name"] + ", " + p["address"])


def map_embed(p, lang="en"):
    q = p.get("geo") or (p["name"] + ", " + p["address"])
    return "https://maps.google.com/maps?q=" + quote(q) + "&z=16&hl=" + ("iw" if lang == "he" else lang) + "&output=embed"


def area(p, lang):
    return AREA[p["area"]].get(lang, AREA[p["area"]]["en"])


def card(p, lang, href, img):
    u = UI[lang]
    hl = " · ".join(esc(ex(lang, "hl", k)) for k in [k for k in p.get("hl", []) if k not in ("every_day", "all_day")][:3])
    return ('<a class="plc" href="%s" data-cat="%s"><span class="plc-img"><img src="%splaces/%s-1-s.webp" alt="" loading="lazy" width="640" height="480">'
            '<span class="pl-tag">%s</span><img class="plc-logo" src="%splaces/%s-logo.webp" alt="" width="52" height="52"></span>'
            '<span class="plc-b"><b>%s</b><span class="plc-kind">%s · %s</span><span class="plc-hl">%s</span>'
            '<span class="plc-meta"><span>🕒 <bdi dir="ltr">%s</bdi></span><i aria-hidden="true">%s</i></span></span></a>'
            % (esc(href), p["cat"], img, p["slug"], esc(u["partner"]), img, p["slug"], esc(p["name"]), esc(u["kind"][p["kind"]]), esc(area(p, lang)), hl,
               esc(p["hours"].replace("-", "–")), "←" if lang == "he" else "→"))


def cover(p, v, i, img):
    """The video's own cover (saved in img/places/tt/<id>.webp) if we have it, else one of the business's photos."""
    vid = v.split(":", 1)[1]
    if os.path.isfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "site", "img", "places", "tt", vid + ".webp")):
        return "%splaces/tt/%s.webp" % (img, vid)
    g = gallery_list(p)
    return "%splaces/%s-%s-s.webp" % (img, p["slug"], g[i % len(g)])


def gallery_list(p):
    """Photo order for the gallery: the business's strongest photo first (place key "gallery"), else 0..n-1."""
    return [str(x) for x in p.get("gallery") or range(p["photos"])]


def carousel(p, lang, img, alt):
    """Desktop: a mosaic (1 large + 4 small, '+N' opens the rest). Phone: a swipe carousel with arrows, counter and thumbnails.
    Every photo opens full screen."""
    g = gallery_list(p)
    n = len(g)
    prev, nxt = ("→", "←") if lang == "he" else ("‹", "›")
    view = esc(ex(lang, "sec", "view"))
    tiles = "".join(
        '<button type="button" class="pl-mo-t" data-i="%d" aria-label="%s %d / %d"><img src="%splaces/%s-%s%s.webp" alt="%s" loading="lazy">%s</button>'
        % (i, view, i + 1, n, img, p["slug"], g[i], "" if i == 0 else "-s", alt,
           ('<span class="pl-mo-more"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg><bdi dir="ltr">+%d</bdi></span>' % (n - 5)) if i == 4 and n > 5 else "")
        for i in range(min(5, n)))
    mosaic = '<div class="pl-mosaic pl-mo-%d">%s</div>' % (min(5, n), tiles)
    slides = "".join(
        '<button type="button" class="pl-car-slide" data-full="%splaces/%s-%s.webp" aria-label="%s %d / %d">'
        '<span class="pl-car-bg" style="background-image:url(\'%splaces/%s-%s-s.webp\')"></span>'
        '<img src="%splaces/%s-%s.webp" alt="%s" loading="lazy"></button>'
        % (img, p["slug"], g[i], view, i + 1, n, img, p["slug"], g[i], img, p["slug"], g[i], alt)
        for i in range(n))
    thumbs = "".join('<button type="button" data-i="%d" aria-label="%d / %d"%s><img src="%splaces/%s-%s-s.webp" alt="" loading="lazy"></button>'
                     % (i, i + 1, n, ' aria-current="true"' if i == 0 else "", img, p["slug"], g[i]) for i in range(n))
    return (mosaic + '<div class="pl-carwrap"><div class="pl-car" data-car><div class="pl-car-track">%s</div>'
            '<button type="button" class="pl-car-nav pl-car-prev" aria-label="%s">%s</button><button type="button" class="pl-car-nav pl-car-next" aria-label="%s">%s</button>'
            '<span class="pl-car-count" aria-live="polite"><bdi dir="ltr">1 / %d</bdi></span></div><div class="pl-car-thumbs">%s</div></div>'
            % (slides, esc(ex(lang, "sec", "prev")), prev, esc(ex(lang, "sec", "next")), nxt, n, thumbs))


def videos(p, lang, img):
    """Videos behind a click: nothing loads from TikTok, YouTube or Instagram until the visitor presses play."""
    vids = p.get("videos") or []
    if not vids:
        return ""
    u = UI[lang]
    kinds = {v.split(":")[0] for v in vids}
    wide = kinds == {"yt"}
    items = "".join(
        '<button type="button" class="pl-vid" data-v="%s" style="background-image:url(\'%s\')" aria-label="%s %d"><span aria-hidden="true">▶</span><small>%s</small></button>'
        % (esc(v), cover(p, v, i, img), esc(u["play"]), i + 1, PLATFORM[v.split(":")[0]]) for i, v in enumerate(vids))
    plat = " / ".join(PLATFORM[k] for k in sorted(kinds))
    arrows = ('<div class="pl-arrows"><button type="button" data-d="-1" aria-label="%s">%s</button><button type="button" data-d="1" aria-label="%s">%s</button></div>'
              % (esc(ex(lang, "sec", "prev")), "→" if lang == "he" else "‹", esc(ex(lang, "sec", "next")), "←" if lang == "he" else "›")) if len(vids) > 3 else ""
    return '<section class="pl-sec" id="videos"><h2>%s</h2><div class="pl-vids%s">%s</div>%s<p class="pl-small">%s</p></section>' % (
        esc(ex(lang, "sec", "videos")), " wide" if wide else "", items, arrows, esc(ex(lang, "sec", "vnote").replace("{p}", plat)))


def follow(p, lang):
    links = [(p.get(k), n) for k, n in (("instagram", "Instagram"), ("tiktok", "TikTok"), ("youtube", "YouTube"), ("facebook", "Facebook"))]
    links = [(h, n) for h, n in links if h]
    if not links:
        return ""
    return '<div class="pl-follow">%s</div>' % "".join('<a href="%s" target="_blank" rel="sponsored noopener">%s</a>' % (esc(h), n) for h, n in links)


JS = """<script>
(function () {
  // gallery lightbox
  var btns = [].slice.call(document.querySelectorAll(".pl-car-slide")), lb = document.getElementById("lb"), im = lb && lb.querySelector("img"), cur = 0, opener = null;
  function show(i) { cur = (i + btns.length) % btns.length; im.src = btns[cur].dataset.full; im.alt = btns[cur].querySelector("img").alt; }
  function open(i) { opener = document.activeElement; show(i); lb.hidden = false; document.body.style.overflow = "hidden"; lb.querySelector(".lb-x").focus(); }
  function close() { lb.hidden = true; document.body.style.overflow = ""; if (opener) opener.focus(); }
  btns.forEach(function (b, i) { b.addEventListener("click", function () { open(i); }); });
  document.querySelectorAll(".pl-mo-t").forEach(function (b) { b.addEventListener("click", function () { open(+b.dataset.i); }); });
  if (lb) {
    lb.querySelector(".lb-x").addEventListener("click", close);
    lb.querySelector(".lb-p").addEventListener("click", function () { show(cur - 1); });
    lb.querySelector(".lb-n").addEventListener("click", function () { show(cur + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) close(); });
    document.addEventListener("keydown", function (e) { if (lb.hidden) return; if (e.key === "Escape") close(); if (e.key === "ArrowRight") show(cur + 1); if (e.key === "ArrowLeft") show(cur - 1); });
    var sx = null; lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) { if (sx == null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1)); sx = null; });
  }
  // photo carousel
  document.querySelectorAll("[data-car]").forEach(function (car) {
    var track = car.querySelector(".pl-car-track"), slides = [].slice.call(track.children), count = car.querySelector(".pl-car-count bdi"),
        thumbs = [].slice.call(car.nextElementSibling.querySelectorAll("button")), cur = 0;
    var rtl = getComputedStyle(track).direction === "rtl", t0 = null, busy = false, bt = null;
    function go(i) { i = (i + slides.length) % slides.length; cur = i; mark(i); busy = true; track.style.scrollSnapType = "none"; clearTimeout(bt); bt = setTimeout(function () { busy = false; track.style.scrollSnapType = ""; }, 900); track.scrollTo({ left: (rtl ? -1 : 1) * i * track.clientWidth, behavior: "smooth" }); }
    function mark(i) { count.textContent = (i + 1) + " / " + slides.length; thumbs.forEach(function (t, k) { if (k === i) { t.setAttribute("aria-current", "true"); var bar = t.parentNode, tr = t.getBoundingClientRect(), br = bar.getBoundingClientRect(); if (tr.left < br.left || tr.right > br.right) bar.scrollBy({ left: tr.left - br.left - (br.width - tr.width) / 2, behavior: "smooth" }); } else t.removeAttribute("aria-current"); }); }
    track.addEventListener("scroll", function () { clearTimeout(t0); t0 = setTimeout(function () { if (busy) return; var i = Math.round(Math.abs(track.scrollLeft) / track.clientWidth); if (i !== cur) { cur = i; mark(i); } }, 90); }, { passive: true });
    car.querySelector(".pl-car-prev").addEventListener("click", function () { go(cur - 1); });
    car.querySelector(".pl-car-next").addEventListener("click", function () { go(cur + 1); });
    thumbs.forEach(function (t, k) { t.addEventListener("click", function () { go(k); }); });
    car.addEventListener("keydown", function (e) { if (e.key === "ArrowRight") go(cur + (rtl ? -1 : 1)); if (e.key === "ArrowLeft") go(cur + (rtl ? 1 : -1)); });
  });
  // videos load only on play
  document.querySelectorAll(".pl-vid").forEach(function (b) {
    b.addEventListener("click", function () {
      var v = b.dataset.v, k = v.slice(0, 2), id = v.slice(3), f = document.createElement("iframe");
      f.src = k === "yt" ? "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0" : k === "fb" ? "https://www.facebook.com/plugins/video.php?href=" + encodeURIComponent("https://www.facebook.com/reel/" + id) + "&show_text=false&autoplay=true&width=320" : k === "ig" ? "https://www.instagram.com/reel/" + id + "/embed/" : "https://www.tiktok.com/player/v1/" + id + "?music_info=1&description=1";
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


_SPEC_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates", "places_i18n", "spec")
SPECS = {f[:-5]: json.load(open(os.path.join(_SPEC_DIR, f), encoding="utf-8")) for f in os.listdir(_SPEC_DIR) if f.endswith(".json")}
# Partners whose page copies the layout of the Golden Fish site: photo numbers for the hero, the 3 cards, the wide band and the map, plus colours.
SKINS = {
    "golden-fish": {"hero": 0, "cards": (1, 2, 9), "band": 6, "visit": 8, "style": ""},
}


def em_last(text):
    """'Moments of Flavor' -> 'Moments of <em>Flavor</em>' (the restaurant site's heading style)."""
    parts = text.rsplit(" ", 1)
    return esc(parts[0]) + " <em>%s</em>" % esc(parts[1]) if len(parts) == 2 else "<em>%s</em>" % esc(text)


def body_gf(p, lang, root, img, idx):
    u, (kind_line, d1, d2) = UI[lang], p["text"][lang]
    cfg = SKINS[p["slug"]]
    spec = SPECS[p["slug"]]
    sp = spec.get(lang, spec["en"])
    tel = p["phone"].replace(" ", "")
    n = p["photos"]
    alt = esc("%s, %s" % (p["name"], u["kind"][p["kind"]]))
    hours = (esc(u["daily"]) + " · " if p.get("every_day", True) else "") + '<bdi dir="ltr">%s</bdi>' % esc(p["hours"].replace("-", "–"))
    place = RA.LOC.get(lang, {}).get("place", "Rhodes")
    spec_img = cfg["cards"]
    cards = "".join('<article class="gf-card" id="spec-%d" tabindex="-1"><img src="%splaces/%s-%d-s.webp" alt="%s" loading="lazy"><div><h3>%s</h3><p>%s</p></div></article>'
                    % (i + 1, img, p["slug"], spec_img[i] % n, esc(t), esc(t), esc(d)) for i, (t, d) in enumerate(sp[:3]))
    side = "".join('<a href="#spec-%d">%s</a>' % (i + 1, esc(t)) for i, (t, _) in enumerate(sp[:3]))
    gal = carousel(p, lang, img, alt)
    others = [o for o in PLACES if o["slug"] != p["slug"]]
    others.sort(key=lambda o: (o["cat"] != p["cat"]))
    more = "".join(card(o, lang, "%s%s/" % (idx, o["slug"]), img) for o in others[:3])
    links = [(p.get(k), nm) for k, nm in (("instagram", "Instagram"), ("tiktok", "TikTok"), ("youtube", "YouTube"), ("facebook", "Facebook"))]
    soc = "".join('<a href="%s" target="_blank" rel="sponsored noopener">%s</a>' % (esc(h), nm) for h, nm in links if h)
    ab, ap, an = ("→", "→", "←") if lang == "he" else ("←", "‹", "›")
    name1, _, name2 = p["name"].partition(" ")
    return """<main id="main" class="pl gf" style="%(style)s">
<link rel="stylesheet" href="%(fonts)sfonts/gf/gf.css">
<header class="gf-hero">
  <img src="%(img)splaces/%(slug)s-%(hero)d.webp" alt="%(alt)s">
  <div class="gf-top"><div class="gf-in">
    <a class="gf-back" href="%(idx)s" onclick="if (document.referrer.indexOf(location.origin) === 0 &amp;&amp; history.length > 1) { history.back(); return false; }"><span aria-hidden="true">%(ab)s</span> %(back)s</a>
    <span class="gf-brand"><span class="pl-tag">%(partner)s</span><img src="%(img)splaces/%(slug)s-logo.webp" alt="" width="44" height="44"></span>
  </div></div>
  <div class="gf-in">
    <div>
      <p class="gf-k">%(area)s · %(place)s</p>
      <h1>%(n1)s <em>%(n2)s</em></h1>
      <p class="gf-lede">%(kline)s. %(hours)s</p>
      <div class="gf-btns"><a class="gf-btn pl-call" href="tel:%(tel)s"><svg class="pl-pin" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg> %(call)s</a><a class="gf-btn" href="%(maps)s" target="_blank" rel="sponsored noopener">%(dir)s</a></div>
    </div>
    <nav class="gf-side" aria-label="%(spec_h)s"><small>%(spec_h)s</small>%(side)s</nav>
  </div>
</header>
<section class="gf-sec" id="specialties"><div class="gf-in">
  <div class="gf-h"><p class="gf-k">%(spec_h)s</p><h2>%(spec_h2)s</h2></div>
  <div class="gf-cards">%(cards)s</div>
</div></section>
<section class="gf-band" id="about">
  <img src="%(img)splaces/%(slug)s-%(band)d.webp" alt="" loading="lazy">
  <div class="gf-in"><p class="gf-k">%(s_about)s</p><h2>%(n1)s <em>%(n2)s</em></h2><p>%(d1)s</p><p>%(d2)s</p></div>
</section>
%(videos)s
<section class="gf-sec black" id="photos"><div class="gf-in">
  <div class="gf-h"><p class="gf-k">%(s_photos)s</p><h2>%(name_h)s</h2></div>
  %(gal)s
</div></section>
<section class="gf-sec" id="location"><div class="gf-in">
  <div class="gf-h"><p class="gf-k">%(visit)s</p><h2>%(s_loc_h)s</h2></div>
  <div class="gf-visit">
    <div class="pl-loc on"><iframe src="%(embed)s" title="%(name)s – %(s_loc)s" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
    <div class="gf-rows">
      <div class="gf-row"><i>%(i_pin)s</i><div><h3>%(l_addr)s</h3><p><bdi dir="ltr">%(address)s</bdi></p><a class="gold" href="%(maps)s" target="_blank" rel="sponsored noopener">%(dir)s</a></div></div>
      <div class="gf-row"><i>%(i_clock)s</i><div><h3>%(l_hours)s</h3><p>%(hours)s</p></div></div>
      <div class="gf-row"><i>%(i_phone)s</i><div><h3>%(l_phone)s</h3><a href="tel:%(tel)s"><bdi dir="ltr">%(phone)s</bdi></a></div></div>
      <div class="gf-soc">%(soc)s</div>
    </div>
  </div>
</div></section>
<div class="gf-foot">
  <section class="pl-more"><h2>%(s_more)s</h2><div class="plc-grid">%(more)s</div></section>
  %(biz)s
  <p class="pl-note">%(note)s</p>
</div>
<div class="pl-dock"><a class="btn btn-bloom pl-call" href="tel:%(tel)s"><svg class="pl-pin" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg> %(call)s</a><a class="btn btn-dock2" href="%(maps)s" target="_blank" rel="sponsored noopener"><svg class="pl-pin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg> %(dir)s</a></div>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="%(s_photos)s"><img src="" alt="">
  <button type="button" class="lb-x" aria-label="%(s_close)s">✕</button><button type="button" class="lb-p" aria-label="%(s_prev)s">%(ap)s</button><button type="button" class="lb-n" aria-label="%(s_next)s">%(an)s</button></div>
</main>""" % {
        "fonts": img[:-4], "img": img, "slug": p["slug"], "alt": alt, "idx": idx, "ab": ab, "ap": ap, "an": an, "back": esc(BACK.get(lang, "Back")),
        "partner": esc(u["partner"]), "area": esc(area(p, lang)), "place": esc(place), "n1": esc(name1), "n2": esc(name2 or ""),
        "kline": esc(kind_line), "hours": hours, "tel": esc(tel), "call": esc(u["call"]), "maps": esc(maps(p)), "dir": esc(u["dir"]),
        "spec_h": esc(sp[3]), "spec_h2": em_last(sp[3]), "side": side, "cards": cards, "band": cfg["band"] % n, "hero": cfg["hero"] % n, "visit_i": cfg["visit"] % n, "style": cfg["style"], "videos": videos(p, lang, img), "s_about": esc(ex(lang, "sec", "about")),
        "d1": esc(d1), "d2": esc(d2), "s_photos": esc(ex(lang, "sec", "photos")), "name_h": em_last(ex(lang, "sec", "photos")), "gal": gal,
        "visit": esc(sp[4]), "s_loc_h": em_last(p["name"]), "name": esc(p["name"]), "s_loc": esc(ex(lang, "sec", "location")), "embed": esc(map_embed(p, lang)), "s_map": esc(ex(lang, "sec", "map")),
        "i_pin": icon("pin"), "i_clock": icon("clock"), "i_phone": icon("phone"), "l_addr": esc(u["address"]), "address": esc(p["address"]),
        "l_hours": esc(u["hours"]), "l_phone": esc(u["phone"]), "phone": esc(p["phone"]), "soc": soc, "s_mapnote": esc(ex(lang, "sec", "mapnote")),
        "s_more": esc(ex(lang, "sec", "more")), "more": more, "biz": biz_cta(lang, img[:-4]), "note": esc(u["note"]),
        "s_close": esc(ex(lang, "sec", "close")), "s_prev": esc(ex(lang, "sec", "prev")), "s_next": esc(ex(lang, "sec", "next"))}


def body_rock(p, lang, root, img, idx):
    """Rock Island: a 90s rock club page (bricks, fire, gig poster, polaroids, VHS videos, backstage pass)."""
    u, (kind_line, d1, d2) = UI[lang], p["text"][lang]
    tel = p["phone"].replace(" ", "")
    alt = esc("%s, %s" % (p["name"], u["kind"][p["kind"]]))
    hrs = '<bdi dir="ltr">%s</bdi>' % esc(p["hours"].replace("-", "–"))
    hl = lambda k: esc(ex(lang, "hl", k))
    genres = ["Live bands", "Pop", "Rock", "Country", "Reggae", "Funk", "Disco", hl("free_entry"), hl("cocktails"), hl("requests")]
    tape = "".join("<span>%s</span>" % g for g in genres) * 2
    phones = "<br>".join('<a href="tel:%s"><bdi dir="ltr">%s</bdi></a>' % (esc(x.replace(" ", "")), esc(x)) for x in (p["phone"], p.get("phone2")) if x)
    others = [o for o in PLACES if o["slug"] != p["slug"]]
    others.sort(key=lambda o: (o["cat"] != p["cat"]))
    more = "".join(card(o, lang, "%s%s/" % (idx, o["slug"]), img) for o in others[:3])
    links = [(p.get(k), nm) for k, nm in (("instagram", "Instagram"), ("tiktok", "TikTok"), ("youtube", "YouTube"), ("facebook", "Facebook"))]
    soc = '<div class="pl-follow">%s</div>' % "".join('<a href="%s" target="_blank" rel="sponsored noopener">%s</a>' % (esc(h), nm) for h, nm in links if h)
    ab, ap, an = ("→", "→", "←") if lang == "he" else ("←", "‹", "›")
    pin = icon("pin").replace("<svg ", '<svg class="pl-pin" ')
    ph = '<svg class="pl-pin" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg>'
    return """<main id="main" class="pl rk">
<link rel="stylesheet" href="%(fonts)sfonts/rock/rock.css">
<header class="rk-hero">
  <img src="%(img)splaces/%(slug)s-k-banner.webp" alt="%(alt)s" width="2000" height="878">
  <figure class="rk-heroband" aria-hidden="true"><img src="%(img)splaces/%(slug)s-1.webp" alt=""><figcaption class="rk-hand">The band</figcaption></figure>
  <div class="rk-top"><a class="rk-back" href="%(idx)s" onclick="if (document.referrer.indexOf(location.origin) === 0 &amp;&amp; history.length > 1) { history.back(); return false; }"><span aria-hidden="true">%(ab)s</span> %(back)s</a><span class="pl-tag">%(partner)s</span></div>
</header>
<div class="rk-intro">
  <h1 class="rk-stencil">%(h_live)s</h1>
  <p class="rk-scrawl rk-hand">%(free)s!</p>
  <p class="rk-sub">%(kline)s · %(daily)s %(hrs)s</p>
  <div class="rk-btns"><a class="rk-btn pl-call" href="tel:%(tel)s">%(ph)s %(call)s</a><a class="rk-btn" href="%(maps)s" target="_blank" rel="sponsored noopener">%(pin)s %(dir)s</a><a class="rk-btn" href="#videos">▶ %(s_videos)s</a></div>
</div>
<div class="rk-tape" aria-hidden="true"><div>%(tape)s</div></div>
<section class="rk-sec" id="about">
  <div class="rk-gig">
    <div class="rk-poster">
      <small>%(name)s · %(area)s</small>
      <b>LIVE<br><em>%(daily)s</em></b>
      <ul><li>%(l_hours)s: %(hrs)s</li><li>%(free)s</li><li>%(req)s</li><li>%(cock)s</li></ul>
      <span class="rk-stamp">%(free_short)s</span>
    </div>
    <figure class="rk-photo"><img src="%(img)splaces/%(slug)s-1.webp" alt="%(alt)s" loading="lazy"><figcaption class="rk-hand">%(name)s</figcaption></figure>
  </div>
</section>
<section class="rk-sec">
  <h2 class="rk-h rk-stencil"><span class="rk-hand">%(s_about)s</span>%(name)s</h2>
  <div class="rk-about">
    <div><p>%(d1)s</p><p>%(d2)s</p><ul class="rk-tags">%(tags)s</ul></div>
    <div class="rk-pols" aria-hidden="true">
      <div class="rk-pol"><img src="%(img)splaces/%(slug)s-v-live-s.webp" alt="" loading="lazy"><span>Live!</span></div>
      <div class="rk-pol"><img src="%(img)splaces/%(slug)s-k-band.webp" alt="" loading="lazy"><span>On stage</span></div>
    </div>
  </div>
</section>
%(videos)s
<section class="rk-sec" id="photos"><h2 class="rk-h rk-stencil">%(s_photos)s</h2>%(gal)s</section>
<section class="rk-sec" id="location">
  <h2 class="rk-h rk-stencil">%(s_loc)s</h2>
  <div class="rk-visit">
    <div class="rk-pass">
      <div class="rk-pass-h"><b>BACKSTAGE PASS</b><span class="rk-hand">%(name)s</span></div>
      <dl>
        <div><dt>%(l_hours)s</dt><dd>%(daily)s %(hrs)s</dd></div>
        <div><dt>%(l_addr)s</dt><dd><bdi dir="ltr">%(address)s</bdi></dd></div>
        <div><dt>%(l_phone)s</dt><dd>%(phones)s</dd></div>
      </dl>
      %(soc)s
      <div class="rk-btns"><a class="rk-btn pl-call" href="tel:%(tel)s">%(ph)s %(call)s</a><a class="rk-btn" href="%(maps)s" target="_blank" rel="sponsored noopener">%(pin)s %(dir)s</a></div>
    </div>
    <div class="pl-loc on"><iframe src="%(embed)s" title="%(name)s – %(s_loc)s" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
  </div>
</section>
<div class="rk-foot">
  <section class="pl-more"><h2>%(s_more)s</h2><div class="plc-grid">%(more)s</div></section>
  %(biz)s
  <p class="pl-note">%(note)s</p>
</div>
<div class="pl-dock"><a class="btn btn-bloom pl-call" href="tel:%(tel)s">%(ph)s %(call)s</a><a class="btn btn-dock2" href="%(maps)s" target="_blank" rel="sponsored noopener">%(pin)s %(dir)s</a></div>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="%(s_photos)s"><img src="" alt="">
  <button type="button" class="lb-x" aria-label="%(s_close)s">✕</button><button type="button" class="lb-p" aria-label="%(s_prev)s">%(ap)s</button><button type="button" class="lb-n" aria-label="%(s_next)s">%(an)s</button></div>
</main>""" % {
        "fonts": img[:-4], "img": img, "slug": p["slug"], "alt": alt, "idx": idx, "ab": ab, "ap": ap, "an": an, "back": esc(BACK.get(lang, "Back")),
        "partner": esc(u["partner"]), "h_live": hl("live_band"), "free": hl("free_entry"), "free_short": hl("free_entry"),
        "req": hl("requests"), "cock": hl("cocktails"), "kline": esc(kind_line), "daily": esc(u["daily"]), "hrs": hrs,
        "tel": esc(tel), "ph": ph, "pin": pin, "call": esc(u["call"]), "maps": esc(maps(p)), "dir": esc(u["dir"]),
        "s_videos": esc(ex(lang, "sec", "videos")), "tape": tape, "name": esc(p["name"]), "area": esc(area(p, lang)),
        "l_hours": esc(u["hours"]), "s_about": esc(ex(lang, "sec", "about")), "d1": esc(d1), "d2": esc(d2),
        "tags": "".join("<li>%s</li>" % hl(k) for k in p.get("hl", [])), "videos": videos(p, lang, img),
        "s_photos": esc(ex(lang, "sec", "photos")), "gal": carousel(p, lang, img, alt), "s_loc": esc(ex(lang, "sec", "location")),
        "l_addr": esc(u["address"]), "address": esc(p["address"]), "l_phone": esc(u["phone"]), "phones": phones, "soc": soc,
        "embed": esc(map_embed(p, lang)), "s_more": esc(ex(lang, "sec", "more")), "more": more, "biz": biz_cta(lang, img[:-4]),
        "note": esc(u["note"]), "s_close": esc(ex(lang, "sec", "close")), "s_prev": esc(ex(lang, "sec", "prev")), "s_next": esc(ex(lang, "sec", "next"))}


def body(p, lang, root, img, idx):
    """root = this language's home page, idx = this language's /places/ page (both relative)."""
    if p["slug"] == "rock-island":
        return body_rock(p, lang, root, img, idx)
    if p["slug"] in SKINS:
        return body_gf(p, lang, root, img, idx)
    u, (kind_line, d1, d2) = UI[lang], p["text"][lang]
    tel = p["phone"].replace(" ", "")
    n = p["photos"]
    alt = "%s, %s" % (p["name"], u["kind"][p["kind"]])
    gal = carousel(p, lang, img, esc(alt))
    hours = (esc(u["daily"]) + " · " if p.get("every_day", True) else "") + '<bdi dir="ltr">%s</bdi>' % esc(p["hours"].replace("-", "–"))
    hl = "".join("<li>%s</li>" % esc(ex(lang, "hl", k)) for k in p.get("hl", []))
    others = [o for o in PLACES if o["slug"] != p["slug"]]
    others.sort(key=lambda o: (o["cat"] != p["cat"]))
    more = "".join(card(o, lang, "%s%s/" % (idx, o["slug"]), img) for o in others[:3])
    arrow_back, arrow_prev, arrow_next = ("→", "→", "←") if lang == "he" else ("←", "‹", "›")
    return """<main id="main" class="pl%(cls)s" style="%(theme)s">
<div class="mg-top">
  <a class="pl-back" href="%(idx)s" onclick="if (document.referrer.indexOf(location.origin) === 0 &amp;&amp; history.length > 1) { history.back(); return false; }"><span aria-hidden="true">%(ab)s</span> %(back)s</a>
  <div class="crumbs"><a href="%(root)s">%(home)s</a> › <a href="%(idx)s">%(places)s</a></div>
</div>
<header class="mg-head">
  <div class="mg-kicker"><span class="pl-tag">%(partner)s</span><span>%(places)s</span></div>
  <h1>%(name)s</h1>
  <p class="mg-stand">%(kline)s</p>
  <div class="mg-meta"><img src="%(img)splaces/%(slug)s-logo.webp" alt="" width="44" height="44"><span>🕒 %(hours)s</span><span>📍 %(area)s</span></div>
</header>
<figure class="mg-lead"><img src="%(img)splaces/%(slug)s-0.webp" alt="%(alt)s" width="1280" height="720"><figcaption>%(name)s, %(area)s</figcaption></figure>
<div class="mg-body" id="about">
  <p class="first">%(d1)s</p>
</div>
<aside class="mg-quote"><b>%(s_hl)s</b><p>%(hlq)s</p></aside>
%(pair)s
<div class="mg-body"><p>%(d2)s</p></div>
%(wide)s
%(videos)s
<section class="pl-sec" id="photos"><h2>%(s_photos)s</h2>%(gal)s</section>
<section class="pl-sec" id="location"><h2>%(s_loc)s</h2>
  <div class="mg-info">
    <div class="mg-facts">
      <div><b>%(l_hours)s</b><span>%(hours)s</span></div>
      <div><b>%(l_addr)s</b><span><bdi dir="ltr">%(address)s</bdi></span></div>
      <div><b>%(l_phone)s</b><span>%(phones)s</span></div>
      %(follow)s
      <div class="pl-btns"><a class="pl-btn pl-call" href="tel:%(tel)s"><svg class="pl-pin" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg> %(call)s</a><a class="pl-btn pl-btn-line" href="%(maps)s" target="_blank" rel="sponsored noopener"><svg class="pl-pin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg> %(dir)s</a></div>
    </div>
    <div class="pl-loc on"><iframe src="%(embed)s" title="%(name)s – %(s_loc)s" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>
  </div>
</section>
<section class="pl-more"><h2>%(s_more)s</h2><div class="plc-grid">%(more)s</div></section>
%(biz)s
<p class="pl-note">%(note)s</p>
<div class="pl-dock"><a class="btn btn-bloom pl-call" href="tel:%(tel)s"><svg class="pl-pin" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.6a1 1 0 0 1-.25 1z"/></svg> %(call)s</a><a class="btn btn-dock2" href="%(maps)s" target="_blank" rel="sponsored noopener"><svg class="pl-pin" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg> %(dir)s</a></div>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="%(s_photos)s"><img src="" alt="">
  <button type="button" class="lb-x" aria-label="%(s_close)s">✕</button><button type="button" class="lb-p" aria-label="%(s_prev)s">%(ap)s</button><button type="button" class="lb-n" aria-label="%(s_next)s">%(an)s</button></div>
</main>""" % {
        "slides": "".join('<i style="background-image:url(\'%splaces/%s-%d.webp\')"></i>' % (img, p["slug"], i) for i in range(min(3, n))),
        "kline": esc(kind_line), "hchips": "".join("<li>%s</li>" % esc(ex(lang, "hl", k)) for k in [k for k in p.get("hl", []) if k not in ("every_day", "all_day")][:2]),
        "vbtn": ('<a class="pl-btn-ghost" href="#videos">▶ %s</a>' % esc(ex(lang, "sec", "videos"))) if p.get("videos") else "",
        "vnav": ('<a href="#videos">%s</a>' % esc(ex(lang, "sec", "videos"))) if p.get("videos") else "",
        "phones": " · ".join('<a href="tel:%s"><bdi dir="ltr">%s</bdi></a>' % (esc(x.replace(" ", "")), esc(x)) for x in (p["phone"], p.get("phone2")) if x),
        "s_hl": esc(ex(lang, "sec", "highlights")),
        "hlq": esc(" · ".join(ex(lang, "hl", k) for k in p.get("hl", []))),
        "pair": ('<div class="mg-pair"><img src="%splaces/%s-%s.webp" alt="%s" loading="lazy"><img src="%splaces/%s-%s.webp" alt="%s" loading="lazy"></div>' % (img, p["slug"], (p.get("pair") or ["1", "2"])[0], esc(alt), img, p["slug"], (p.get("pair") or ["1", "2"])[1], esc(alt))) if n >= 3 else "",
        "wide": ('<figure class="mg-wide"><img src="%splaces/%s-3.webp" alt="%s" loading="lazy"></figure>' % (img, p["slug"], esc(alt))) if n >= 4 else "",
        "cls": (" dark" if THEMES.get(p["slug"], {}).get("dark") else "") + (" caps" if THEMES.get(p["slug"], {}).get("caps") else ""),
        "theme": THEMES.get(p["slug"], {}).get("v", ""), "alt": esc(alt),
        "i_clock": icon("clock"), "i_pin": icon("pin"), "i_phone": icon("phone"), "i_kind": icon(p["cat"] if p["cat"] in ICON else "food"),
        "hl1": esc(" · ".join(ex(lang, "hl", k) for k in [k for k in p.get("hl", []) if k not in ("every_day", "all_day")][:2])),
        "daily": esc(u["daily"] if p.get("every_day", True) else u["hours"]), "hrs": esc(p["hours"].replace("-", "–")),
        "img": img, "biz": biz_cta(lang, img[:-4]), "slug": p["slug"], "idx": idx, "root": root, "ab": arrow_back, "ap": arrow_prev, "an": arrow_next, "back": esc(BACK.get(lang, "Back")),
        "home": esc(u["home"]), "places": esc(u["places"]), "partner": esc(u["partner"]), "name": esc(p["name"]), "kind": esc(u["kind"][p["kind"]]),
        "area": esc(area(p, lang)), "hours": hours, "hl": hl, "s_about": esc(ex(lang, "sec", "about")), "d1": esc(d1), "d2": esc(d2),
        "s_photos": esc(ex(lang, "sec", "photos")), "gal": gal, "videos": videos(p, lang, img), "s_loc": esc(ex(lang, "sec", "location")),
        "embed": esc(map_embed(p, lang)), "s_map": esc(ex(lang, "sec", "map")), "address": esc(p["address"]), "s_mapnote": esc(ex(lang, "sec", "mapnote")),
        "l_hours": esc(u["hours"]), "l_phone": esc(u["phone"]), "l_addr": esc(u["address"]), "tel": esc(tel), "phone": esc(p["phone"]),
        "call": esc(u["call"]), "maps": esc(maps(p)), "dir": esc(u["dir"]), "follow": follow(p, lang), "s_more": esc(ex(lang, "sec", "more")), "more": more,
        "note": esc(u["note"]), "s_close": esc(ex(lang, "sec", "close")), "s_prev": esc(ex(lang, "sec", "prev")), "s_next": esc(ex(lang, "sec", "next"))}


def biz_cta(lang, root):
    """Invite Rhodes businesses to get in touch about advertising (links to the English /partner/ form)."""
    return ('<aside class="pl-biz"><div><b>%s</b><span>%s</span></div><a class="btn btn-bloom" href="%spartner/#contact">%s</a></aside>'
            % (esc(ex(lang, "biz", "q")), esc(ex(lang, "biz", "t")), root, esc(ex(lang, "biz", "b"))))


# MY WAY Rent a Car (sponsor) also gets a card on the Recommended page; it links to the car-rental page
CAR = {"en": ("Car rental", "Rhodes Airport", "Free delivery · Many cars with no deposit · Unlimited km"),
       "he": ("השכרת רכב", "שדה התעופה של רודוס", "משלוח חינם · רכבים רבים בלי פיקדון · קילומטרז' בלתי מוגבל"),
       "de": ("Autovermietung", "Flughafen Rhodos", "Kostenlose Zustellung · Viele Autos ohne Kaution · Unbegrenzte Kilometer"),
       "fr": ("Location de voitures", "Aéroport de Rhodes", "Livraison gratuite · Beaucoup de voitures sans caution · Kilométrage illimité"),
       "it": ("Noleggio auto", "Aeroporto di Rodi", "Consegna gratuita · Molte auto senza deposito · Chilometri illimitati"),
       "es": ("Alquiler de coches", "Aeropuerto de Rodas", "Entrega gratuita · Muchos coches sin fianza · Kilometraje ilimitado"),
       "nl": ("Autoverhuur", "Luchthaven Rhodos", "Gratis bezorging · Veel auto's zonder borg · Onbeperkt kilometers"),
       "sv": ("Biluthyrning", "Rhodos flygplats", "Gratis leverans · Många bilar utan deposition · Fria kilometer"),
       "no": ("Bilutleie", "Rhodos lufthavn", "Gratis levering · Mange biler uten depositum · Fri kjørelengde"),
       "da": ("Biludlejning", "Rhodos Lufthavn", "Gratis levering · Mange biler uden depositum · Fri kilometer"),
       "fi": ("Autovuokraus", "Rodoksen lentoasema", "Ilmainen toimitus · Monia autoja ilman takuumaksua · Rajattomat kilometrit"),
       "pl": ("Wynajem aut", "Lotnisko Rodos", "Bezpłatna dostawa · Wiele aut bez kaucji · Bez limitu kilometrów"),
       "cs": ("Půjčovna aut", "Letiště Rhodos", "Přistavení zdarma · Mnoho aut bez kauce · Neomezené kilometry"),
       "hu": ("Autóbérlés", "Rodoszi repülőtér", "Ingyenes kiszállítás · Sok autó kaució nélkül · Korlátlan kilométer"),
       "el": ("Ενοικίαση αυτοκινήτων", "Αεροδρόμιο Ρόδου", "Δωρεάν παράδοση · Πολλά αυτοκίνητα χωρίς εγγύηση · Απεριόριστα χιλιόμετρα")}


def car_card(lang, img):
    u, c = UI[lang], CAR.get(lang, CAR["en"])
    href = "../car-rental/" if lang == "en" or lang in RA.CAR_LANGS else "../../car-rental/"
    return ('<a class="plc" href="%s" data-cat="car"><span class="plc-img"><img src="%splaces/myway-1-s.webp" alt="" loading="lazy" width="640" height="480">'
            '<span class="pl-tag">%s</span><img class="plc-logo" src="%splaces/myway-logo.webp" alt="" width="52" height="52" style="object-fit:contain"></span>'
            '<span class="plc-b"><b>MY WAY Rent a Car</b><span class="plc-kind">%s · %s</span><span class="plc-hl">%s</span>'
            '<span class="plc-meta"><span>★ 4.8 Google</span><i aria-hidden="true">%s</i></span></span></a>'
            % (href, img, esc(u["partner"]), img, esc(c[0]), esc(c[1]), esc(c[2]), "←" if lang == "he" else "→"))


TAB_ICON = {   # line icons for the filter tabs on the Recommended page
    "all": '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/>',
    "food": '<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 21V3c-2 0-4 2.5-4 6v4h4"/>',
    "night": '<path d="M5 4h14l-7 8zM12 12v8M8 20h8"/>',
    "beach": '<path d="M3 11a9 9 0 0 1 18 0zM12 11v10M8 21h8"/>',
    "car": '<path d="M5 16V11l2-5h10l2 5v5M3 16h18v3H3zM7 19v1.5M17 19v1.5M5 11h14"/><circle cx="7.5" cy="13.5" r=".6"/><circle cx="16.5" cy="13.5" r=".6"/>',
}


def tab_icon(k):
    return ('<svg class="pli-ic" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % TAB_ICON[k])


def index_body(lang, root, img):
    u = UI[lang]
    cats = [c for c in CATS if any(p["cat"] == c for p in PLACES)]
    tabs = '<button type="button" aria-pressed="true" data-c="all">%s%s <small>%d</small></button>' % (tab_icon("all"), esc(ex(lang, "cats", "all")), len(PLACES) + 1)
    tabs += "".join('<button type="button" aria-pressed="false" data-c="%s">%s%s <small>%d</small></button>' % (c, tab_icon(c), esc(ex(lang, "cats", c)), sum(p["cat"] == c for p in PLACES)) for c in cats)
    tabs += '<button type="button" aria-pressed="false" data-c="car">%s%s <small>1</small></button>' % (tab_icon("car"), esc(CAR.get(lang, CAR["en"])[0]))
    grid = "".join(card(p, lang, "%s/" % p["slug"], img) for p in PLACES) + car_card(lang, img)
    return """<main id="main" class="pli">
<header class="pli-top">
  <div class="crumbs"><a href="%s">%s</a></div>
  <h1>%s</h1>
  <p>%s</p>
</header>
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
