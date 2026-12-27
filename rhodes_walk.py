"""The 3D walk through Rhodes Old Town: /guides/rhodes-walk/ in English, /<lang>/guides/rhodes-walk/ in the other languages.

Texts live in templates/walk/<lang>.txt, five parts divided by a "##" line: the interface (one line each, in the order the
player expects), the 15 stop names, the 15 stories (lead|story|look for), the notes along the way and the timeline.
The player itself is site/walk/ (built from walk_src/, see the README there). Ten stops use the words Kapetan Nikos already
says in the Old Town 360 tour; make_voices.py speaks the rest, because the texts sit in the same "tour-i18n" block.
"""
import hashlib
import html
import json
import os
import re

import rhodes_tours as RT

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
TEXT_DIR = os.path.join(ROOT_DIR, "templates", "walk")
SLUG = "rhodes-walk"
SITE = RT.SITE
esc = html.escape
NIKOS = [0, 1, 2, 3, 4, 5, 6, 7, 10, 9] + [None] * 5   # which stop of the 360 tour has the same place
GEO = [(36.446, 28.22282), (36.44524, 28.22404), (36.44382, 28.22438), (36.44466, 28.22347), (36.44478, 28.22744), (36.44503, 28.22606), (36.44397, 28.2276), (36.44358, 28.22812),
       (36.44397, 28.22854), (36.44281, 28.22957), (36.44558, 28.22706), (36.44302, 28.22489), (36.44145, 28.22632), (36.44279, 28.2307), (36.44003, 28.22803)]
C14 = {"en": "14th century", "he": "המאה ה־14", "el": "14ος αιώνας", "fr": "XIVe siècle", "de": "14. Jahrhundert", "it": "XIV secolo", "es": "siglo XIV",
       "nl": "14e eeuw", "pl": "XIV wiek", "cs": "14. století", "hu": "14. század", "sv": "1300-talet", "da": "1300-tallet", "no": "1300-tallet", "fi": "1300-luku"}
WHEN = ["1512", "1856 · 1937–1940", "1522 · 1808", "1850+", "1440–1489", "1492", None, "1507", "1478", "23.7.1944", "1309", "1765", "1588", "", "1480 · 1522"]


def read(lang):
    with open(os.path.join(TEXT_DIR, lang + ".txt"), encoding="utf-8") as fh:
        ui, names, stories, notes, years = [p.strip("\n").split("\n") for p in re.split(r"^##\n", fh.read(), flags=re.M)]
    assert (len(ui), len(names), len(stories), len(notes)) == (61, 15, 15, 14), lang
    return ui, names, [s.split("|") for s in stories], [n.split("|") for n in notes], [y.split("|") for y in years]


def nikos_clips(rh_dir):
    path = os.path.join(rh_dir, "guides", "rhodes-immersive-360", "index.html")
    try:
        with open(path, encoding="utf-8") as fh:
            return json.loads(re.search(r'<script id="clips" type="application/json">(.+?)</script>', fh.read(), re.S)[1])
    except (OSError, TypeError, ValueError):
        return {}


TEXTURES = "sandstone_blocks_04 sandstone_blocks_05 sandstone_blocks_08 beige_wall_001 cobblestone_floor_08 large_pebbles leafy_grass wood_shutter".split()


def make_textures(folder):
    """The stone, plaster and grass pictures of the 3D walk (Poly Haven, CC0) as WebP, a third of the size.
    One that cannot be made is left out: the player then takes the original."""
    import io
    import urllib.request
    os.makedirs(folder, exist_ok=True)
    for name in TEXTURES:
        out = os.path.join(folder, name + ".webp")
        if os.path.exists(out):
            continue
        url = "https://dl.polyhaven.org/file/ph-assets/Textures/jpg/1k/%s/%s_diff_1k.jpg" % (name, name)
        try:
            from PIL import Image
            req = urllib.request.Request(url, headers={"User-Agent": "RhodesTravelersBuild/1.0 (https://rhodestravelers.com)"})
            im = Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=30).read())).convert("RGB")
            im.save(out, "WEBP", quality=85, method=6)
        except Exception as e:
            print("walk texture %s: %s" % (name, e))


