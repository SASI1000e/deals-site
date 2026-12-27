"""Partner businesses on Rhodes: /places/<slug>/ (English), /he/places/<slug>/ and /de/places/<slug>/.

Every partner is labelled "Partner" (they are commercial partners of Rhodes Travellers), and every link to them is
rel="sponsored". Links to their own websites carry UTM tags so the business can see visits from this site.
Facts (address, phone, hours) come from each business's own website; descriptions are ours.
"""
import html
import json
import os
from urllib.parse import quote, urlencode

import rhodes_articles as RA

esc = lambda s: html.escape(str(s), quote=True)
UTM = "utm_source=rhodestravelers&utm_medium=referral&utm_campaign=partner"

AREA = {"ialyssos": {"en": "Ialyssos", "he": "איאליסוס", "de": "Ialyssos", "el": "Ιαλυσός", "hu": "Ialüszosz"},
        "ixia": {"en": "Ixia", "he": "איקסיה", "de": "Ixia", "el": "Ιξιά", "hu": "Ixia"}}

PLACES = [
    {
        "slug": "el-greco", "name": "El Greco", "area": "ixia", "type": "Restaurant", "cuisine": "Greek", "kind": "restaurant", "cat": "food",
        "hl": ["greek_food", "dancing", "family", "veg_gf", "every_day", "local"],
        "address": "Ialisou 477, Ialysos 851 01, Rhodes, Greece", "phone": "+30 2241 092867",
        "hours": "11:00-23:30", "schema_hours": "Mo-Su 11:00-23:30",
        "site": "https://el-greco-f2b33256.base44.app/", "photos": 8,
        "tiktok": "https://www.tiktok.com/@el.greco.ixia.rho", "facebook": "https://www.facebook.com/profile.php?id=100057520865951",
        "videos": ["tt:7670874007356378390", "tt:7668822919786646806", "tt:7665837371073629463", "tt:7683523578955844886", "tt:7663869720050830614", "tt:7639992228634479894", "tt:7527777637960387862", "tt:7675439184441740546"], "pair": ["d1", "d2"], "gallery": ["d1", 0, "d2", 1, 2, 3, 4, 5, 6, 7],
        "text": {
            "en": ("A Greek restaurant in Ixia", "El Greco is a Greek restaurant on Ialisou Street in Ixia, on the north-west coast a short drive from Rhodes Town. The kitchen cooks traditional Greek dishes from family recipes, with fresh local ingredients. It is a family-run restaurant. The menu has meat and seafood dishes, plus vegetarian, vegan and gluten-free options.", "Open every day from 11:00 to 23:30, so it works for a late breakfast, a long lunch or dinner. There is Greek music and dancing, and guests join in the traditional plate smashing."),
            "he": ("מסעדה יוונית באיקסיה", "El Greco היא מסעדה יוונית ברחוב איאליסו באיקסיה, בחוף הצפון-מערבי, נסיעה קצרה מהעיר רודוס. המטבח מבשל מנות יווניות מסורתיות לפי מתכונים משפחתיים, עם חומרי גלם מקומיים טריים. זו מסעדה משפחתית. בתפריט יש מנות בשר ופירות ים, וגם אפשרויות צמחוניות, טבעוניות וללא גלוטן.", "פתוחה כל יום מ-11:00 עד 23:30, כך שהיא מתאימה לארוחת בוקר מאוחרת, לצהריים ארוכים או לארוחת ערב. יש מוזיקה יוונית וריקודים, והאורחים מצטרפים לשבירת הצלחות המסורתית."),
            "de": ("Griechisches Restaurant in Ixia", "El Greco ist ein griechisches Restaurant in der Ialisou-Straße in Ixia, an der Nordwestküste, nur eine kurze Fahrt von Rhodos-Stadt entfernt. Die Küche kocht traditionelle griechische Gerichte nach Familienrezepten, mit frischen Zutaten aus der Region. Das Restaurant ist familiengeführt. Auf der Karte stehen Fleisch- und Meeresfrüchtegerichte sowie vegetarische, vegane und glutenfreie Optionen.", "Täglich von 11:00 bis 23:30 Uhr geöffnet – für ein spätes Frühstück, ein langes Mittagessen oder das Abendessen. Es gibt griechische Musik und Tanz, und die Gäste machen beim traditionellen Tellerzerschlagen mit."),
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
            "en": ("Chinese and sushi restaurant in Ixia, Rhodes", "Golden Fish is a Chinese restaurant in Ixia, on the north-west coast close to Rhodes Town, with a big choice of sushi alongside the Chinese kitchen. Sushi platters are made for sharing with family and friends, and the evening ends with the house cocktails.", "Open every day from 17:00 to 01:00. To book a table, call ahead."),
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


# shorter subtitle on the Recommended page (replaces index_lede from the extra_<lang>.json files)
INDEX_LEDE = {
    "en": "Where to eat, drink and relax on Rhodes – with photos, videos and directions.",
    "he": "איפה לאכול, לשתות ולהירגע ברודוס – עם תמונות, סרטונים והוראות הגעה.",
    "de": "Wo man auf Rhodos isst, trinkt und entspannt – mit Fotos, Videos und Wegbeschreibung.",
    "fr": "Où manger, boire et se détendre à Rhodes – avec photos, vidéos et itinéraires.",
    "it": "Dove mangiare, bere e rilassarsi a Rodi – con foto, video e indicazioni.",
    "es": "Dónde comer, beber y relajarse en Rodas – con fotos, vídeos y cómo llegar.",
    "nl": "Waar je op Rhodos eet, drinkt en ontspant – met foto's, video's en routebeschrijving.",
    "sv": "Var du äter, dricker och kopplar av på Rhodos – med bilder, videor och vägbeskrivning.",
    "no": "Hvor du spiser, drikker og slapper av på Rhodos – med bilder, videoer og veibeskrivelse.",
    "da": "Hvor du spiser, drikker og slapper af på Rhodos – med billeder, videoer og rutevejledning.",
    "fi": "Missä syödä, juoda ja rentoutua Rodoksella – kuvat, videot ja reittiohjeet.",
    "pl": "Gdzie zjeść, wypić i odpocząć na Rodos – ze zdjęciami, filmami i wskazówkami dojazdu.",
    "cs": "Kde se najíst, napít a odpočinout si na Rhodu – s fotkami, videi a navigací.",
    "hu": "Hol egyél, igyál és pihenj Rodoszon – fotókkal, videókkal és útvonaltervvel.",
    "el": "Πού να φάτε, να πιείτε και να χαλαρώσετε στη Ρόδο – με φωτογραφίες, βίντεο και οδηγίες."
}
for _l, _t in INDEX_LEDE.items():
    EX.setdefault(_l, {})["index_lede"] = _t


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
  .pl-trip { max-width: 1000px; margin: 48px auto 0; padding: 22px 24px 16px; border-radius: 14px; background: #fff; color: #10304a; box-shadow: 0 0 0 1px rgba(16,48,74,.12), 0 6px 22px rgba(16,48,74,.08); }
  .pl-trip h2 { margin: 0 0 14px; font: 700 21px var(--display, Georgia, serif); color: #0b4f80; }
  .pl-trip-g { display: grid; gap: 10px; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); }
  .pl-trip a { display: flex; align-items: center; gap: 12px; padding: 13px 14px; border-radius: 12px; background: #eef6fa; color: #10304a; text-decoration: none; transition: transform .15s, background .15s; }
  .pl-trip a:hover { background: #e1eff7; transform: translateY(-2px); }
  .pl-trip svg { flex: none; width: 30px; height: 30px; fill: none; stroke: #0b4f80; stroke-width: 1.7; stroke-linecap: round; stroke-linejoin: round; }
  .pl-trip b { display: block; font-size: 16px; line-height: 1.25; } .pl-trip small { display: block; font-size: 13px; color: #44606f; margin-top: 2px; }
  .pl-trip p { margin: 12px 2px 0; font-size: 12px; color: #6a7d88; }
  main > .pl-trip { margin-left: 20px; margin-right: 20px; }
  @media (min-width: 1040px) { main > .pl-trip { margin-left: auto; margin-right: auto; } }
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
  .gf-hero > .gf-in { display: grid; grid-template-columns: minmax(0, 1fr) auto; align-items: center; gap: 40px; padding-top: 70px; padding-bottom: 70px; }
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
  .gf-foot .plc, .rk-foot .plc { background: rgba(255,255,255,.04); border-color: rgba(255,255,255,.1); box-shadow: none; }
  .gf-foot .plc-hl i, .rk-foot .plc-hl i, .gf-foot .plc-go, .rk-foot .plc-go { background: rgba(255,255,255,.08); color: rgba(255,255,255,.85); }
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
    .gf-hero > .gf-in { grid-template-columns: 1fr; text-align: center; justify-items: center; padding-top: 96px; }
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
  .plc-grid { display: flex; flex-wrap: wrap; justify-content: center; gap: 22px; }
  .plc { display: flex; flex-direction: column; text-decoration: none; color: #1E2630; flex: 0 1 calc((100% - 44px) / 3); min-width: 0;
    background: #fff; border: 1px solid rgba(30,38,48,.07); border-radius: 22px; padding: 8px; box-shadow: 0 1px 2px rgba(20,30,45,.05);
    transition: transform .3s cubic-bezier(.2,.8,.3,1), box-shadow .3s, border-color .3s; }
  .plc:hover { transform: translateY(-4px); box-shadow: 0 22px 44px -22px rgba(14,42,71,.4); border-color: rgba(30,38,48,.1); }
  .plc:focus-visible { outline: 3px solid var(--aegean, #0E2A47); outline-offset: 3px; }
  @media (max-width: 960px) { .plc { flex-basis: calc((100% - 22px) / 2); } }
  @media (max-width: 600px) { .plc { flex-basis: 100%; } }
  .plc[hidden] { display: none; }
  .plc-img { position: relative; display: block; aspect-ratio: 16 / 11; border-radius: 15px; overflow: hidden; background: #E6E1D8; }
  .plc-img > img:first-child { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .6s cubic-bezier(.2,.8,.3,1); }
  .plc:hover .plc-img > img:first-child { transform: scale(1.05); }
  .plc-img .pl-tag { position: absolute; top: 10px; inset-inline-start: 10px; background: rgba(255,255,255,.9); color: #1E2630; font-size: 10.5px; font-weight: 600; letter-spacing: .01em;
    padding: 3px 9px; -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); }
  .plc-b { display: flex; flex-direction: column; gap: 12px; padding: 14px 10px 8px; flex: 1; }
  .plc-hd { display: flex; align-items: center; gap: 12px; min-width: 0; }
  .plc-b .plc-logo { flex: none; width: 44px; height: 44px; border-radius: 50%; object-fit: cover; background: #fff; box-shadow: 0 0 0 1px rgba(30,38,48,.1), 0 3px 8px rgba(20,30,45,.12); }
  .plc-t { display: flex; flex-direction: column; gap: 2px; min-width: 0; }
  .plc-b b { font-family: var(--display); font-weight: 400; font-size: 24px; line-height: 1.1; color: #1E2630; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .plc-kind { font-size: 13.5px; color: #6A7280; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .plc-hl { display: flex; flex-wrap: wrap; gap: 6px; }
  .plc-hl i { font-style: normal; font-size: 12.5px; line-height: 1; color: #3A4350; background: #F3F0EA; border-radius: 99px; padding: 7px 10px; }
  .plc-meta { margin-top: auto; padding-top: 12px; border-top: 1px solid #EFEAE2; font-size: 13.5px; color: #4A5260; display: flex; align-items: center; justify-content: space-between; gap: 10px; }
  .plc-h { display: inline-flex; align-items: center; gap: 6px; }
  .plc-h svg { fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; opacity: .7; }
  .plc-go { flex: none; display: grid; place-items: center; width: 34px; height: 34px; border-radius: 50%; background: #F3F0EA; color: #1E2630; transition: background .25s, color .25s, transform .25s; }
  .plc-go svg { fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
  [dir="rtl"] .plc-go svg { transform: scaleX(-1); }
  .plc:hover .plc-go { background: var(--aegean, #0E2A47); color: #fff; transform: translateX(2px); }
  [dir="rtl"] .plc:hover .plc-go { transform: translateX(-2px); }
  /* index page */
  .pli { background: #FBF9F5; color: #1E2630; }
  .pli-top { max-width: 1100px; margin: 0 auto; padding: clamp(14px, 3vw, 34px) 20px 6px; text-align: center; }
  .pli-top .crumbs { font-size: 14px; color: #6A7280; }
  .pli-top .crumbs a { color: #6A7280; }
  .pli-top h1 { font-family: var(--display); font-weight: 400; font-size: clamp(32px, 5vw, 64px); line-height: 1.05; margin: 8px 0 10px; color: #1E2630; }
  .pli-top p { font-family: var(--display); color: #3A4350; font-size: clamp(15.5px, 1.6vw, 21px); line-height: 1.4; margin: 0 auto; max-width: 62ch; }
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
    .pl-dock { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; position: fixed; left: 12px; right: 12px; bottom: calc(12px + env(safe-area-inset-bottom)); z-index: 60; transform: translateY(calc(100% + 28px)); opacity: 0; pointer-events: none; transition: transform .25s ease, opacity .25s ease; }
    .pl-dock.on { transform: none; opacity: 1; pointer-events: auto; }
    .pl-dock a { justify-content: center; box-shadow: 0 10px 30px rgba(0,0,0,.3); }
    .pl .pl-dock .btn-bloom { background: var(--p-acc); color: var(--p-acc-ink); border-color: var(--p-acc); }
    body:has(.pl-dock.on) .rt-a11y-btn { bottom: 84px !important; }
  }
  @media (prefers-reduced-motion: reduce) { .pl-gal img { transition: none; } }

  /* Interactive cover on the Recommended page */
  .pcv { position: relative; max-width: 1500px; margin: 8px auto 26px; padding: 0 20px; direction: ltr; }
  .pcv-scroll { border-radius: 22px; overflow: hidden; box-shadow: 0 18px 50px -24px rgba(20,40,60,.45); }
  .pcv-in { position: relative; aspect-ratio: 2 / 1; overflow: hidden; }
  .pcv-art, .pcv-kb { position: absolute; inset: 0; }
  .pcv-kb { animation: pcvKb 26s ease-in-out infinite alternate; transform-origin: 55% 55%; }
  .pcv.on .pcv-kb { animation-play-state: paused; }
  @keyframes pcvKb { from { transform: scale(1) translate(0, 0); } to { transform: scale(1.07) translate(-1.2%, -.8%); } }
  .pcv-kb > img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; }
  .pcv-spot { position: absolute; inset: 0; z-index: 3; pointer-events: none; opacity: 0; transition: opacity .35s;
    background: radial-gradient(circle at var(--x, 50%) var(--y, 50%), transparent 0, transparent 9%, rgba(8,22,36,.42) 26%); }
  .pcv.on .pcv-spot { opacity: 1; }
  .pcv-dot { position: absolute; z-index: 5; --c: #22D3EE; transform: translate(-17px, -50%); display: inline-flex; align-items: center; gap: 7px; text-decoration: none; color: #fff;
    animation: pcvIn .5s cubic-bezier(.2,.8,.3,1.3) both; animation-delay: calc(var(--n) * 90ms + 250ms); transition: opacity .25s; }
  .pcv-dot[data-t="food"] { --c: #FFB547; } .pcv-dot[data-t="night"] { --c: #FF4FD8; } .pcv-dot[data-t="beach"] { --c: #22D3EE; }
  .pcv-dot[data-t="car"] { --c: #7CFF6B; } .pcv-dot[data-t="guide"] { --c: #FFE066; }
  .pcv-dot .core { position: relative; width: 34px; height: 34px; flex: none; border-radius: 50%; display: grid; place-items: center; color: #fff;
    background: radial-gradient(circle at 35% 30%, rgba(255,255,255,.45), rgba(10,25,45,.55) 60%); -webkit-backdrop-filter: blur(6px) saturate(1.6); backdrop-filter: blur(6px) saturate(1.6);
    box-shadow: 0 0 0 1px rgba(255,255,255,.55) inset, 0 0 16px -2px var(--c), 0 6px 14px rgba(0,0,0,.35); transition: transform .35s cubic-bezier(.2,1.5,.4,1); }
  .pcv-dot .core svg { width: 15px; height: 15px; fill: none; stroke: currentColor; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
  .pcv-dot .core svg.brand { position: relative; z-index: 1; width: 100%; height: 100%; stroke: none; }
  .pcv-dot .core::before { content: ""; position: absolute; inset: -4px; border-radius: 50%;
    background: conic-gradient(from 0deg, var(--c), transparent 35%, #fff 50%, transparent 65%, var(--c));
    -webkit-mask: radial-gradient(farthest-side, transparent calc(100% - 2.5px), #000 calc(100% - 2px)); mask: radial-gradient(farthest-side, transparent calc(100% - 2.5px), #000 calc(100% - 2px));
    animation: pcvSpin 3.2s linear infinite; }
  .pcv-dot .core::after { content: ""; position: absolute; inset: -4px; border-radius: 50%; border: 1.5px solid var(--c); animation: pcvPing 2.6s ease-out infinite; }
  .pcv-dot .lab { padding: 5px 10px; border-radius: 11px; font: 600 12px/1.15 var(--sans, system-ui); white-space: nowrap; background: rgba(8,20,38,.62);
    -webkit-backdrop-filter: blur(10px) saturate(1.5); backdrop-filter: blur(10px) saturate(1.5); border: 1px solid rgba(255,255,255,.28); box-shadow: 0 6px 16px rgba(0,0,0,.3); transition: border-color .3s, box-shadow .3s; }
  .pcv-dot .sub { display: block; font-weight: 500; font-size: 10.5px; opacity: .85; max-height: 0; max-width: 0; overflow: hidden; transition: max-height .3s, max-width .3s; }
  .pcv-dot:hover .core, .pcv-dot.act .core, .pcv-dot:focus-visible .core { transform: scale(1.16); }
  .pcv-dot:hover .lab, .pcv-dot.act .lab, .pcv-dot:focus-visible .lab { border-color: var(--c); box-shadow: 0 0 0 1px var(--c), 0 0 20px -4px var(--c); }
  .pcv-dot:hover .sub, .pcv-dot.act .sub, .pcv-dot:focus-visible .sub { max-height: 18px; max-width: 260px; }
  .pcv-dot:focus-visible { outline: none; } .pcv-dot:focus-visible .core { outline: 3px solid #fff; outline-offset: 3px; }
  .pcv-dot.act, .pcv-dot:hover { z-index: 6; }
  .pcv.on .pcv-dot:not(.act) { opacity: .5; }
  .pcv.vid-on .pcv-dot:not(.act) { opacity: 0; pointer-events: none; }   /* nothing covers the plate smashing while the El Greco video is open */
  @keyframes pcvSpin { to { transform: rotate(360deg); } }
  @keyframes pcvPing { 0% { transform: scale(.9); opacity: .9; } 80%, 100% { transform: scale(1.7); opacity: 0; } }
  @keyframes pcvIn { from { opacity: 0; transform: translate(-17px, -50%) scale(.4); } }
  .pcv-hint { position: absolute; z-index: 3; left: 50%; bottom: 14px; transform: translateX(-50%); background: rgba(20,30,40,.72); color: #fff;
    font: 500 14px/1 var(--sans, system-ui); padding: 9px 16px; border-radius: 99px; white-space: nowrap; pointer-events: none; transition: opacity .4s; backdrop-filter: blur(6px); }
  .pcv.seen .pcv-hint { opacity: 0; }
  .pcv-pop { position: absolute; z-index: 6; width: 268px; background: #fff; color: #1E2630; border-radius: 18px; overflow: hidden;
    box-shadow: 0 24px 60px -18px rgba(10,25,40,.55); opacity: 0; visibility: hidden; transform: translateY(8px) scale(.97);
    transition: opacity .2s, transform .25s cubic-bezier(.2,.8,.3,1.2), visibility 0s .25s; text-align: start; }
  .pcv-pop.show { opacity: 1; visibility: visible; transform: none; transition: opacity .2s, transform .25s cubic-bezier(.2,.8,.3,1.2); }
  .pcv-pop-img { position: relative; height: 128px; background: #DDE6EA center / cover no-repeat; }
  .pcv-pop-logo { position: absolute; z-index: 3; right: 10px; bottom: -18px; width: 40px; height: 40px; border-radius: 11px; background: #fff; object-fit: contain; box-shadow: 0 4px 12px rgba(0,0,0,.2); }
  .pcv-pop-b { padding: 13px 15px 15px; display: grid; gap: 3px; }
  .pcv-pop-b b { font: 400 21px/1.1 var(--display); padding-right: 40px; }
  .pcv-pop-b span { font-size: 13px; color: #6A7280; }
  .pcv-pop-b em { font-style: normal; font-size: 13px; color: #3A4350; line-height: 1.4; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
  .pcv-pop-b a { margin-top: 8px; justify-self: start; background: #1A8FB8; color: #fff; text-decoration: none; font-weight: 600; font-size: 14px; padding: 8px 15px; border-radius: 99px; }
  .pcv-reel { position: absolute; inset: 0; overflow: hidden; }
  .pcv-reel img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: 50% 38%; opacity: 0; transform: scale(1.14); transition: opacity .6s, transform 2.6s linear; }
  .pcv-reel img.on { opacity: 1; transform: scale(1); }
  .pcv-reel::after { content: ""; position: absolute; inset: 0; background: linear-gradient(rgba(0,0,0,.35), transparent 30%); }
  .pcv-bars { position: absolute; z-index: 2; left: 8px; right: 8px; top: 8px; display: flex; gap: 3px; }
  .pcv-bars i { flex: 1; height: 3px; border-radius: 2px; background: rgba(255,255,255,.4); overflow: hidden; }
  .pcv-bars b { display: block; height: 100%; width: 0; background: #fff; }
  .pcv-bars .done b { width: 100%; } .pcv-bars .run b { width: 100%; transition: width 1.8s linear; }
  .pcv-pop-b a:hover { background: #12708F; }
  .pcv-pop-x { display: none; }

  /* video card: some spots open a short vertical video from the business instead of the photo preview */
  .pcv-vc { position: absolute; z-index: 6; width: 228px; border-radius: 22px; overflow: hidden; background: #0E1A2B; box-shadow: 0 26px 56px -18px rgba(0,0,0,.65), 0 0 0 3px #fff;
    opacity: 0; visibility: hidden; transform: translateY(8px) scale(.97); transition: opacity .2s, transform .25s cubic-bezier(.2,.8,.3,1.2), visibility 0s .25s; }
  .pcv-vc.show { opacity: 1; visibility: visible; transform: none; transition: opacity .2s, transform .25s cubic-bezier(.2,.8,.3,1.2); }
  .pcv-vc-scr { position: relative; aspect-ratio: 9 / 16; background: #0E1A2B center / cover no-repeat; }
  .pcv-vc video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0; transition: opacity .35s; }
  .pcv-vc video.on { opacity: 1; }
  .pcv-vc-scr::after { content: ""; position: absolute; z-index: 1; inset: 0; pointer-events: none; background: linear-gradient(rgba(0,0,0,.28), transparent 16%, transparent 70%, rgba(5,12,22,.7)); }
  .pcv-vc .pcv-bars { z-index: 3; direction: ltr; }
  .pcv-vc-go { position: absolute; z-index: 3; left: 50%; bottom: 10px; transform: translateX(-50%); white-space: nowrap; padding: 5px 11px; border-radius: 99px;
    background: rgba(255,255,255,.94); color: #1F5FAD; font-weight: 700; font-size: 12px; text-decoration: none; box-shadow: 0 6px 16px rgba(0,0,0,.3); }
  .pcv-vc-go:hover { background: #fff; }
  .pcv-vc-360 { position: absolute; z-index: 3; left: 10px; right: 10px; bottom: 44px; display: flex; align-items: center; justify-content: center; gap: 6px; padding: 8px 10px; border-radius: 12px;
    background: linear-gradient(135deg, #0B4F80, #3F9AD6); color: #fff; font-weight: 700; font-size: 13px; line-height: 1.2; text-align: center; text-decoration: none; box-shadow: 0 8px 20px rgba(0,0,0,.35); }
  .pcv-vc-360[hidden] { display: none; }
  .pcv-vc-360 svg { width: 22px; height: 22px; flex: none; }
  .pcv-vc-360:hover { filter: brightness(1.08); }
  .pcv-vc.has360 .pcv-vc-cr { bottom: 92px; }
  .pli-360 { display: inline-flex; align-items: center; gap: 8px; margin: 14px auto 4px; padding: 10px 20px; border-radius: 999px; background: linear-gradient(135deg, #0B4F80, #3F9AD6);
    color: #fff !important; font-weight: 700; font-size: 16px; text-decoration: none; box-shadow: 0 6px 18px rgba(11,79,128,.28); font-family: var(--sans, system-ui); }
  .pli-360 svg { width: 26px; height: 26px; }
  .pli-360:hover { filter: brightness(1.08); }
  .pcv-vc-scr > img.pic { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0; transition: opacity .6s; transform-origin: var(--o, 50% 50%); }
  .pcv-vc-scr > img.pic.on { opacity: 1; animation: pcvKen 6s ease-out both; }
  @keyframes pcvKen { from { transform: scale(1.02); } to { transform: scale(1.14); } }
  .pcv-vc-cr { position: absolute; z-index: 3; left: 8px; right: 8px; bottom: 42px; font: 500 9px/1.2 var(--sans, system-ui); color: rgba(255,255,255,.78); text-align: center; text-shadow: 0 1px 2px rgba(0,0,0,.6); }
  .pcv-vc-cr:empty { display: none; }
  .pcv-vc-x { display: none; position: absolute; z-index: 4; top: 16px; inset-inline-end: 10px; width: 30px; height: 30px; border: 0; border-radius: 50%; background: rgba(0,0,0,.45); color: #fff; font-size: 15px; cursor: pointer; }
  .pcv.vid-on .pcv-opa { display: none; }
  .pcv.vid-on .pcv-sushi, .pcv.vid-on .pcv-dish, .pcv.vid-on .pcv-steam, .pcv.vid-on .pcv-snap { display: none; }   /* Da Romeo, Golden Fish, IXIA Beach: only the video, no photos around it */
  /* ouzo glass on the cover: ice bobs, bubbles rise, water pours in and the ouzo clouds (louche), drops run down the glass */
  .pcv-ouzo { position: absolute; z-index: 2; left: 62.2%; top: 49.6%; width: 2.9%; height: 12.2%; pointer-events: none; container-type: size; }
  .pcv-ouzo .ic { position: absolute; top: 25%; width: 34%; aspect-ratio: 1; border-radius: 18%; background: linear-gradient(135deg, rgba(255,255,255,.95), rgba(214,236,250,.55) 60%, rgba(255,255,255,.8));
    box-shadow: inset 0 0 0 1px rgba(255,255,255,.9), 0 1px 2px rgba(80,110,140,.35); animation: ozIce 3.2s ease-in-out infinite; }
  .pcv-ouzo .ic.a { left: 14%; } .pcv-ouzo .ic.b { left: 50%; animation-delay: -1.6s; width: 30%; }
  @keyframes ozIce { 0%, 100% { transform: translateY(0) rotate(-8deg); } 50% { transform: translateY(5%) rotate(10deg); } }
  .pcv-ouzo .bu { position: absolute; bottom: 10%; width: 7%; aspect-ratio: 1; border-radius: 50%; border: 1px solid rgba(255,255,255,.9); background: rgba(255,255,255,.35); opacity: 0; animation: ozBub 2.6s ease-in infinite; }
  .pcv-ouzo .bu:nth-of-type(3) { left: 28%; } .pcv-ouzo .bu:nth-of-type(4) { left: 55%; animation-delay: -.9s; } .pcv-ouzo .bu:nth-of-type(5) { left: 74%; animation-delay: -1.7s; width: 5%; } .pcv-ouzo .bu:nth-of-type(6) { left: 40%; animation-delay: -2.2s; width: 5%; }
  @keyframes ozBub { 0% { opacity: 0; transform: translateY(0); } 15% { opacity: 1; } 85% { opacity: 1; } 100% { opacity: 0; transform: translateY(-560%); } }
  .pcv-ouzo .st { position: absolute; left: 46%; top: -60%; width: 8%; height: 0; border-radius: 99px; background: linear-gradient(rgba(220,240,255,.2), rgba(230,245,255,.95)); animation: ozPour 7s ease-in infinite; }
  @keyframes ozPour { 0%, 55% { top: -60%; height: 0; opacity: 0; } 58% { opacity: 1; height: 30%; } 70% { top: -60%; height: 88%; opacity: 1; } 76% { top: 20%; height: 0; opacity: .6; } 77%, 100% { opacity: 0; height: 0; } }
  .pcv-ouzo .cl { position: absolute; left: 8%; right: 8%; top: 30%; bottom: 8%; border-radius: 10% 10% 22% 22%; opacity: 0;
    background: radial-gradient(circle at 50% 10%, #fff 0 18%, rgba(255,255,255,.75) 35%, rgba(248,246,236,0) 70%); animation: ozCloud 7s ease-out infinite; }
  @keyframes ozCloud { 0%, 64% { opacity: 0; transform: scale(.3) rotate(0); } 72% { opacity: 1; } 92% { opacity: .9; transform: scale(1.15) rotate(160deg); } 100% { opacity: 0; transform: scale(1.2) rotate(200deg); } }
  .pcv-ouzo .dr { position: absolute; width: 5%; height: 6%; border-radius: 50% 50% 50% 50% / 65% 65% 35% 35%; background: rgba(255,255,255,.85); box-shadow: 0 0 2px rgba(120,160,200,.6); animation: ozDrip 5s ease-in infinite; }
  .pcv-ouzo .dr.a { left: 4%; top: 22%; } .pcv-ouzo .dr.b { right: 6%; top: 34%; animation-delay: -2.5s; }
  @keyframes ozDrip { 0%, 40% { transform: translateY(0); opacity: 0; } 45% { opacity: 1; } 95% { transform: translateY(900%); opacity: 1; } 100% { transform: translateY(900%); opacity: 0; } }
  .pcv-ouzo .sh { position: absolute; inset: 2% 4%; overflow: hidden; border-radius: 6%; }
  .pcv-ouzo .sh::after { content: ""; position: absolute; top: -20%; bottom: -20%; width: 35%; left: -60%; background: linear-gradient(90deg, transparent, rgba(255,255,255,.75), transparent); transform: skewX(-14deg); animation: ozShine 4.5s ease-in-out infinite; }
  @keyframes ozShine { 0%, 70% { left: -60%; } 100% { left: 130%; } }
  .pcv.vid-on .pcv-ouzo .st, .pcv.vid-on .pcv-ouzo .cl { animation-duration: 3.5s; }
  @media (prefers-reduced-motion: reduce) { .pcv-ouzo * , .pcv-ouzo .sh::after { animation: none !important; } }
  @media (max-width: 900px) {
    .pcv { padding: 0; margin: 4px 0 22px; }
    .pcv-scroll { border-radius: 0; overflow: hidden; }   /* the whole picture fits the screen width: nothing to scroll */
    .pcv-in { width: 125%; margin-left: -6.25%; height: auto; aspect-ratio: 2 / 1; }   /* a bigger picture: shows 5%–85% of it, where all the spots are */
    .pcv-dot { transform: translate(-12px, -50%); } .pcv-dot .core { width: 24px; height: 24px; } .pcv-dot .core svg { width: 12px; height: 12px; } .pcv-dot .lab { display: none; } .pcv-dot.act .lab { display: block; }
    .pcv-hint { font-size: 12px; padding: 6px 12px; bottom: 8px; }
    .pcv-pop { position: fixed; z-index: 100000; left: 12px !important; right: 12px; top: auto !important; bottom: 12px; width: auto; display: grid; grid-template-columns: 112px 1fr; }
    .pcv-pop-img { height: auto; min-height: 140px; }
    .pcv-pop-logo { right: auto; left: 8px; bottom: 8px; width: 34px; height: 34px; border-radius: 9px; }
    .pcv-pop-b { padding: 14px 40px 14px 14px; }
    .pcv-pop-b b { font-size: 21px; }
    .pcv-pop-b em { display: none; }
    .pcv-pop-x { display: block; position: absolute; top: 6px; right: 6px; width: 34px; height: 34px; border: 0; border-radius: 50%; background: #F1EEE8; font-size: 18px; color: #3A4350; cursor: pointer; }
    .pcv-vc { position: fixed; z-index: 100000; left: 50% !important; top: auto !important; bottom: 12px; width: min(228px, calc((100svh - 40px) * 9 / 16)); transform: translate(-50%, 20px); }
    .pcv-vc.show { transform: translate(-50%, 0); } .pcv-vc-x { display: block; }
  }

  /* living scene: deer, gulls, butterflies */
  .pcv-kb > .pcv-deer, .pcv-kb > .pcv-gull, .pcv-kb > .pcv-fly, .pcv-kb > .pcv-bf { position: absolute; z-index: 1; pointer-events: none; }
  .pcv-deer { left: 86.08%; top: 3.906%; width: 7.715%; transform-origin: 50% 97%; animation: pcvDeer 9s ease-in-out infinite; }
  .pcv-deer img, .pcv-gull img, .pcv-fly img { display: block; width: 100%; height: auto; }
  @keyframes pcvDeer { 0%, 52%, 100% { transform: rotate(0); } 60%, 68% { transform: rotate(-2.4deg); } 76% { transform: rotate(.9deg); } 84% { transform: rotate(0); } }
  .pcv-gull { left: 76.66%; top: 3.32%; width: 6.006%; animation: pcvSoarX 11s ease-in-out infinite alternate; }
  .pcv-gull img { animation: pcvSoarY 7s ease-in-out infinite alternate; }
  @keyframes pcvSoarX { to { transform: translateX(-140%); } }
  @keyframes pcvSoarY { from { transform: translateY(0) rotate(-3deg); } to { transform: translateY(70%) rotate(5deg); } }
  .pcv-fly { left: -6%; top: 8%; width: 3.4%; animation: pcvCross 38s linear infinite; }
  .pcv-fly.b { top: 15%; width: 2.3%; animation-duration: 52s; animation-delay: -30s; }
  .pcv-fly img { animation: pcvFlap .55s ease-in-out infinite alternate; transform-origin: 50% 60%; }
  @keyframes pcvCross { 0% { transform: translate(0, 0); } 50% { transform: translate(1600%, 60%); } 100% { transform: translate(3300%, -20%); } }
  @keyframes pcvFlap { to { transform: scaleY(.6) translateY(6%); } }
  .pcv-bf { width: 2.3%; filter: drop-shadow(0 2px 2px rgba(0,0,0,.35)); }
  .pcv-bf svg { display: block; width: 100%; height: auto; overflow: visible; }
  .pcv-bf .wl, .pcv-bf .wr { transform-box: fill-box; animation: pcvWing .22s ease-in-out infinite alternate; }
  .pcv-bf .wl { transform-origin: right center; } .pcv-bf .wr { transform-origin: left center; }
  @keyframes pcvWing { to { transform: scaleX(.25); } }
  .pcv-bf.a { left: 15%; top: 38%; animation: pcvBfA 15s ease-in-out infinite; }
  .pcv-bf.b { left: 22%; top: 62%; animation: pcvBfB 12s ease-in-out infinite; }
  .pcv-bf.c { left: 9%; top: 72%; width: 1.9%; animation: pcvBfA 18s ease-in-out infinite reverse; }
  .pcv-bf.d { left: 30%; top: 20%; width: 1.8%; animation: pcvBfB 16s ease-in-out infinite reverse; animation-delay: -6s; }
  @keyframes pcvBfA { 0%, 100% { transform: translate(0, 0) rotate(-10deg); } 25% { transform: translate(320%, -180%) rotate(15deg); } 50% { transform: translate(560%, 90%) rotate(-5deg); } 75% { transform: translate(220%, 260%) rotate(20deg); } }
  @keyframes pcvBfB { 0%, 100% { transform: translate(0, 0) rotate(8deg); } 30% { transform: translate(-300%, -240%) rotate(-12deg); } 60% { transform: translate(260%, -120%) rotate(10deg); } 80% { transform: translate(120%, 140%) rotate(-6deg); } }
  /* pictures that appear when a business is chosen */

  /* Rock Island: live TV */
  .pcv-tv { left: 33%; top: 3%; width: 17%; aspect-ratio: 4 / 3; padding: .45%; border-radius: 10px; background: #121212;
    box-shadow: 0 0 0 2px #2b2b2b, 0 0 34px -4px #FF2D55, 0 18px 30px -12px rgba(0,0,0,.6); transform: translateY(40%) scale(.3) rotate(-4deg); transform-origin: 90% 100%; }
  .pcv-tv.in { opacity: 1; transform: rotate(-4deg); }
  .pcv-scr { position: relative; display: block; width: 100%; height: 100%; overflow: hidden; border-radius: 6px; background: #000; }
  .pcv-scr img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0; animation: pcvCut4 6s linear infinite paused; }
  .pcv-scr::after { content: ""; position: absolute; inset: 0; background: repeating-linear-gradient(0deg, rgba(0,0,0,.16) 0 1px, transparent 1px 3px); pointer-events: none; }
  .pcv-fx.in .pcv-scr img { animation-play-state: running; }
  .pcv-scr img:nth-child(2) { animation-delay: 1.5s; } .pcv-scr img:nth-child(3) { animation-delay: 3s; } .pcv-scr img:nth-child(4) { animation-delay: 4.5s; }
  .pcv-scr.c3 img { animation-name: pcvCut3; animation-duration: 4.5s; }
  @keyframes pcvCut4 { 0% { opacity: 0; transform: scale(1.14); } 3% { opacity: 1; } 25% { opacity: 1; transform: scale(1); } 28%, 100% { opacity: 0; } }
  @keyframes pcvCut3 { 0% { opacity: 0; transform: scale(1.12); } 4% { opacity: 1; } 33% { opacity: 1; transform: scale(1); } 37%, 100% { opacity: 0; } }
  .pcv-live { position: absolute; left: 7%; top: 8%; background: #E0112B; color: #fff; font: 800 clamp(7px, .75vw, 11px)/1 var(--sans, system-ui); letter-spacing: .08em; padding: 3px 6px; border-radius: 3px; animation: pcvBlink 1s steps(2) infinite; }
  @keyframes pcvBlink { 50% { opacity: .55; } }
  .pcv-eq { position: absolute; right: 7%; bottom: 8%; height: 20%; display: flex; gap: 2px; align-items: flex-end; }
  .pcv-eq i { width: 3px; height: 30%; background: #fff; border-radius: 1px; animation: pcvEq .45s ease-in-out infinite alternate; }
  .pcv-eq i:nth-child(2) { animation-duration: .3s; } .pcv-eq i:nth-child(3) { animation-duration: .52s; } .pcv-eq i:nth-child(4) { animation-duration: .36s; } .pcv-eq i:nth-child(5) { animation-duration: .6s; }
  @keyframes pcvEq { to { height: 100%; } }
  /* Rock Island's own clips play on the TV itself, with a coloured equalizer over the bottom of the screen */
  .pcv-tv.vid { left: auto; right: calc(46% + 30px); top: 50%; width: min(228px, calc((100cqh - 40px) * 9 / 16)); aspect-ratio: 9 / 16; padding: 5px; border-radius: 18px;
    pointer-events: auto; cursor: pointer; transform: translateY(-50%) scale(.3) rotate(-2deg); transform-origin: 100% 50%; }   /* as big as the other video cards, upright so the clips show whole */
  .pcv-tv.vid.in { transform: translateY(-50%) rotate(-2deg); }
  .pcv-tv.vid .pcv-scr { border-radius: 13px; }
  .pcv-tv video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0; transition: opacity .3s; }
  .pcv-tv video.on { opacity: 1; }
  .pcv-tv.vid .pcv-scr img { display: none; }
  .pcv-tv.vid .pcv-eq { left: 6%; right: 6%; bottom: 4%; height: 16%; gap: 2.5%; z-index: 2; container-type: size; }
  .pcv-tv.vid .pcv-eq i { flex: 1; width: auto; height: 20%; border-radius: 0; opacity: .92; background: linear-gradient(to top, #22E36B 0 52%, #FFD93B 52% 78%, #FF2D55 78%) bottom / 100% 100cqh no-repeat;
    -webkit-mask: repeating-linear-gradient(to top, #000 0 3px, transparent 3px 4px); mask: repeating-linear-gradient(to top, #000 0 3px, transparent 3px 4px); animation: pcvEq2 .9s ease-in-out infinite; }
  .pcv-tv.vid .pcv-eq i:nth-child(3n+1) { animation-duration: .7s; } .pcv-tv.vid .pcv-eq i:nth-child(3n+2) { animation-duration: 1.1s; animation-delay: -.3s; }
  .pcv-tv.vid .pcv-eq i:nth-child(4n) { animation-duration: .55s; animation-delay: -.2s; } .pcv-tv.vid .pcv-eq i:nth-child(5n) { animation-duration: .8s; animation-delay: -.5s; }
  .pcv-tv.vid .pcv-eq i:nth-child(7n) { animation-duration: 1.3s; animation-delay: -.7s; }
  @keyframes pcvEq2 { 0% { height: 15%; } 20% { height: 70%; } 40% { height: 35%; } 60% { height: 100%; } 80% { height: 45%; } 100% { height: 15%; } }
  .pcv-note { left: 55%; top: 36%; font: 700 clamp(14px, 2vw, 30px)/1 serif; color: #fff; text-shadow: 0 0 10px #FF4FD8, 0 2px 6px rgba(0,0,0,.5); transition: none; }
  .pcv-note.in { animation: pcvNote 2.2s ease-out infinite; }
  .pcv-note.n2.in { animation-delay: .7s; } .pcv-note.n3.in { animation-delay: 1.4s; }
  @keyframes pcvNote { 0% { opacity: 0; transform: translate(0, 0) scale(.6); } 20% { opacity: 1; } 100% { opacity: 0; transform: translate(var(--dx, 40%), -320%) scale(1.15) rotate(15deg); } }
  /* MY WAY: the Fiat's headlights flash twice, like unlocking it with the remote, and a MY WAY key swings above it */
  .pcv-hl { width: 3%; aspect-ratio: 1; transform: translate(-50%, -50%); mix-blend-mode: screen; }
  .pcv-hl.h2 { width: 2.2%; }
  .pcv-hl.in { opacity: 1; }
  .pcv-hl::before { content: ""; position: absolute; inset: -180%; border-radius: 50%; opacity: 0;
    background: radial-gradient(circle, #fff 0 14%, #FFF8D8 22%, rgba(255,236,170,.75) 34%, rgba(255,225,140,.3) 52%, transparent 70%); }
  .pcv-hl i { position: absolute; right: 50%; top: 50%; width: 1300%; height: 360%; opacity: 0; transform-origin: 100% 50%; transform: translateY(-50%) rotate(-10deg);
    background: linear-gradient(to left, #FFFBE6, rgba(255,245,200,.55) 35%, transparent); clip-path: polygon(100% 44%, 0 0, 0 100%, 100% 56%); filter: blur(2px); }
  .pcv-hl.in::before, .pcv-hl.in i { animation: pcvFlash 2.6s .55s infinite; }
  @keyframes pcvFlash { 0%, 100% { opacity: 0; } 5% { opacity: 1; } 13% { opacity: 0; } 20% { opacity: 1; } 30% { opacity: 0; } }
  .pcv-key { left: 46.6%; top: 17%; width: 3.1%; transform: translateY(-140%); transition: opacity .25s, transform .6s cubic-bezier(.3,1.5,.5,1); }
  .pcv-key.in { opacity: 1; transform: none; }
  .pcv-key .sw { position: relative; display: block; transform-origin: 50% 8%; }
  .pcv-key.in .sw { animation: pcvSwing 2.6s ease-in-out .3s infinite; }
  .pcv-key svg { display: block; width: 100%; height: auto; filter: drop-shadow(0 4px 5px rgba(0,0,0,.45)); }
  .pcv-key .led { position: absolute; left: 50%; top: 47%; width: 14%; aspect-ratio: 1; border-radius: 50%; transform: translateX(-50%); background: #3A1010; }
  .pcv-key.in .led { animation: pcvLed 2.6s .55s infinite; }
  .pcv-key .wv { position: absolute; right: 88%; top: 40%; width: 120%; height: 30%; }
  .pcv-key .wv i { position: absolute; right: 0; top: 50%; width: 40%; aspect-ratio: 1; border: 2px solid transparent; border-left-color: rgba(255,255,255,.9); border-radius: 50%; transform: translate(0, -50%); opacity: 0; }
  .pcv-key .wv i:nth-child(2) { width: 70%; right: -15%; } .pcv-key .wv i:nth-child(3) { width: 100%; right: -30%; }
  .pcv-key.in .wv i { animation: pcvWave 2.6s .45s infinite; } .pcv-key.in .wv i:nth-child(2) { animation-delay: .5s; } .pcv-key.in .wv i:nth-child(3) { animation-delay: .55s; }
  @keyframes pcvSwing { 0%, 100% { transform: rotate(9deg); } 50% { transform: rotate(-9deg); } }
  @keyframes pcvLed { 0%, 100% { background: #3A1010; box-shadow: none; } 4%, 12%, 19%, 28% { background: #FF3B30; box-shadow: 0 0 8px 2px rgba(255,59,48,.8); } 14%, 17% { background: #3A1010; box-shadow: none; } }
  @keyframes pcvWave { 0%, 100% { opacity: 0; } 6% { opacity: 1; } 16% { opacity: 0; } }
  @media (prefers-reduced-motion: reduce) { .pcv-hl::before, .pcv-hl i, .pcv-key .sw, .pcv-key .led, .pcv-key .wv i { animation: none !important; } .pcv-hl.in::before { opacity: .8; } }
  /* El Greco: plates smashing + dancers */
  .pcv-smash.in, .pcv-steam.in { opacity: 1; }
  .pcv-kb { container-type: size; }
  .pcv-smash { left: 0; top: 0; width: 100%; height: 100%; transition: opacity .2s; }
  .pcv-sm .pl { position: absolute; left: var(--sx); top: var(--sy); width: 3.4cqw; aspect-ratio: 1; margin: -1.7cqw 0 0 -1.7cqw; border-radius: 50%; opacity: 0;
    background: radial-gradient(circle, #fff 0 46%, #E6ECF2 47% 55%, #2D6CB5 56% 61%, #fff 62%); box-shadow: 0 .4cqw .9cqw rgba(0,0,0,.35); }
  .pcv-smash.in .pl { animation: pcvPlate 2.4s cubic-bezier(.3,.1,.6,1) infinite; animation-delay: var(--del); }
  @keyframes pcvPlate { 0% { opacity: 0; left: var(--sx); top: var(--sy); transform: rotate(0) scaleY(.35); } 4% { opacity: 1; }
    22% { left: calc((var(--sx) + var(--ix)) / 2); top: calc(var(--sy) - 15%); transform: rotate(260deg) scaleY(.85); }
    39% { opacity: 1; left: var(--ix); top: var(--iy); transform: rotate(540deg) scaleY(.4); } 40%, 100% { opacity: 0; left: var(--ix); top: var(--iy); } }
  .pcv-sm .burst { position: absolute; left: var(--ix); top: var(--iy); width: 0; height: 0; }
  .pcv-sm .burst i { position: absolute; width: 1.5cqw; height: 1.05cqw; margin: -.5cqw 0 0 -.75cqw; opacity: 0;
    background: linear-gradient(160deg, #fff 0 60%, #2D6CB5 60% 70%, #F2F5F8 70%); filter: drop-shadow(0 .15cqw .2cqw rgba(0,0,0,.4)); }
  .pcv-smash.in .burst i { animation: pcvShard2 2.4s cubic-bezier(.15,.6,.35,1) infinite; animation-delay: var(--del); }
  @keyframes pcvShard2 { 0%, 39% { opacity: 0; transform: translate(0, 0) rotate(0) scale(.4); } 40% { opacity: 1; transform: translate(0, 0) scale(.8); }
    58% { transform: translate(var(--dx), var(--up)) rotate(calc(var(--r) * .55)) scale(1); } 88% { opacity: 1; }
    100% { opacity: 0; transform: translate(calc(var(--dx) * 1.45), var(--down)) rotate(var(--r)) scale(.9); } }
  .pcv-sm .burst b { position: absolute; width: 8cqw; height: 4cqw; margin: -2cqw 0 0 -4cqw; border-radius: 50%; opacity: 0;
    background: radial-gradient(closest-side, rgba(255,255,255,.95), rgba(255,250,235,.5) 55%, rgba(255,255,255,0)); }
  .pcv-smash.in .burst b { animation: pcvDust 2.4s ease-out infinite; animation-delay: var(--del); }
  @keyframes pcvDust { 0%, 39% { opacity: 0; transform: scale(.2); } 41% { opacity: .95; } 72%, 100% { opacity: 0; transform: scale(1.8); } }
  .pcv-sm .burst s { position: absolute; width: 5cqw; height: 5cqw; margin: -2.5cqw 0 0 -2.5cqw; opacity: 0;
    background: conic-gradient(from 10deg, #fff 0 4deg, transparent 4deg 40deg, #fff 40deg 43deg, transparent 43deg 95deg, #fff 95deg 99deg, transparent 99deg 150deg, #fff 150deg 153deg, transparent 153deg 220deg, #fff 220deg 224deg, transparent 224deg 290deg, #fff 290deg 293deg, transparent 293deg);
    -webkit-mask: radial-gradient(closest-side, transparent 30%, #000 45%, transparent 100%); mask: radial-gradient(closest-side, transparent 30%, #000 45%, transparent 100%); }
  .pcv-smash.in .burst s { animation: pcvFlash 2.4s ease-out infinite; animation-delay: var(--del); }
  @keyframes pcvFlash { 0%, 39% { opacity: 0; transform: scale(.3) rotate(0); } 41% { opacity: 1; } 55%, 100% { opacity: 0; transform: scale(1.4) rotate(20deg); } }
  .pcv-opa.in { opacity: 1; animation: pcvOpa2 1.2s ease-out infinite; }
  @keyframes pcvOpa2 { 0%, 74% { transform: scale(1) rotate(-8deg); } 80% { transform: scale(1.35) rotate(-3deg); } 92%, 100% { transform: scale(1) rotate(-8deg); } }
  .pcv-opa { left: 50.5%; top: 30%; font: 400 clamp(20px, 3.4vw, 50px)/1 var(--display); color: #fff; text-shadow: 0 0 2px #B8860B, 0 3px 0 #B8860B, 0 8px 18px rgba(0,0,0,.45); transform: scale(.2) rotate(-14deg); }
  .pcv-pol { background: #fff; padding: .5% .5% 2.3%; border-radius: 3px; box-shadow: 0 14px 30px -10px rgba(0,0,0,.55); transform-origin: 50% 100%; }
  .pcv-pol .pcv-scr { border-radius: 1px; }
  .pcv-pol b { position: absolute; left: 0; right: 0; bottom: 0; height: 2.3em; display: grid; place-items: center; font: 700 clamp(7px, .85vw, 13px)/1 var(--sans, system-ui); color: #1E2630; }
  /* Da Romeo: three cuisines on plates */
  .pcv-dish { aspect-ratio: 1; border-radius: 50%; padding: .45%; background: #fff; box-shadow: 0 14px 26px -10px rgba(0,0,0,.6), inset 0 -4px 0 rgba(0,0,0,.06); transform: translateY(120%) scale(.2); }
  .pcv-dish img { display: block; width: 100%; height: 100%; border-radius: 50%; object-fit: cover; }
  .pcv-dish.in { opacity: 1; transform: none; }
  .pcv-dish.e2 { transition-delay: .1s; } .pcv-dish.e3 { transition-delay: .2s; }
  .pcv-steam { left: 54.6%; top: 4%; width: 3%; height: 9%; }
  .pcv-steam i { position: absolute; bottom: 0; width: 22%; height: 100%; border-radius: 50%; border-left: 2px solid rgba(255,255,255,.8); filter: blur(1px); opacity: 0; }
  .pcv-steam i:nth-child(1) { left: 0; } .pcv-steam i:nth-child(2) { left: 38%; } .pcv-steam i:nth-child(3) { left: 76%; }
  .pcv-steam.in i { animation: pcvSteam 2s ease-out infinite; } .pcv-steam.in i:nth-child(2) { animation-delay: .6s; } .pcv-steam.in i:nth-child(3) { animation-delay: 1.2s; }
  @keyframes pcvSteam { 0% { opacity: 0; transform: translateY(40%) scaleY(.6); } 30% { opacity: .9; } 100% { opacity: 0; transform: translateY(-50%) scaleY(1.1) skewX(10deg); } }
  /* Golden Fish: sushi, dishes, lanterns */
  .pcv-sushi { left: 43%; top: 63%; width: 17%; transform: translateY(-60%) scale(.5); }
  .pcv-sushi::before { content: ""; position: absolute; left: -6%; right: -6%; top: 18%; bottom: -10%; border-radius: 50%; background: #fff; box-shadow: 0 16px 26px -10px rgba(0,0,0,.55), inset 0 -6px 0 rgba(0,0,0,.06); }
  .pcv-sushi img { position: relative; display: block; width: 100%; height: auto; }
  .pcv-sushi.in { opacity: 1; transform: none; }
  .pcv-lan { top: -1%; width: 2.4%; aspect-ratio: 3 / 4; transform: translateY(-120%); transform-origin: 50% -60%; }
  .pcv-lan::before { content: ""; position: absolute; left: 50%; bottom: 100%; width: 1px; height: 120%; background: rgba(60,30,10,.8); }
  .pcv-lan i { position: absolute; inset: 0; border-radius: 45%; background: radial-gradient(circle at 50% 40%, #FFB35C, #E0251B 55%, #8E0E0B); box-shadow: 0 0 24px 4px rgba(255,90,40,.55);
    border-top: 3px solid #D4A21A; border-bottom: 3px solid #D4A21A; }
  .pcv-lan.in { opacity: 1; transform: none; animation: pcvSwing 2.6s ease-in-out infinite alternate; }
  .pcv-lan.l2 { transition-delay: .12s; } .pcv-lan.l2.in { animation-delay: -.8s; } .pcv-lan.l3 { transition-delay: .24s; } .pcv-lan.l3.in { animation-delay: -1.6s; }
  @keyframes pcvSwing { from { transform: rotate(-6deg); } to { transform: rotate(6deg); } }
  /* IXIA Beach: sun, photos, beach ball */
  .pcv-sun { left: 64%; top: 14%; width: 23%; aspect-ratio: 1; border-radius: 50%; mix-blend-mode: screen; transform: scale(.4);
    background: repeating-conic-gradient(rgba(255,226,140,.6) 0 7deg, transparent 7deg 20deg);
    -webkit-mask: radial-gradient(closest-side, #000 20%, transparent 100%); mask: radial-gradient(closest-side, #000 20%, transparent 100%); }
  .pcv-sun.in { opacity: 1; transform: scale(1); animation: pcvSpin 24s linear infinite; }
  .pcv-snap { width: 11%; aspect-ratio: 4 / 3.5; }
  .pcv-snap .pcv-scr { height: 86%; }
  .pcv-snap img { display: block; width: 100%; height: 86%; object-fit: cover; }
  .pcv-snap.s1 { left: 83%; top: 20%; transform: translateX(60%) scale(.3) rotate(0); } .pcv-snap.s1.in { opacity: 1; transform: rotate(-8deg); }
  .pcv-snap.s2 { left: 87.5%; top: 44%; transform: translateX(60%) scale(.3) rotate(0); transition-delay: .12s; } .pcv-snap.s2.in { opacity: 1; transform: rotate(5deg); }
  .pcv-snap.s3 { left: 82%; top: 63%; transform: translateX(60%) scale(.3) rotate(0); transition-delay: .24s; } .pcv-snap.s3.in { opacity: 1; transform: rotate(-3deg); }
  .pcv-ball { left: 74%; top: 80%; width: 3.4%; aspect-ratio: 1; }
  .pcv-ball i { position: absolute; inset: 0; border-radius: 50%; box-shadow: inset -4px -5px 8px rgba(0,0,0,.25), 0 4px 6px rgba(0,0,0,.2);
    background: radial-gradient(circle at 50% 50%, #fff 0 14%, transparent 15%), conic-gradient(#E8402B 0 60deg, #fff 0 120deg, #F5B800 0 180deg, #fff 0 240deg, #1E88E5 0 300deg, #fff 0); }
  .pcv-ball.in { opacity: 1; } .pcv-ball.in i { animation: pcvBounce 1.1s cubic-bezier(.3,0,.7,1) infinite alternate; }
  .pcv-ball::after { content: ""; position: absolute; left: 10%; right: 10%; bottom: -14%; height: 18%; border-radius: 50%; background: rgba(0,0,0,.25); filter: blur(2px); }
  @keyframes pcvBounce { from { transform: translateY(-160%) rotate(0); } to { transform: translateY(0) rotate(200deg); } }
  /* tourists walking into the old town through the gate, and a Greek captain by the boat */
  .pcv-kb > .pcv-walk, .pcv-kb > .pcv-capt { position: absolute; z-index: 1; pointer-events: none; }
  .pcv-walk { inset: 0; }
  .pcv-walk .wk { position: absolute; height: 8.6cqh; transform-origin: 50% 100%; opacity: 0; animation: var(--path) var(--dur) linear var(--del) infinite; }
  .pcv-walk .wk::after { content: ""; position: absolute; left: 12%; right: 12%; bottom: -3%; height: 7%; border-radius: 50%; background: rgba(60,40,20,.35); filter: blur(1.5px); z-index: -1; }
  .pcv-walk .wk i { display: block; height: 100%; transform: scaleX(var(--face, -1)); background: 0 0 / 400% 100% no-repeat; animation: pcvSteps .9s steps(4) infinite, pcvBob .45s ease-in-out infinite; }
  .pcv-walk .w1 { --path: pcvWalkInL; --dur: 15s; --del: 0s; --face: 1; }
  .pcv-walk .w2 { --path: pcvWalkInL; --dur: 16s; --del: -8s; --face: 1; }
  .pcv-walk .w2 i { animation-duration: 1s, .5s; }
  .pcv-walk .w3 { --path: pcvWalkIn; --dur: 17s; --del: -3s; }
  .pcv-walk .w4 { --path: pcvWalkIn; --dur: 17s; --del: -11.5s; }
  .pcv-walk .w4 i { animation-duration: .95s, .475s; }
  @keyframes pcvSteps { to { background-position-x: 133.333%; } }
  @keyframes pcvBob { 0%, 100% { translate: 0 0; } 50% { translate: 0 -1.5%; } }
  /* out of the arch, down the cobbles towards the plates, then gone */
  /* from the left of the square (by the plates) up through the arch into the old town */
  @keyframes pcvWalkInL {
    0% { left: 66.4%; top: 51.4%; transform: translate(-50%, -100%) scale(.95); opacity: 0; }
    8% { opacity: 1; }
    50% { left: 68.2%; top: 48.2%; transform: translate(-50%, -100%) scale(.76); opacity: 1; }
    84% { left: 69.5%; top: 45.4%; transform: translate(-50%, -100%) scale(.55); opacity: 1; }
    95%, 100% { left: 69.8%; top: 44.4%; transform: translate(-50%, -100%) scale(.44); opacity: 0; } }
  /* from the right of the square up into the arch */
  @keyframes pcvWalkIn {
    0% { left: 72.6%; top: 50.4%; transform: translate(-50%, -100%) scale(.92); opacity: 0; }
    8% { opacity: 1; }
    50% { left: 71.4%; top: 47.8%; transform: translate(-50%, -100%) scale(.74); opacity: 1; }
    86% { left: 70.5%; top: 45.2%; transform: translate(-50%, -100%) scale(.54); opacity: 1; }
    95%, 100% { left: 70.2%; top: 44.4%; transform: translate(-50%, -100%) scale(.44); opacity: 0; } }
  .pcv-kb > .pcv-capt { left: 24.6%; top: 79.5%; height: 25cqh; aspect-ratio: .38; transform: translate(-50%, -100%); pointer-events: auto; cursor: pointer; }
  .pcv-capt::after { content: ""; position: absolute; left: 14%; right: 14%; bottom: -1%; height: 4%; border-radius: 50%; background: rgba(60,40,20,.35); filter: blur(2px); z-index: -1; }
  .pcv-capt .fig { position: absolute; inset: 0; background: 0 0 / 500% 100% no-repeat; animation: pcvWave 9s infinite step-end; }
  /* Kapetan Nikos: waves, gives a thumbs-up, points at the island, waves again */
  @keyframes pcvWave { 0%, 55% { background-position-x: 0; } 56%, 70% { background-position-x: 100%; } 71%, 86% { background-position-x: 25%; } 87%, 100% { background-position-x: 0; } }
  @media (prefers-reduced-motion: reduce) { .pcv-walk { display: none; } .pcv-capt .fig { animation: none; } }
  .pcv-fx { position: absolute; z-index: 4; pointer-events: none; opacity: 0; transition: opacity .25s, transform .55s cubic-bezier(.2,1.4,.4,1); }
  @media (prefers-reduced-motion: reduce) { .pcv-deer, .pcv-gull, .pcv-gull img, .pcv-fly, .pcv-fly img, .pcv-bf, .pcv-bf .wl, .pcv-bf .wr, .pcv-fx.in, .pcv-fx.in i, .pcv-fx.in img { animation: none !important; } .pcv-fly, .pcv-bf { display: none; } .pcv-fx { transition: opacity .2s; } }
  @media (prefers-reduced-motion: reduce) { .pcv-dot, .pcv-dot .core::before, .pcv-dot .core::after, .pcv-kb { animation: none; } .pcv-pop { transition: none; } }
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


PLC_CLOCK = '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
PLC_STAR = '<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/></svg>'


def plc_html(href, cat, k, img_src, tag, logo_src, logo_fit, name, kind, chips, meta):
    return ('<a class="plc" href="%s" data-cat="%s" data-k="%s"><span class="plc-img"><img src="%s" alt="" loading="lazy" width="640" height="480"><span class="pl-tag">%s</span></span>'
            '<span class="plc-b"><span class="plc-hd"><img class="plc-logo" src="%s" alt="" width="44" height="44"%s><span class="plc-t"><b>%s</b><span class="plc-kind">%s</span></span></span>'
            '<span class="plc-hl">%s</span><span class="plc-meta"><span class="plc-h">%s</span><i class="plc-go" aria-hidden="true"><svg viewBox="0 0 24 24" width="16" height="16"><path d="M5 12h14M13 6l6 6-6 6"/></svg></i></span></span></a>'
            % (href, cat, k, img_src, tag, logo_src, ' style="object-fit:contain"' if logo_fit else "", name, kind, "".join("<i>%s</i>" % c for c in chips), meta))


def card(p, lang, href, img):
    u = UI[lang]
    chips = [esc(ex(lang, "hl", k)) for k in [k for k in p.get("hl", []) if k not in ("every_day", "all_day")][:3]]
    return plc_html(esc(href), p["cat"], p["slug"], "%splaces/%s-1-s.webp" % (img, p["slug"]), esc(u["partner"]), "%splaces/%s-logo.webp" % (img, p["slug"]), False,
                    esc(p["name"]), "%s · %s" % (esc(u["kind"][p["kind"]]), esc(area(p, lang))), chips,
                    PLC_CLOCK + '<bdi dir="ltr">%s</bdi>' % esc(p["hours"].replace("-", "–")))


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


# phones: the Call / Directions bar at the bottom is hidden while the page's own Call / Directions buttons
# are on screen (in the cover on some pages, further down on others), so the same two buttons never show twice
DOCK_JS = """<script>(function(){var d=document.querySelector(".pl-dock");if(!d)return;
var h=[].filter.call(document.querySelectorAll("a.pl-call"),function(a){return !d.contains(a);})[0];
if(!h||!("IntersectionObserver" in window)){d.classList.add("on");return;}
var far=h.getBoundingClientRect().top+scrollY>innerHeight;
new IntersectionObserver(function(e){d.classList.toggle("on",!e[0].isIntersecting&&(far||e[0].boundingClientRect.top<0));}).observe(h.parentNode);})();</script>
"""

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
        "s_more": esc(ex(lang, "sec", "more")), "more": more, "biz": trip_box(p["area"], lang, p["slug"]) + biz_cta(lang, img[:-4]), "note": esc(u["note"]),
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
        "embed": esc(map_embed(p, lang)), "s_more": esc(ex(lang, "sec", "more")), "more": more, "biz": trip_box(p["area"], lang, p["slug"]) + biz_cta(lang, img[:-4]),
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
        "img": img, "biz": trip_box(p["area"], lang, p["slug"]) + biz_cta(lang, img[:-4]), "slug": p["slug"], "idx": idx, "root": root, "ab": arrow_back, "ap": arrow_prev, "an": arrow_next, "back": esc(BACK.get(lang, "Back")),
        "home": esc(u["home"]), "places": esc(u["places"]), "partner": esc(u["partner"]), "name": esc(p["name"]), "kind": esc(u["kind"][p["kind"]]),
        "area": esc(area(p, lang)), "hours": hours, "hl": hl, "s_about": esc(ex(lang, "sec", "about")), "d1": esc(d1), "d2": esc(d2),
        "s_photos": esc(ex(lang, "sec", "photos")), "gal": gal, "videos": videos(p, lang, img), "s_loc": esc(ex(lang, "sec", "location")),
        "embed": esc(map_embed(p, lang)), "s_map": esc(ex(lang, "sec", "map")), "address": esc(p["address"]), "s_mapnote": esc(ex(lang, "sec", "mapnote")),
        "l_hours": esc(u["hours"]), "l_phone": esc(u["phone"]), "l_addr": esc(u["address"]), "tel": esc(tel), "phone": esc(p["phone"]),
        "call": esc(u["call"]), "maps": esc(maps(p)), "dir": esc(u["dir"]), "follow": follow(p, lang), "s_more": esc(ex(lang, "sec", "more")), "more": more,
        "note": esc(u["note"]), "s_close": esc(ex(lang, "sec", "close")), "s_prev": esc(ex(lang, "sec", "prev")), "s_next": esc(ex(lang, "sec", "next"))}


# "Staying in Ixia?": hotels, day trips and a car for visitors of the Recommended pages (affiliate links)
TRIP_TXT = {   # heading ({area}), hotels title/desc, tours title/desc, car title/desc, note
    "en": ("Staying in {area}?", "Hotels in {area}", "Live prices for your dates", "Day trips from {area}", "Boats, islands and tours, many with hotel pickup", "Rent a car", "Free delivery · ask on WhatsApp", "Affiliate links: we may earn a small commission, at no extra cost to you."),
    "he": ("מתארחים ב{area}?", "מלונות ב{area}", "מחירים עדכניים לתאריכים שלכם", "טיולי יום מ{area}", "שייט, איים וסיורים, רבים עם איסוף מהמלון", "השכרת רכב", "משלוח חינם · שאלו בוואטסאפ", "קישורי שותפים: ייתכן שנקבל עמלה קטנה, בלי עלות נוספת לכם."),
    "el": ("Μένετε στην {area};", "Ξενοδοχεία στην {area}", "Τιμές σε πραγματικό χρόνο για τις ημερομηνίες σας", "Ημερήσιες εκδρομές από την {area}", "Σκάφη, νησιά και εκδρομές, πολλές με παραλαβή από το ξενοδοχείο", "Ενοικίαση αυτοκινήτου", "Δωρεάν παράδοση · ρωτήστε στο WhatsApp", "Σύνδεσμοι συνεργατών: μπορεί να κερδίσουμε μια μικρή προμήθεια, χωρίς επιπλέον κόστος για εσάς."),
    "fr": ("Vous logez à {area} ?", "Hôtels à {area}", "Prix en direct pour vos dates", "Excursions au départ de {area}", "Bateaux, îles et visites, souvent avec prise en charge à l'hôtel", "Louer une voiture", "Livraison gratuite · demandez sur WhatsApp", "Liens affiliés : nous pouvons toucher une petite commission, sans frais pour vous."),
    "de": ("Sie wohnen in {area}?", "Hotels in {area}", "Aktuelle Preise für Ihre Reisedaten", "Tagesausflüge ab {area}", "Boote, Inseln und Touren, viele mit Abholung am Hotel", "Mietwagen", "Kostenlose Zustellung · per WhatsApp anfragen", "Affiliate-Links: Wir erhalten eventuell eine kleine Provision, für Sie ohne Mehrkosten."),
    "it": ("Alloggiate a {area}?", "Hotel a {area}", "Prezzi aggiornati per le vostre date", "Gite di un giorno da {area}", "Barche, isole e tour, molti con prelievo in hotel", "Noleggia un'auto", "Consegna gratuita · chiedi su WhatsApp", "Link di affiliazione: potremmo ricevere una piccola commissione, senza costi per voi."),
    "es": ("¿Os alojáis en {area}?", "Hoteles en {area}", "Precios al momento para vuestras fechas", "Excursiones desde {area}", "Barcos, islas y tours, muchos con recogida en el hotel", "Alquilar coche", "Entrega gratuita · pregunta por WhatsApp", "Enlaces de afiliado: podemos recibir una pequeña comisión, sin coste para vosotros."),
    "nl": ("Verblijf je in {area}?", "Hotels in {area}", "Actuele prijzen voor jouw data", "Dagtochten vanuit {area}", "Boten, eilanden en tours, vaak met ophalen bij je hotel", "Auto huren", "Gratis bezorging · vraag het via WhatsApp", "Affiliatelinks: we kunnen een kleine commissie ontvangen, zonder extra kosten voor jou."),
    "pl": ("Mieszkacie w {area}?", "Hotele w {area}", "Aktualne ceny na wasze daty", "Wycieczki z {area}", "Rejsy, wyspy i wycieczki, wiele z odbiorem z hotelu", "Wynajmij auto", "Bezpłatna dostawa · zapytaj na WhatsAppie", "Linki partnerskie: możemy otrzymać niewielką prowizję, bez dodatkowych kosztów dla was."),
    "cs": ("Bydlíte v {area}?", "Hotely v {area}", "Aktuální ceny pro vaše termíny", "Celodenní výlety z {area}", "Lodě, ostrovy a výlety, často s vyzvednutím v hotelu", "Půjčit auto", "Přistavení zdarma · zeptejte se přes WhatsApp", "Partnerské odkazy: můžeme získat malou provizi, bez navýšení ceny pro vás."),
    "hu": ("{area} környékén szállsz meg?", "Szállodák: {area}", "Élő árak a dátumaidra", "Egynapos kirándulások innen: {area}", "Hajók, szigetek és túrák, sok szállodai felvétellel", "Autóbérlés", "Ingyenes kiszállítás · kérdezz WhatsAppon", "Partnerlinkek: kis jutalékot kaphatunk, neked nem kerül többe."),
    "sv": ("Bor du i {area}?", "Hotell i {area}", "Aktuella priser för dina datum", "Dagsutflykter från {area}", "Båtar, öar och turer, många med upphämtning vid hotellet", "Hyr bil", "Gratis leverans · fråga på WhatsApp", "Affiliatelänkar: vi kan få en liten provision, utan extra kostnad för dig."),
    "da": ("Bor du i {area}?", "Hoteller i {area}", "Aktuelle priser på dine datoer", "Dagsture fra {area}", "Både, øer og ture, mange med afhentning på hotellet", "Lej en bil", "Gratis levering · spørg på WhatsApp", "Affiliatelinks: vi kan få en lille provision, uden ekstra udgift for dig."),
    "no": ("Bor du i {area}?", "Hoteller i {area}", "Oppdaterte priser for dine datoer", "Dagsturer fra {area}", "Båter, øyer og turer, mange med henting på hotellet", "Lei bil", "Gratis levering · spør på WhatsApp", "Affiliatelenker: vi kan få en liten provisjon, uten ekstra kostnad for deg."),
    "fi": ("Majoitutko alueella {area}?", "Hotellit: {area}", "Ajantasaiset hinnat päivillesi", "Päiväretket: {area}", "Veneretkiä, saaria ja kierroksia, monissa nouto hotellilta", "Vuokraa auto", "Ilmainen toimitus · kysy WhatsAppissa", "Kumppanilinkit: voimme saada pienen palkkion, sinulle ei lisäkuluja."),
}
TRIP_GYG = {"de": "de-de", "fr": "fr-fr", "it": "it-it", "es": "es-es", "nl": "nl-nl", "sv": "sv-se", "no": "no-no", "da": "da-dk", "fi": "fi-fi",
            "pl": "pl-pl", "cs": "cs-cz", "hu": "hu-hu", "el": "el-gr", "he": "he-il"}
TRIP_EXP = {"de": "www.expedia.de", "fr": "www.expedia.fr", "it": "www.expedia.it", "es": "www.expedia.es", "nl": "www.expedia.nl",
            "sv": "www.expedia.se", "no": "www.expedia.no", "da": "www.expedia.dk", "fi": "www.expedia.fi"}
TRIP_ICON = {"hotel": '<path d="M3 20V7M3 14h18v6M21 14v-3a3 3 0 0 0-3-3h-7v6M7 11.5a1.5 1.5 0 1 0 0-.01"/>',
             "tour": '<path d="M3 17h18l-2 3H5zM6 17V9l6-5 6 5v8M10 17v-4h4v4"/>',
             "car": '<path d="M5 16v3M19 16v3M3 16h18v-4l-2-5H5l-2 5zM7 12.5h.01M17 12.5h.01"/>'}


def trip_box(area_key, lang, slug):
    t = TRIP_TXT.get(lang, TRIP_TXT["en"])
    a = AREA.get(area_key, {}).get(lang) or AREA.get(area_key, {}).get("en", "Rhodes")
    sub = "places-%s%s" % (slug, "" if lang == "en" else "-" + lang)
    hotels = RA.tp(RA.PROG["hotels"], RA.hotel_target("%s, Rhodes, Greece" % AREA.get(area_key, {}).get("en", "Rhodes"), TRIP_EXP.get(lang, "www.expedia.com")), sub)
    lo = TRIP_GYG.get(lang)
    tours = "https://www.getyourguide.com/" + (lo + "/" if lo else "") + "s/?" + urlencode(
        {"q": "Rhodes day trips with hotel pickup", "partner_id": "UFE9XFV", "cmp": sub})
    car = "/car-rental/" if lang == "en" or lang not in RA.CAR_LANGS else "/%s/car-rental/" % lang
    svg = lambda k: '<svg viewBox="0 0 24 24" aria-hidden="true">%s</svg>' % TRIP_ICON[k]
    card = lambda href, k, title, desc, ext: ('<a href="%s"%s>%s<span><b>%s</b><small>%s</small></span></a>'
                                              % (esc(href), ' target="_blank" rel="sponsored noopener"' if ext else "", svg(k), esc(title), esc(desc)))
    return ('<aside class="pl-trip"><h2>%s</h2><div class="pl-trip-g">%s%s%s</div><p>%s</p></aside>'
            % (esc(t[0].replace("{area}", a)), card(hotels, "hotel", t[1].replace("{area}", a), t[2], True),
               card(tours, "tour", t[3].replace("{area}", a), t[4], True), card(car, "car", t[5], t[6], False), esc(t[7])))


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
    return plc_html(href, "car", "myway", img + "places/myway-1-s.webp", esc(u["partner"]), img + "places/myway-logo.webp", True,
                    "MY WAY Rent a Car", "%s · %s" % (esc(c[0]), esc(c[1])), [esc(x) for x in c[2].split(" · ")], PLC_STAR + "4.8 Google")


TAB_ICON = {   # line icons for the filter tabs on the Recommended page
    "all": '<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/>',
    "food": '<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 21V3c-2 0-4 2.5-4 6v4h4"/>',
    "night": '<path d="M5 4h14l-7 8zM12 12v8M8 20h8"/>',
    "beach": '<path d="M3 11a9 9 0 0 1 18 0zM12 11v10M8 21h8"/>',
    "car": '<path d="M5 16.5H3.5a.5.5 0 0 1-.5-.5v-3.1a1.4 1.4 0 0 1 .9-1.3l2.6-1L9 7.6A1.4 1.4 0 0 1 10 7h4.6a1.4 1.4 0 0 1 1.1.5l2.7 3.1 2 .6a1.4 1.4 0 0 1 1.1 1.3V16a.5.5 0 0 1-.5.5H19M9 16.5h6M6.5 10.6h12M12.3 7v3.6"/><circle cx="7" cy="16.5" r="2"/><circle cx="17" cy="16.5" r="2"/>',   # side view: body, windows, two wheels
}


def tab_icon(k):
    return ('<svg class="pli-ic" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" '
            'stroke-linecap="round" stroke-linejoin="round">%s</svg>' % TAB_ICON[k])


COVER_UI = {   # hint on the cover, button in the preview, label for guide spots
    "en": ("Hover or tap a spot to explore", "Open page", "Guide", "Read the guide"),
    "he": ("העבירו את העכבר או הקישו על נקודה", "לעמוד העסק", "מדריך", "לקריאת המדריך"),
    "de": ("Fahre über einen Punkt oder tippe ihn an", "Seite öffnen", "Reiseführer", "Zum Reiseführer"),
    "cs": ("Najeďte nebo klepněte na bod", "Otevřít stránku", "Průvodce", "Číst průvodce"),
    "da": ("Hold musen over eller tryk på et punkt", "Åbn siden", "Guide", "Læs guiden"),
    "el": ("Περάστε ή πατήστε ένα σημείο", "Άνοιγμα σελίδας", "Οδηγός", "Διαβάστε τον οδηγό"),
    "es": ("Pasa o toca un punto para descubrir", "Abrir página", "Guía", "Leer la guía"),
    "fi": ("Vie hiiri tai napauta kohtaa", "Avaa sivu", "Opas", "Lue opas"),
    "fr": ("Survolez ou touchez un point", "Ouvrir la page", "Guide", "Lire le guide"),
    "hu": ("Vidd fölé az egeret vagy koppints egy pontra", "Oldal megnyitása", "Útikalauz", "Útikalauz olvasása"),
    "it": ("Passa o tocca un punto per scoprire", "Apri la pagina", "Guida", "Leggi la guida"),
    "nl": ("Beweeg over of tik op een punt", "Pagina openen", "Gids", "Lees de gids"),
    "no": ("Hold over eller trykk på et punkt", "Åpne siden", "Guide", "Les guiden"),
    "pl": ("Najedź lub dotknij punktu", "Otwórz stronę", "Przewodnik", "Czytaj przewodnik"),
    "sv": ("Hovra eller tryck på en punkt", "Öppna sidan", "Guide", "Läs guiden"),
}
COVER_PLACES = {   # guide spots: name per language (English if missing)
    "lindos-guide": {"en": "Lindos", "he": "לינדוס", "el": "Λίνδος"},
    "rhodes-7-day-itinerary": {"en": "Butterfly Valley", "he": "עמק הפרפרים", "de": "Schmetterlingstal", "cs": "Údolí motýlů", "da": "Sommerfugledalen",
                               "el": "Κοιλάδα των Πεταλούδων", "es": "Valle de las Mariposas", "fi": "Perhoslaakso", "fr": "Vallée des Papillons",
                               "hu": "Pillangó-völgy", "it": "Valle delle Farfalle", "nl": "Vlindervallei", "no": "Sommerfugldalen", "pl": "Dolina Motyli", "sv": "Fjärilsdalen"},
    "rhodes-old-town-guide": {"en": "Old Town", "he": "העיר העתיקה", "de": "Altstadt", "cs": "Staré město", "da": "Gamlebyen", "el": "Παλιά Πόλη",
                              "es": "Casco antiguo", "fi": "Vanhakaupunki", "fr": "Vieille ville", "hu": "Óváros", "it": "Città vecchia", "nl": "Oude stad",
                              "no": "Gamlebyen", "pl": "Stare Miasto", "sv": "Gamla stan"},
}
COVER_360 = {"rhodes-old-town-guide": "rhodes-immersive-360", "lindos-guide": "lindos-immersive-360", "rhodes-7-day-itinerary": "butterfly-valley-360"}   # guide spot -> its 360° tour
T360_BTN = {   # button in a guide spot's card; {x} = the place's name
    "he": "לגלות את {x} ב־360°", "en": "{x} in 360°", "de": "{x} in 360°", "fr": "{x} à 360°", "it": "{x} a 360°", "es": "{x} en 360°",
    "nl": "{x} in 360°", "pl": "{x} w 360°", "cs": "{x} v 360°", "hu": "{x} 360°-ban", "sv": "{x} i 360°", "da": "{x} i 360°", "no": "{x} i 360°",
    "fi": "{x} 360°-kuvina", "el": "{x} σε 360°"}
T360_ALL = {   # button above the picture: to every 360° tour on the home page
    "he": "לגלות את רודוס ב־360°", "en": "Explore Rhodes in 360°", "de": "Rhodos in 360° entdecken", "fr": "Explorer Rhodes à 360°", "it": "Esplora Rodi a 360°",
    "es": "Explora Rodas en 360°", "nl": "Verken Rhodos in 360°", "pl": "Odkryj Rodos w 360°", "cs": "Prozkoumejte Rhodos v 360°", "hu": "Fedezd fel Rodoszt 360°-ban",
    "sv": "Utforska Rhodos i 360°", "da": "Udforsk Rhodos i 360°", "no": "Utforsk Rhodos i 360°", "fi": "Tutustu Rodokseen 360°", "el": "Εξερευνήστε τη Ρόδο σε 360°"}
RING360 = ('<svg viewBox="0 0 34 34" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4"><ellipse cx="17" cy="17" rx="15" ry="6.5"/>'
           '<path d="M17 4v8M14 9l3 3 3-3" stroke-linecap="round" stroke-linejoin="round"/><circle cx="17" cy="17" r="2.2" fill="currentColor" stroke="none"/></svg>')


def t360_href(slug, lang):
    if slug == "rhodes-immersive-360":
        return "/guides/rhodes-immersive-360/?lang=%s" % lang
    return ("/guides/%s/" % slug) if lang == "en" else "/%s/guides/%s/" % (lang, slug)


# (key, x %, y %) on the 2:1 cover image; guides are keys of COVER_PLACES
COVER_SPOTS = [("rhodes-7-day-itinerary", 12, 56), ("lindos-guide", 21, 21), ("myway", 41, 46), ("rock-island", 54, 37),
               ("el-greco", 56, 64), ("da-romeo", 68, 55), ("rhodes-old-town-guide", 68, 26), ("golden-fish", 74, 75), ("ixia-beach", 80, 38)]


BF_SVG = ('<svg viewBox="0 0 40 30" aria-hidden="true"><g class="wl"><path d="M20 15C13 3 3 1 2 9c-1 6 9 8 18 6z" fill="#F28C1E" stroke="#2B1A0C" stroke-width="1.5"/>'
          '<path d="M20 16c-7 1-13 5-11 10 2 4 9-2 11-10z" fill="#E36E12" stroke="#2B1A0C" stroke-width="1.5"/></g>'
          '<g class="wr"><path d="M20 15c7-12 17-14 18-6 1 6-9 8-18 6z" fill="#F28C1E" stroke="#2B1A0C" stroke-width="1.5"/>'
          '<path d="M20 16c7 1 13 5 11 10-2 4-9-2-11-10z" fill="#E36E12" stroke="#2B1A0C" stroke-width="1.5"/></g>'
          '<ellipse cx="20" cy="16" rx="1.2" ry="6.5" fill="#2B1A0C"/></svg>')

SHARDS = [   # (dx cqw, up cqh, down cqh, rotation, clip-path) for each smashed plate
    (-3.2, -7, 4, -280, "0 0,100% 25%,45% 100%"), (2.8, -8.5, 3, 320, "10% 0,100% 0,60% 100%"), (-1.4, -10, 5, 220, "0 20%,100% 0,80% 100%"),
    (4, -5.5, 5.5, -340, "0 0,100% 50%,0 100%"), (.8, -11, 3.5, 400, "30% 0,100% 100%,0 70%"), (-4.4, -4.5, 6, 260, "0 0,90% 10%,50% 100%"),
    (2, -6.5, 6.5, -220, "0 30%,100% 0,70% 100%"), (-.6, -8, 2.5, -400, "20% 0,100% 60%,0 100%"), (3.4, -3.5, 4.5, 180, "0 0,100% 40%,30% 100%"),
    (-2.4, -6, 6.5, 300, "15% 0,100% 20%,55% 100%"), (1.4, -9.5, 7, -260, "0 10%,100% 0,40% 100%"),
]
SMASH = [("58.6%", "46%", "67.5%", "63%", "0s"), ("58.4%", "45%", "70.5%", "56%", "1.2s")]   # stack -> landing spot, delay


def cover_scene(img):
    p = img + "places/"
    return ('<i class="pcv-spot"></i>'
            '<span class="pcv-deer"><img src="%scover-deer.webp" alt="" width="158" height="226"></span>'
            '<span class="pcv-gull"><img src="%scover-gull-a.webp" alt="" width="123" height="49"></span>'
            '<span class="pcv-fly"><img src="%scover-gull-a.webp" alt="" width="123" height="49"></span>'
            '<span class="pcv-fly b"><img src="%scover-gull-a.webp" alt="" width="123" height="49"></span>'
            % (p, p, p, p)
            + "".join('<span class="pcv-bf %s">%s</span>' % (c, BF_SVG) for c in "abcd")
            + '<span class="pcv-walk" aria-hidden="true">' + "".join('<span class="wk w%d"><i style="background-image:url(%scover-tw-%d.webp);aspect-ratio:%s"></i></span>' % (k + 1, p, n, r)
                for k, (n, r) in enumerate(((1, ".6"), (3, ".57"), (2, ".555"), (4, ".46")))) + '</span>'
            + '<span class="pcv-capt" aria-hidden="true" onclick="var b=document.getElementById(\'nk-cap\');if(b)b.click()"><i class="fig" style="background-image:url(%snikos-sprite.webp)"></i></span>' % img
            + '<span class="pcv-fx pcv-tv" data-for="rock-island"><span class="pcv-scr">%s</span><b class="pcv-live">● LIVE</b><span class="pcv-eq"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span></span>'
              % "".join('<img src="%srock-island-%s-s.webp" alt="" loading="lazy">' % (p, n) for n in (0, 2, 4, 3))
            + '<span class="pcv-fx pcv-note" data-for="rock-island">♪</span><span class="pcv-fx pcv-note n2" data-for="rock-island" style="left:56%;--dx:-60%">♫</span>'
            + '<span class="pcv-fx pcv-note n3" data-for="rock-island" style="left:53%;top:40%">♪</span>'
            + '<span class="pcv-fx pcv-smash" data-for="el-greco">%s</span>' % "".join(
                '<span class="pcv-sm" style="--sx:%s;--sy:%s;--ix:%s;--iy:%s;--del:%s"><i class="pl"></i><span class="burst"><b></b><s></s>%s</span></span>'
                % (sx, sy, ix, iy, dl, "".join('<i style="--dx:%scqw;--up:%scqh;--down:%scqh;--r:%sdeg;clip-path:polygon(%s)"></i>' % sh for sh in SHARDS))
                for sx, sy, ix, iy, dl in SMASH)
            + '<span class="pcv-fx pcv-opa" data-for="el-greco">Opa!</span>'
            + "".join('<span class="pcv-fx pcv-dish e%d" data-for="da-romeo" style="left:%s%%;top:%s%%;width:%s%%"><img src="%sda-romeo-%d-s.webp" alt="" loading="lazy"></span>'
                      % (k + 1, x, y, w, p, n) for k, (n, x, y, w) in enumerate(((0, 44, 15, 9), (1, 52.5, 8, 10.5), (3, 62, 13, 9))))
            + '<span class="pcv-fx pcv-steam" data-for="da-romeo"><i></i><i></i><i></i></span>'
            + '<span class="pcv-fx pcv-sushi" data-for="golden-fish"><img src="%scover-sushi.webp" alt="" loading="lazy" width="520" height="283"></span>' % p
            + "".join('<span class="pcv-fx pcv-dish e%d" data-for="golden-fish" style="left:%s%%;top:%s%%;width:%s%%"><img src="%sgolden-fish-%d-s.webp" alt="" loading="lazy"></span>'
                      % (k + 1, x, y, w, p, n) for k, (n, x, y, w) in enumerate(((4, 32, 60, 8.5), (5, 35, 80, 7.5))))
            + "".join('<span class="pcv-fx pcv-lan l%d" data-for="golden-fish" style="left:%s%%"><i></i></span>' % (k + 1, x) for k, x in enumerate((45, 51, 57)))
            + '<span class="pcv-fx pcv-hl" data-for="myway" style="left:44.6%;top:52%"><i></i></span><span class="pcv-fx pcv-hl h2" data-for="myway" style="left:38.2%;top:49.8%"><i></i></span>'
            + '<span class="pcv-fx pcv-key" data-for="myway"><span class="sw"><svg viewBox="0 0 40 104" aria-hidden="true"><circle cx="20" cy="8" r="6" fill="none" stroke="#C9CFD8" stroke-width="2.6"/><rect x="5" y="15" width="30" height="20" rx="5" fill="#1D4FD6"/><text x="20" y="28.2" text-anchor="middle" font-family="Arial, sans-serif" font-weight="900" font-size="8" fill="#fff">MY WAY</text><rect x="9" y="38" width="22" height="30" rx="8" fill="#1B1E24"/><circle cx="15.5" cy="50" r="3.2" fill="#2C313A"/><circle cx="24.5" cy="50" r="3.2" fill="#2C313A"/><rect x="14" y="58" width="12" height="4" rx="2" fill="#2C313A"/><path d="M17 68h6v28l-3 5-3-3v-4l2-2-2-2v-3l2-2-2-2z" fill="#D5DAE1"/></svg><b class="led"></b><span class="wv"><i></i><i></i><i></i></span></span></span>'
            + '<span class="pcv-fx pcv-sun" data-for="ixia-beach"></span>'
            + "".join('<span class="pcv-fx pcv-pol pcv-snap s%d" data-for="ixia-beach"><img src="%sixia-beach-%d-s.webp" alt="" loading="lazy"><b>IXIA Beach</b></span>'
                      % (k + 1, p, n) for k, n in enumerate((0, 7, 2)))
            + '<span class="pcv-fx pcv-ball" data-for="ixia-beach"><i></i></span>'
            + '<span class="pcv-ouzo" aria-hidden="true"><span class="sh"></span><span class="cl"></span><i class="bu"></i><i class="bu"></i><i class="bu"></i><i class="bu"></i>'
              '<span class="ic a"></span><span class="ic b"></span><span class="st"></span><span class="dr a"></span><span class="dr b"></span></span>')

COVER_REEL = {   # short photo reels shown in the preview card (files in img/places/)
    "el-greco": ["tt/7668822919786646806.webp", "el-greco-d1-s.webp", "tt/7670874007356378390.webp", "el-greco-d2-s.webp", "tt/7663869720050830614.webp", "el-greco-1-s.webp"],
    "rock-island": ["rock-island-0-s.webp", "rock-island-2-s.webp", "rock-island-4-s.webp", "rock-island-3-s.webp", "rock-island-1-s.webp"],
    "da-romeo": ["da-romeo-1-s.webp", "da-romeo-0-s.webp", "da-romeo-2-s.webp", "da-romeo-3-s.webp", "da-romeo-4-s.webp"],
    "golden-fish": ["golden-fish-1-s.webp", "golden-fish-3-s.webp", "golden-fish-4-s.webp", "golden-fish-7-s.webp", "golden-fish-6-s.webp"],
    "ixia-beach": ["ixia-beach-0-s.webp", "ixia-beach-1-s.webp", "ixia-beach-7-s.webp", "ixia-beach-2-s.webp", "ixia-beach-6-s.webp"],
}
COVER_VIDEO = {   # spot -> short silent clips (img/places/vid/) made from the business's own videos and photos, shown in a vertical video card
    "el-greco": ["eg-smash-1", "eg-dance-1", "eg-smash-2", "eg-dance-2", "eg-dance-3"],
    "rock-island": ["ri-stage-1", "ri-crowd", "ri-stage-2", "ri-band", "ri-party"],   # from Rock Island's own Facebook reels
    "da-romeo": ["dr-film"],   # one film from Da Romeo's own Instagram videos: the restaurant from across the street, the hall, happy guests, the food, guests again
    "golden-fish": ["gf-front", "gf-sushi", "gf-dishes", "gf-decor", "gf-hall", "gf-guests"],   # from Golden Fish's own Facebook videos: the entrance, the food, then the atmosphere
    "ixia-beach": ["ix-beach"],   # 7s of the beach from IXIA Beach's own Instagram video (no photos, no diners)
    "myway": ["myway-promo"],   # 5s full-screen vertical film (608x1080) from two MY WAY drone videos: office from afar, Fiat 500 cabrio, the fleet
}
COVER_PICS = {   # guide spots: real photos of the place (already on the site, with their credits) in the same tall card as the businesses; x = horizontal focus %
    "lindos-guide": [("hero-lindos-1600-800.webp", "Giles Laurent, CC BY-SA 4.0", 72), ("acropolis-800.webp", "Bernard Gagnon, CC BY-SA 3.0", 60), ("lindos-800.webp", "Ввласенко, CC BY-SA 3.0", 19)],
    "rhodes-old-town-guide": [("knights-800.webp", "Julian Lupyan, CC0", 36), ("walls-800.webp", "dronepicr, CC BY 2.0", 55)],
    "rhodes-7-day-itinerary": [("petaloudes-800.webp", "INDALOMANIA, CC BY-SA 3.0", 40)],
}
COVER_TV = {"rock-island"}   # these play their clips on the TV in the cover picture, not in a separate card
COVER_SIDE = {"rock-island": "right", "el-greco": "left", "da-romeo": "left", "golden-fish": "left", "ixia-beach": "left", "myway": "left"}
COVER_BRAND = {}   # a business's own brand mark in place of the generic icon (MY WAY uses the car icon)
COVER_ICON = {   # icons inside the holo rings
    "food": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 21V3c-2 0-4 2.5-4 6v4h4"/></svg>',
    "night": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/></svg>',
    "beach": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 11a9 9 0 0 1 18 0zM12 11v10M8 21h8"/></svg>',
    "car": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 16.5H3.5a.5.5 0 0 1-.5-.5v-3.1a1.4 1.4 0 0 1 .9-1.3l2.6-1L9 7.6A1.4 1.4 0 0 1 10 7h4.6a1.4 1.4 0 0 1 1.1.5l2.7 3.1 2 .6a1.4 1.4 0 0 1 1.1 1.3V16a.5.5 0 0 1-.5.5H19M9 16.5h6M6.5 10.6h12M12.3 7v3.6"/><circle cx="7" cy="16.5" r="2"/><circle cx="17" cy="16.5" r="2"/></svg>',
    "guide": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
}


def cover_html(lang, root, img):
    hint, open_t, guide_t, read_t = COVER_UI.get(lang, COVER_UI["en"])
    names = dict((p["slug"], p["name"]) for p in PLACES)
    names["myway"] = "MY WAY Rent a Car"
    kinds = dict((p["slug"], (p["cat"], UI[lang]["kind"][p["kind"]])) for p in PLACES)
    kinds["myway"] = ("car", CAR.get(lang, CAR["en"])[0])
    dots = []
    for n, (k, x, y) in enumerate(COVER_SPOTS):
        if k in COVER_PLACES:
            nm, t, sub, href, extra = COVER_PLACES[k].get(lang, COVER_PLACES[k]["en"]), "guide", guide_t, "%sguides/%s/" % (root, k), ' data-guide="%s"' % esc(guide_t)
        else:
            nm, (t, sub), href, extra = names[k], kinds[k], "#", ""
        side = COVER_SIDE.get(k)
        if k in COVER_REEL:
            extra += ' data-reel="%s"' % "|".join(img + "places/" + x for x in COVER_REEL[k])
        if k in COVER_PICS:
            extra += ' data-pics="%s"' % esc("|".join("%s%s~%s~%s" % (img, f, c, x) for f, c, x in COVER_PICS[k]))
        if k in COVER_360:
            extra += ' data-t360="%s" data-t360t="%s"' % (esc(t360_href(COVER_360[k], lang)), esc(T360_BTN.get(lang, T360_BTN["en"]).replace("{x}", nm)))
        if k in COVER_VIDEO:
            extra += ' data-vid="%s"' % "|".join("%splaces/vid/%s.mp4" % (img, x) for x in COVER_VIDEO[k])
            if k in COVER_TV:
                extra += ' data-tv="1"'
        dots.append('<a class="pcv-dot" href="%s" data-k="%s" data-t="%s"%s%s style="left:%s%%;top:%s%%;--n:%d"><span class="core">%s</span>'
                    '<span class="lab" dir="auto"><span class="nm">%s</span><span class="sub">%s</span></span></a>'
                    % (href, k, t, extra, ' data-side="%s"' % side if side else "", x, y, n, COVER_BRAND.get(k) or COVER_ICON[t], esc(nm), esc(sub)))
    return ('<section class="pcv" aria-label="%s" data-open="%s" data-read="%s"><div class="pcv-scroll"><div class="pcv-in"><div class="pcv-art"><div class="pcv-kb">'
            '<img src="%splaces/recommended-cover.webp" srcset="%splaces/recommended-cover-s.webp 1200w, %splaces/recommended-cover.webp 2048w" '
            'sizes="(max-width: 900px) 860px, 1460px" alt="" width="2048" height="1024" fetchpriority="high">%s</div></div></div></div>'
            '<span class="pcv-hint">%s</span>'
            '<div class="pcv-pop" aria-live="polite"><div class="pcv-pop-img"><img class="pcv-pop-logo" alt=""></div><div class="pcv-pop-b"><b></b><span></span><em></em><a href="#"></a></div>'
            '<button type="button" class="pcv-pop-x" aria-label="Close">✕</button></div>'
            '<div class="pcv-vc" role="dialog"><div class="pcv-vc-scr"><div class="pcv-bars"></div><button type="button" class="pcv-vc-x" aria-label="Close">✕</button>'
            '<a class="pcv-vc-360" href="#" hidden>%s<span></span></a><a class="pcv-vc-go" href="#"></a><small class="pcv-vc-cr"></small></div></div></section>'
            % (esc(hint), esc(open_t), esc(read_t), img, img, img, cover_scene(img) + "".join(dots), esc(hint), RING360))


COVER_JS = r"""<script>
(function () {
  var cv = document.querySelector(".pcv"); if (!cv) return;
  var inn = cv.querySelector(".pcv-in"), sc = cv.querySelector(".pcv-scroll"), pop = cv.querySelector(".pcv-pop"), cover = inn.querySelector(".pcv-kb > img");
  var pi = pop.querySelector(".pcv-pop-img"), logo = pi.querySelector(".pcv-pop-logo"), pb = pop.querySelector(".pcv-pop-b");
  var touch = matchMedia("(hover: none)").matches, cur = null, hideT = 0;
  var vc = cv.querySelector(".pcv-vc"), vs = vc.querySelector(".pcv-vc-scr"), vbars = vs.querySelector(".pcv-bars"), vgo = vc.querySelector(".pcv-vc-go"), v360 = vc.querySelector(".pcv-vc-360"), vlist = [], vk = 0;
  var lite = navigator.connection && navigator.connection.saveData;
  var tv = cv.querySelector(".pcv-tv"), tvl = [], tvk = 0;
  function el(d) { return !d ? pop : d.dataset.pics ? vc : !d.dataset.vid || lite ? pop : d.dataset.tv && tv ? tv : vc; }
  var picT = 0, vcr = vc.querySelector(".pcv-vc-cr");
  function picStop() { clearInterval(picT); }
  function pics(d) {   // a guide spot: its photos one after another with a slow zoom, credit under each
    vidStop(); picStop();
    if (vc._k !== d.dataset.k) {
      [].forEach.call(vs.querySelectorAll("video, img.pic"), function (v) { v.remove(); }); vbars.innerHTML = ""; vlist = [];
      vc._k = d.dataset.k;
      vc._p = d.dataset.pics.split("|").map(function (x) { var q = x.split("~"), im = new Image(); im.className = "pic"; im.alt = ""; im.src = q[0]; im.dataset.cr = q[1]; im.style.objectPosition = q[2] + "% 50%"; im.style.setProperty("--o", q[2] + "% 50%"); vs.insertBefore(im, vbars); vbars.appendChild(document.createElement("i")).appendChild(document.createElement("b")); return im; });
      vbars.style.display = vc._p.length > 1 ? "" : "none";
    }
    vs.style.backgroundImage = ""; vc.setAttribute("aria-label", d.querySelector(".nm").textContent);
    vgo.textContent = cv.dataset.read; vgo.href = d.href;
    if (d.dataset.t360) { v360.href = d.dataset.t360; v360.lastChild.textContent = d.dataset.t360t; v360.hidden = false; vc.classList.add("has360"); }
    else { v360.hidden = true; vc.classList.remove("has360"); }
    var n = vc._p.length, k = -1;
    function step() {
      k = (k + 1) % n;
      vc._p.forEach(function (im, i) { im.classList.remove("on"); if (i === k) { void im.offsetWidth; im.classList.add("on"); } });
      [].forEach.call(vbars.children, function (b, i) { b.firstChild.style.transition = "none"; b.firstChild.style.width = i < k ? "100%" : "0"; });
      var b = vbars.children[k]; if (b) { void b.offsetWidth; b.firstChild.style.transition = "width 3.6s linear"; b.firstChild.style.width = "100%"; }
      vcr.textContent = "© " + vc._p[k].dataset.cr;
    }
    step(); if (n > 1) picT = setInterval(step, 3600);
  }
  function tvOn(d) {   // the spot's clips play one after another on the TV in the picture
    var s = tv.querySelector(".pcv-scr");
    if (!tvl.length) tvl = d.dataset.vid.split("|").map(function (u, i) {
      var v = document.createElement("video"); v.muted = true; v.playsInline = true; v.setAttribute("playsinline", ""); v.preload = "none"; v.dataset.src = u;
      v.addEventListener("ended", function () { tvk = (i + 1) % tvl.length; tvPlay(); });
      s.appendChild(v); return v;
    });
    tv.classList.add("vid"); tvPlay();
  }
  function tvPlay() {
    tvl.forEach(function (v, i) { v.classList.toggle("on", i === tvk); if (i !== tvk) v.pause(); });
    var v = tvl[tvk]; vload(v); v.currentTime = 0; v.play().catch(function () {}); if (tvl.length > 1) vload(tvl[(tvk + 1) % tvl.length]);
  }
  function tvStop() { tvl.forEach(function (v) { v.pause(); }); }
  function vidStop() { vlist.forEach(function (v) { v.pause(); }); }
  function vid(d) {
    if (vc._k !== d.dataset.k) {   // build the players for this spot (first one loads now, the next one just ahead of time)
      vidStop(); picStop(); [].forEach.call(vs.querySelectorAll("video, img.pic"), function (v) { v.remove(); }); vbars.innerHTML = ""; vcr.textContent = "";
      vc._k = d.dataset.k; vk = 0;
      var urls = d.dataset.vid.split("|"); vbars.style.display = urls.length > 1 ? "" : "none";   // a single film: no story bars, it just loops
      vlist = urls.map(function (u, i) {
        var v = document.createElement("video"); v.muted = true; v.playsInline = true; v.setAttribute("playsinline", ""); v.preload = "none"; v.dataset.src = u;
        vs.insertBefore(v, vbars); vbars.appendChild(document.createElement("i")).appendChild(document.createElement("b"));
        v.addEventListener("timeupdate", function () { if (i === vk && v.duration) vbars.children[i].firstChild.style.width = v.currentTime / v.duration * 100 + "%"; });
        v.addEventListener("ended", function () { vk = (i + 1) % vlist.length; vplay(); });
        return v;
      });
      var c = d._c, im = c && c.querySelector(".plc-img img"); vs.style.backgroundImage = im ? "url('" + im.currentSrc + "')" : "";
      vc.setAttribute("aria-label", c ? c.querySelector("b").textContent : d.querySelector(".nm").textContent);
    }
    vgo.textContent = cv.dataset.open; vgo.href = d.href; v360.hidden = true; vc.classList.remove("has360");
    vplay();
  }
  function vload(v) { if (v && !v.src) { v.src = v.dataset.src; v.preload = "auto"; } }
  function vplay() {
    vlist.forEach(function (v, i) { v.classList.toggle("on", i === vk); if (i !== vk) v.pause(); });
    [].forEach.call(vbars.children, function (b, i) { b.firstChild.style.width = i < vk ? "100%" : "0"; });
    var v = vlist[vk]; vload(v); v.currentTime = 0; v.play().catch(function () {}); vload(vlist[(vk + 1) % vlist.length]);
  }
  var small = matchMedia("(max-width: 900px)");
  function fit() {   // title, text and the whole picture fit in one screen on wide screens (the picture keeps its 2:1 shape)
    if (small.matches) { cv.style.maxWidth = ""; return; }
    var top = cv.getBoundingClientRect().top + window.scrollY, avail = window.innerHeight - top - 14;
    cv.style.maxWidth = Math.min(1500, Math.max(640, Math.round(avail * 2) + 40)) + "px";
  }
  fit(); addEventListener("resize", fit); addEventListener("load", fit); if (document.fonts) document.fonts.ready.then(fit);
  if (small.matches) requestAnimationFrame(function () { sc.scrollLeft = (sc.scrollWidth - sc.clientWidth) * 0.5; });
  [].forEach.call(cv.querySelectorAll(".pcv-dot"), function (d) {
    if (d.dataset.guide) return;
    var c = document.querySelector('#plc [data-k="' + d.dataset.k + '"]'); if (!c) { d.remove(); return; }
    d.href = c.getAttribute("href"); d._c = c;
  });
  var reelT = 0;
  function stopReel() { clearInterval(reelT); var r = pi.querySelector(".pcv-reel"); if (r) r.remove(); var b = pi.querySelector(".pcv-bars"); if (b) b.remove(); }
  function reel(list) {
    var box = document.createElement("div"), bars = document.createElement("div"), n = list.length, k = -1;
    box.className = "pcv-reel"; bars.className = "pcv-bars";
    list.forEach(function (u) { var im = new Image(); im.src = u; im.alt = ""; box.appendChild(im); bars.appendChild(document.createElement("i")).appendChild(document.createElement("b")); });
    pi.insertBefore(box, logo); pi.insertBefore(bars, logo);
    function step() {
      k = (k + 1) % n;
      [].forEach.call(box.children, function (im, i) { im.classList.toggle("on", i === k); });
      [].forEach.call(bars.children, function (b, i) { b.className = i < k ? "done" : ""; });
      var cur = bars.children[k]; void cur.offsetWidth; cur.className = "run";
    }
    step(); reelT = setInterval(step, 1800);
  }
  function fill(d) {
    var c = d._c;
    stopReel();
    if (d.dataset.reel) reel(d.dataset.reel.split("|"));
    if (c) {
      pi.style.backgroundImage = "url('" + c.querySelector(".plc-img img").currentSrc + "')"; pi.style.backgroundPosition = "center"; pi.style.backgroundSize = "cover";
      logo.src = c.querySelector(".plc-logo").src; logo.style.display = "";
      pb.querySelector("b").textContent = c.querySelector("b").textContent;
      pb.querySelector("span").textContent = c.querySelector(".plc-kind").textContent;
      pb.querySelector("em").textContent = [].map.call(c.querySelectorAll(".plc-hl i"), function (x) { return x.textContent; }).join(" · ");
      pb.querySelector("a").textContent = cv.dataset.open;
    } else {
      var x = parseFloat(d.style.left), y = parseFloat(d.style.top);
      pi.style.backgroundImage = "url('" + cover.currentSrc + "')"; pi.style.backgroundSize = "520% auto"; pi.style.backgroundPosition = x + "% " + y + "%";
      logo.style.display = "none";
      pb.querySelector("b").textContent = d.querySelector(".nm").textContent;
      pb.querySelector("span").textContent = d.dataset.guide;
      pb.querySelector("em").textContent = "";
      pb.querySelector("a").textContent = cv.dataset.read;
    }
    pb.querySelector("a").href = d.href;
  }
  function place(d) {
    var box = el(d);
    if (small.matches || box === tv) return;
    if (box === vc) vc.style.width = cv.offsetHeight < 440 ? Math.round((cv.offsetHeight - 30) * 9 / 16) + "px" : "";
    var r = cv.getBoundingClientRect(), b = d.getBoundingClientRect(), w = box.offsetWidth, h = box.offsetHeight;
    var c = d.querySelector(".core").getBoundingClientRect(), side = d.dataset.side, left, top;
    if (side) {
      left = side === "left" ? c.left - r.left - w - 22 : b.right - r.left + 18;
      top = Math.min(Math.max(c.top - r.top + c.height / 2 - h / 2, 12), Math.max(12, r.height - h - 12));
    } else {
      left = b.left - r.left - 10;
      top = b.top - r.top > h + 30 ? b.top - r.top - h - 14 : b.bottom - r.top + 14;
    }
    if (box === vc) {   // the video card sits near the middle of the cover, but never over the spot and its name
      var lb = d.querySelector(".lab").getBoundingClientRect(), x0 = Math.min(b.left, c.left, lb.width ? lb.left : c.left) - r.left, x1 = Math.max(b.right, c.right, lb.right) - r.left;
      left = (r.width - w) / 2; top = Math.max(12, (r.height - h) / 2);
      if (left < x1 + 18 && left + w > x0 - 18) left = side === "right" ? x1 + 18 : x0 - w - 18;
    }   // the video card sits in the middle of the cover
    left = Math.min(Math.max(left, 12), r.width - w - 12);
    box.style.left = left + "px"; box.style.top = top + "px";
  }
  function show(d) {
    clearTimeout(hideT);
    if (cur) cur.classList.remove("act");
    cur = d; d.classList.add("act"); cv.classList.add("on", "seen");
    inn.style.setProperty("--x", d.style.left); inn.style.setProperty("--y", d.style.top);
    var box = el(d); if (box !== tv) tvStop();
    if (box === vc) { pop.classList.remove("show"); stopReel(); cv.classList.add("vid-on"); if (d.dataset.pics) pics(d); else { picStop(); vid(d); } vc.classList.add("show"); }
    else if (box === tv) { pop.classList.remove("show"); vc.classList.remove("show"); stopReel(); vidStop(); cv.classList.add("vid-on"); tvOn(d); }
    else { vc.classList.remove("show"); cv.classList.remove("vid-on"); vidStop(); fill(d); pop.classList.add("show"); }
    place(d);
    [].forEach.call(cv.querySelectorAll(".pcv-fx"), function (x) { x.classList.toggle("in", x.dataset.for === d.dataset.k); });
    if (small.matches) sc.scrollTo({ left: d.offsetLeft - sc.clientWidth / 2 + 40, behavior: "smooth" });
  }
  function hide() {
    pop.classList.remove("show"); vc.classList.remove("show"); cv.classList.remove("on", "vid-on"); vidStop(); tvStop(); picStop();
    [].forEach.call(cv.querySelectorAll(".pcv-fx.in"), function (x) { x.classList.remove("in"); });
    stopReel();
    if (cur) cur.classList.remove("act"); cur = null;
  }
  function later() { clearTimeout(hideT); hideT = setTimeout(hide, 260); }
  cv.addEventListener("mouseover", function (e) {
    if (touch) return;
    var d = e.target.closest(".pcv-dot"); if (d) { if (d !== cur) show(d); else clearTimeout(hideT); } else if (e.target.closest(".pcv-pop, .pcv-vc, .pcv-tv.vid")) clearTimeout(hideT);
  });
  cv.addEventListener("mouseout", function (e) {
    if (touch) return;
    if (e.target.closest(".pcv-dot, .pcv-pop, .pcv-vc, .pcv-tv.vid") && !(e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest(".pcv-dot, .pcv-pop, .pcv-vc, .pcv-tv.vid"))) later();
  });
  cv.addEventListener("focusin", function (e) { var d = e.target.closest(".pcv-dot"); if (d) show(d); });
  cv.addEventListener("click", function (e) {
    var d = e.target.closest(".pcv-dot");
    if (d && touch && cur !== d) { e.preventDefault(); show(d); return; }
    if (e.target.closest(".pcv-pop-x, .pcv-vc-x")) { hide(); return; }
    if (cur && e.target.closest(".pcv-tv.vid")) { location.href = cur.href; return; }   // the TV opens the business page
    if (!d && !e.target.closest(".pcv-pop, .pcv-vc")) hide();
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && cur) { var d = cur; hide(); d.focus(); } });
  document.addEventListener("click", function (e) { if (cur && !cv.contains(e.target)) hide(); });
  var ready = 0; setTimeout(function () { ready = 1; }, 600);
  sc.addEventListener("scroll", function () { if (ready) cv.classList.add("seen"); if (cur && !small.matches) hide(); }, { passive: true });
  addEventListener("resize", function () { if (cur) place(cur); });
})();
</script>"""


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
  <a class="pli-360" href="%s#tours-360">%s<span>%s</span></a>
</header>
%s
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
%s
</main>""" % (root, esc(u["home"]), esc(u["places"]), esc(ex(lang, "index_lede")), root, RING360, esc(T360_ALL.get(lang, T360_ALL["en"])), cover_html(lang, root, img), esc(u["places"]), tabs, grid, trip_box("ixia", lang, "index") + biz_cta(lang, img[:-4]), esc(u["note"]), COVER_JS)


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
                if (p["slug"], lang) == ("golden-fish", "el"):   # Greeks look for its phone number
                    title = "Golden Fish Ρόδος: τηλέφωνο, ωράριο και σούσι στην Ιξιά"
                desc = p["text"][lang][1][:155]
                head = alts + schema(p, url, lang, site) + '<meta property="og:image" content="%s/img/places/%s-0.jpg">\n' % (site, p["slug"])
                main = body(p, lang, root, img, "../") + JS + DOCK_JS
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
