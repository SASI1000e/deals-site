"""A real photo for every destination on the Getaways page (/fly/), from Wikipedia / Wikimedia Commons.

Only freely licensed images (pilicense=free), with author and licence for the credit line. Maps, flags and coats
of arms are skipped. Results are kept in templates/fly_images.json (committed), so each run only looks up new
destinations (at most MAX_NEW per run, to be gentle with Wikipedia).
"""
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
MAP = os.path.join(ROOT, "templates", "fly_images.json")
DEALS = os.path.join(ROOT, "cache", "fly_deals.json")
UA = "RhodesTravellersSiteBuilder/1.0 (static travel site build)"
MAX_NEW = int(os.environ.get("FLY_IMG_MAX", "60"))
SKIP = re.compile(r"(map|flag|coat|arms|locator|location|logo|seal|emblem|\.svg|blank|airport|terminal|stadium|arena)", re.I)
BAD_TITLE = re.compile(r"(airport|stadium|arena|language|gondola|ropeway|necropolis|metropolitan municipality|football|club|university|province|district|county|national park)", re.I)
COUNTRY = {}


def get(url):
    for a in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return json.load(urllib.request.urlopen(req, timeout=15))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(5 * (a + 1))
                continue
            raise
    return {}


def strip(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s or "")).strip()


def norm(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if unicodedata.category(c) != "Mn")


def candidates(city, country):
    """The city's own article first (exact title, then 'City, Country'), then search results that name the city."""
    base = dict(action="query", format="json", prop="pageimages", piprop="thumbnail|name", pithumbsize=640,
                pilicense="free", redirects=1)
    out = []
    r = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(base, titles="%s|%s, %s" % (city, city, country))))
    out += [p for p in (r.get("query") or {}).get("pages", {}).values() if "missing" not in p]
    r = get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(dict(
        base, generator="search", gsrsearch="%s %s city" % (city, country), gsrlimit=5, gsrnamespace=0)))
    out += sorted((r.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
    key = norm(city.split(" ")[0])
    return [p for p in out if key in norm(p.get("title", "")) and not BAD_TITLE.search(p.get("title", ""))]


def find(city, country):
    for p in candidates(city, country):
        name, th = p.get("pageimage"), (p.get("thumbnail") or {}).get("source")
        if not name or not th or SKIP.search(name):
            continue
        m = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(
            action="query", format="json", titles="File:" + name, prop="imageinfo", iiprop="extmetadata|url")))
        info = next(iter((m.get("query") or {}).get("pages", {}).values()), {}).get("imageinfo")
        if not info:
            continue  # file lives on Wikipedia itself (often not free) - skip
        md = info[0].get("extmetadata", {})
        lic = strip((md.get("LicenseShortName") or {}).get("value"))
        if not lic:
            continue
        author = strip((md.get("Artist") or {}).get("value"))[:60] or "Unknown author"
        return {"img": th, "by": author, "lic": lic, "page": info[0].get("descriptionurl", ""), "title": p.get("title")}
    return None


def main():
    try:
        deals = json.load(open(DEALS, encoding="utf-8"))
    except Exception:
        print("fetch_fly_images: no deals yet")
        return
    try:
        known = json.load(open(MAP, encoding="utf-8"))
    except Exception:
        known = {}
    try:
        COUNTRY.update({c["code"]: c["name"] for c in get("https://api.travelpayouts.com/data/en/countries.json")})
    except Exception:
        pass
    todo = {}
    for o in deals["origins"].values():
        for x in o["offers"]:
            if x["to"] not in known:
                todo[x["to"]] = (x["city"], COUNTRY.get(x.get("cc"), ""))
    n = 0
    for code, (city, country) in list(todo.items())[:MAX_NEW]:
        try:
            known[code] = find(city, country) or {}
        except Exception as e:
            print("fetch_fly_images: %s failed: %s" % (code, e))
            continue
        n += 1
        if n % 10 == 0:
            json.dump(known, open(MAP, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
            print("fetch_fly_images: %d/%d" % (n, min(len(todo), MAX_NEW)), flush=True)
        time.sleep(0.2)
    json.dump(known, open(MAP, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print("fetch_fly_images: looked up %d new destinations, %d with a photo in total" % (n, sum(1 for v in known.values() if v)))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("fetch_fly_images: skipped (%s)" % e, file=sys.stderr)