def build_walk(rh_dir, gyg_url, languages, ad_txt):
    make_textures(os.path.join(ROOT_DIR, "site", "walk", "tex"))
    names, clips, urls = dict(languages), nikos_clips(rh_dir), []
    with open(os.path.join(TEXT_DIR, "page.html"), encoding="utf-8") as fh:
        page_t = fh.read()
    with open(os.path.join(ROOT_DIR, "site", "walk", "app.js"), "rb") as fh:
        ver = hashlib.sha1(fh.read()).hexdigest()[:8]
    alts = "\n".join('<link rel="alternate" hreflang="%s" href="%s">' % (RT.HREFLANG.get(c, c), RT.tour_url(SLUG, c)) for c in RT.LANG_ORDER)
    alts += '\n<link rel="alternate" hreflang="x-default" href="%s">' % RT.tour_url(SLUG, "en")
    options = lambda code: "".join('<option value="%s"%s>%s</option>' % (RT.tour_url(SLUG, c)[len(SITE):], " selected" if c == code else "", esc(names.get(c, c))) for c in RT.LANG_ORDER)
    for code in RT.LANG_ORDER:
        ui, stop_names, stories, notes, years = read(code)
        said, stops = clips.get(code) or {}, []
        for i, (name, (lead, body, look)) in enumerate(zip(stop_names, stories)):
            n, story, audio = NIKOS[i], lead + " " + body, None
            if n is not None and n < len(said.get("captions", [])):
                story, audio = said["captions"][n], (said.get("audio") or [None] * 13)[n] or None
            stops.append({"name": name, "when": years[0][0] if WHEN[i] is None else "\u2066%s\u2069" % WHEN[i] if WHEN[i] else C14[code], "lead": lead, "body": body,
                          "look": look[:1].upper() + look[1:], "story": story, "audio": audio})
        home = "/" if code == "en" else "/%s/" % code
        book = gyg_url("Rhodes Old Town walking tour", SLUG, code)
        back = [home + "#tours-360", RT.HOME_TXT[code][0]]
        data = {code: {"ui": ui, "home": home, "all": back, "book": book, "stops": stops, "notes": notes, "timeline": years}}
        url, title = RT.tour_url(SLUG, code), ui[0]
        ld = {"@context": "https://schema.org", "@graph": [
            {"@type": "TouristTrip", "name": title, "description": ui[1], "url": url, "image": SITE + "/img/rhodes-walk.jpg", "inLanguage": RT.HREFLANG.get(code, code),
             "isAccessibleForFree": True, "provider": {"@type": "Organization", "name": "Rhodes Travellers", "url": SITE + "/"},
             "itinerary": {"@type": "ItemList", "numberOfItems": 15, "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "item": {"@type": "TouristAttraction", "name": s["name"],
                  "geo": {"@type": "GeoCoordinates", "latitude": GEO[i][0], "longitude": GEO[i][1]}}} for i, s in enumerate(stops)]}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Rhodes Travellers", "item": SITE + home},
                                                            {"@type": "ListItem", "position": 2, "name": title, "item": url}]}]}
        lst = "".join('<li><h3>%s</h3><p class="when">%s</p><p class="lead">%s</p><p>%s</p><p class="look"><b>%s:</b> %s</p></li>'
                      % (esc(s["name"]), esc(s["when"]), esc(s["lead"]), esc(s["body"]), esc(ui[25]), esc(s["look"])) for s in stops)
        old = dict(RT.OLDER_TOURS)["rhodes-immersive-360"]
        rep = {"HTITLE": esc(title + " | Rhodes Travellers"), "TITLE": esc(title), "DESC": esc(ui[1]), "LANG": RT.HREFLANG.get(code, code), "CODE": code, "ALL_URL": back[0], "ALL": esc(back[1]), "ARROW": "→" if code == "he" else "←",
               "DIR": "rtl" if code == "he" else "ltr", "URL": url, "ALTS": alts, "OPTIONS": options(code), "HOME": home, "VER": ver,
               "START": esc(RT.START_TXT.get(code, RT.START_TXT["en"])), "META": esc("%s · %s · %s" % (RT.HOME_TXT[code][2].replace("{n}", "15"), RT.HOME_TXT[code][3], "3D")),
               "STOPS_H": esc(RT.STOPS_H.get(code, RT.STOPS_H["en"])), "STOPS": lst, "TIME_H": esc(ui[29]), "TIME_P": esc(ui[30]),
               "YEARS": "".join("<li><b>%s</b><span>%s</span></li>" % (esc(y), esc(t)) for y, t in years), "LOADING": esc(ui[36]),
               "BOOK": esc(ui[46]), "BOOK_URL": esc(book), "AD": esc(ad_txt.get(code, ad_txt["en"])), "OLD": esc(old.get(code, old["en"])),
               "OLD_URL": "/guides/rhodes-immersive-360/?lang=" + code, "LD": json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"),
               "DATA": json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}
        page = re.sub(r"__([A-Z_]+?)__", lambda m: rep[m[1]], page_t)
        folder = os.path.join(rh_dir, *([] if code == "en" else [code]), "guides", SLUG)
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page)
        urls.append(url[len(SITE) + 1:])
    return urls


