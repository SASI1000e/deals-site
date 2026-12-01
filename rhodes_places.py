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

PLACES = [
    {
        "slug": "el-greco", "name": "El Greco", "type": "Restaurant", "cuisine": "Greek", "kind": "restaurant",
        "address": "Ialisou 477, Ialysos 851 01, Rhodes, Greece", "phone": "+30 2241 092867",
        "hours": "10:00-23:30", "schema_hours": "Mo-Su 10:00-23:30",
        "site": "https://el-greco-f2b33256.base44.app/", "photos": 5,
        "alts": ["A table full of Greek dishes at El Greco", "Grilled meat platter with pitta and salad", "A Greek mezze plate", "The terrace of El Greco", "Pitta, dips and Greek starters"],
        "text": {
            "en": ("A Greek restaurant in Ialyssos", "El Greco is a Greek restaurant on Ialisou Street in Ialyssos, on the north-west coast a short drive from Rhodes Town and the airport. The kitchen cooks traditional Greek dishes from family recipes, with fresh local ingredients.", "Open every day from 10:00 to 23:30, so it works for a late breakfast, a long lunch or dinner."),
            "he": ("מסעדה יוונית באיאליסוס", "El Greco היא מסעדה יוונית ברחוב איאליסו באיאליסוס, בחוף הצפון-מערבי, נסיעה קצרה מהעיר רודוס ומשדה התעופה. המטבח מבשל מנות יווניות מסורתיות לפי מתכונים משפחתיים, עם חומרי גלם מקומיים טריים.", "פתוחה כל יום מ-10:00 עד 23:30, כך שהיא מתאימה לארוחת בוקר מאוחרת, לצהריים ארוכים או לארוחת ערב."),
            "de": ("Griechisches Restaurant in Ialyssos", "El Greco ist ein griechisches Restaurant in der Ialisou-Straße in Ialyssos, an der Nordwestküste, nur eine kurze Fahrt von Rhodos-Stadt und dem Flughafen entfernt. Die Küche kocht traditionelle griechische Gerichte nach Familienrezepten, mit frischen Zutaten aus der Region.", "Täglich von 10:00 bis 23:30 Uhr geöffnet – für ein spätes Frühstück, ein langes Mittagessen oder das Abendessen."),
        },
    },
    {
        "slug": "rock-island", "name": "Rock Island", "type": "BarOrPub", "kind": "bar",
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
]

UI = {
    "en": {"area": "Ialyssos", "partner": "Partner", "hours": "Opening hours", "daily": "Every day", "phone": "Phone", "address": "Address",
           "call": "Call", "dir": "Directions", "web": "Website", "home": "Rhodes trip planner", "places": "Recommended in Rhodes",
           "note": "Partner: a business that works with Rhodes Travellers. Opening hours can change, especially outside the summer season, so call ahead.",
           "kind": {"restaurant": "Greek restaurant", "bar": "Live rock bar"}},
    "he": {"area": "איאליסוס", "partner": "שותף", "hours": "שעות פתיחה", "daily": "כל יום", "phone": "טלפון", "address": "כתובת",
           "call": "התקשרו", "dir": "ניווט", "web": "לאתר", "home": "מתכנן הטיול לרודוס", "places": "מומלצים ברודוס",
           "note": "שותף: עסק שעובד עם Rhodes Travellers. שעות הפתיחה יכולות להשתנות, במיוחד מחוץ לעונת הקיץ, אז כדאי להתקשר מראש.",
           "kind": {"restaurant": "מסעדה יוונית", "bar": "בר רוק עם הופעות חיות"}},
    "de": {"area": "Ialyssos", "partner": "Partner", "hours": "Öffnungszeiten", "daily": "Täglich", "phone": "Telefon", "address": "Adresse",
           "call": "Anrufen", "dir": "Route", "web": "Website", "home": "Rhodos-Reiseplaner", "places": "Empfehlungen auf Rhodos",
           "note": "Partner: ein Unternehmen, das mit Rhodes Travellers zusammenarbeitet. Öffnungszeiten können sich ändern, besonders außerhalb der Sommersaison – ruf am besten vorher an.",
           "kind": {"restaurant": "Griechisches Restaurant", "bar": "Rockbar mit Livemusik"}},
}

CSS = """
  .pl-hero { position: relative; min-height: clamp(320px, 52vh, 520px); display: flex; align-items: flex-end; color: #fff; background: #0B2A4A center / cover no-repeat; }
  .pl-hero::before { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,28,50,.15) 30%, rgba(8,28,50,.88)); }
  .pl-hero .wrap { position: relative; padding-top: 30px; padding-bottom: 28px; width: 100%; }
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
    return "https://www.google.com/maps/search/?api=1&query=" + quote(p["name"] + ", " + p["address"])


def body(p, lang, root, img):
    u, (kind_line, d1, d2) = UI[lang], p["text"][lang]
    gal = "".join('<img src="%splaces/%s-%d.webp" alt="%s" loading="lazy" width="800" height="600">' % (img, p["slug"], i, esc(p["alts"][i]))
                  for i in range(1, p["photos"]))
    tel = p["phone"].replace(" ", "")
    return """<main id="main">
<div class="pl-hero" style="background-image:url('%splaces/%s-0.webp')"><div class="wrap">
  <div class="crumbs"><a href="%s">%s</a> › %s</div>
  <div class="pl-id"><img class="pl-logo" src="%splaces/%s-logo.webp" alt="" width="84" height="84">
    <div><span class="pl-tag">%s</span><h1>%s</h1><p class="pl-kind">%s · %s</p></div></div>
</div></div>
<div class="pl-main">
  <div class="pl-text"><p>%s</p><p>%s</p></div>
  <aside class="pl-side"><div class="pl-facts">
    <div><b>%s</b>%s · <bdi dir="ltr">%s</bdi></div>
    <div><b>%s</b><a href="tel:%s"><bdi dir="ltr">%s</bdi></a></div>
    <div><b>%s</b><bdi dir="ltr">%s</bdi></div>
    <div class="pl-btns">
      <a class="btn btn-bloom" href="tel:%s">%s</a>
      <a class="btn btn-line" href="%s" target="_blank" rel="sponsored noopener">%s</a>
      <a class="btn btn-line" href="%s" target="_blank" rel="sponsored noopener">%s</a>
    </div>
  </div></aside>
</div>
<div class="pl-gal">%s</div>
<p class="pl-note">%s</p>
</main>""" % (img, p["slug"], root, esc(u["home"]), esc(u["places"]), img, p["slug"], esc(u["partner"]), esc(p["name"]), esc(u["kind"][p["kind"]]), esc(u["area"]),
              esc(d1), esc(d2), esc(u["hours"]), esc(u["daily"]), esc(p["hours"].replace("-", "–")),
              esc(u["phone"]), esc(tel), esc(p["phone"]), esc(u["address"]), esc(p["address"]),
              esc(tel), esc(u["call"]), esc(maps(p)), esc(u["dir"]), esc(link(p, lang)), esc(u["web"]), gal, esc(u["note"]))


def schema(p, url, lang):
    d = {"@context": "https://schema.org", "@type": p["type"], "name": p["name"], "url": url, "telephone": p["phone"],
         "address": {"@type": "PostalAddress", "streetAddress": p["address"].split(",")[0], "addressLocality": "Ialysos", "postalCode": "85101", "addressCountry": "GR"},
         "openingHours": p["schema_hours"], "sameAs": [p["site"]], "description": p["text"][lang][1],
         "image": url.split("/places/")[0].rsplit("/he", 1)[0].rsplit("/de", 1)[0] + "/img/places/%s-0.jpg" % p["slug"]}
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