def more_tile():
    """The walk among the other tours, in the Old Town 360 page's "More" panel."""
    return {"slug": SLUG, "title": {c: read(c)[0][0] for c in RT.LANG_ORDER}, "n": 15, "c": ("#A14A00", "#FF8A1F")}


BANNER_CSS = """
.walk3d{position:relative;display:grid;align-content:end;justify-items:start;gap:8px;min-height:clamp(300px,34vw,440px);margin:0 0 22px;padding:clamp(18px,3vw,34px);border-radius:22px;overflow:hidden;color:#fff;text-decoration:none;box-shadow:0 18px 40px -22px rgba(11,42,74,.55)}
.walk3d img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .6s}.walk3d:hover img{transform:scale(1.03)}
.walk3d::after{content:"";position:absolute;inset:0;background:linear-gradient(to top,rgba(5,22,36,.9) 0%,rgba(5,22,36,.5) 45%,rgba(5,22,36,0) 80%)}
.walk3d>:not(img){position:relative;z-index:1}.walk3d b{font-size:clamp(24px,3.2vw,38px);line-height:1.12;max-width:22ch}.walk3d small{font-size:15.5px;line-height:1.45;max-width:62ch}
.walk3d em{font-style:normal;background:#ff8a1f;color:#1b1206;font-weight:700;border-radius:999px;padding:11px 22px;margin-top:4px}.walk3d i{font-style:normal;background:#fff;color:#102f46;font-size:12px;font-weight:700;border-radius:999px;padding:3px 11px}
@media (prefers-reduced-motion:reduce){.walk3d img{transition:none}.walk3d:hover img{transform:none}}
"""


def banner(lang, root):
    """The wide card that opens the walk, for the home page."""
    ui = read(lang)[0]
    return ('<style>%s</style><a class="walk3d" href="%s"><img src="%simg/rhodes-walk-1600.webp" srcset="%simg/rhodes-walk-800.webp 800w, %simg/rhodes-walk-1600.webp 1600w" sizes="(max-width:1200px) 100vw, 1200px" '
            'alt="" width="1600" height="900" loading="lazy" decoding="async"><i>%s</i><b>%s</b><small>%s</small><em>%s</em></a>\n'
            % (BANNER_CSS, RT.tour_url(SLUG, lang)[len(SITE):], root, root, root, esc(RT.HOME_TXT[lang][4]), esc(ui[0]), esc(ui[1]), esc(RT.START_TXT.get(lang, RT.START_TXT["en"]))))
