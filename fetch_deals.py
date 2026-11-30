#!/usr/bin/env python3
"""
מושך מ-Travelpayouts (Aviasales Data API) את הטיסות הזולות מתל אביב,
מסנן לטיסות ישירות הלוך-חזור עד המחיר הגבוה ביותר בקונפיג,
ושומר את התוצאה ב-site/deals/deals.js עבור עמוד האתר.

הרצה:
    python3 fetch_deals.py          # נתונים אמיתיים (צריך token בקובץ .env)
    python3 fetch_deals.py --demo   # נתוני דוגמה, בלי token

אין צורך בהתקנת ספריות. עובד עם Python 3.8 ומעלה.
"""
import json
import os
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE_DIR = os.path.join(ROOT, "site", "deals")
CACHE_DIR = os.path.join(ROOT, "cache")
API = "https://api.travelpayouts.com/aviasales/v3/prices_for_dates"
CITIES_URL = "https://api.travelpayouts.com/data/en/cities.json"

# שמות בעברית ליעדים נפוצים מתל אביב. יעד שלא מופיע כאן יוצג בשמו האנגלי.
CITY_HE = {
    "ATH": ("אתונה", "GR"), "SKG": ("סלוניקי", "GR"), "HER": ("הרקליון, כרתים", "GR"),
    "CHQ": ("חאניה, כרתים", "GR"), "RHO": ("רודוס", "GR"), "JMK": ("מיקונוס", "GR"),
    "JTR": ("סנטוריני", "GR"), "CFU": ("קורפו", "GR"), "KGS": ("קוס", "GR"),
    "LCA": ("לרנקה", "CY"), "PFO": ("פאפוס", "CY"),
    "BUD": ("בודפשט", "HU"), "PRG": ("פראג", "CZ"), "VIE": ("וינה", "AT"),
    "BUH": ("בוקרשט", "RO"), "OTP": ("בוקרשט", "RO"), "CLJ": ("קלוז'", "RO"),
    "SOF": ("סופיה", "BG"), "VAR": ("ורנה", "BG"), "BOJ": ("בורגס", "BG"),
    "TBS": ("טביליסי", "GE"), "BUS": ("בטומי", "GE"), "KUT": ("קוטאיסי", "GE"),
    "EVN": ("ירוואן", "AM"), "BAK": ("באקו", "AZ"), "GYD": ("באקו", "AZ"),
    "TIA": ("טירנה", "AL"), "BEG": ("בלגרד", "RS"), "TGD": ("פודגוריצה", "ME"),
    "TIV": ("טיבט", "ME"), "DBV": ("דוברובניק", "HR"), "SPU": ("ספליט", "HR"),
    "ZAG": ("זאגרב", "HR"), "LJU": ("לובליאנה", "SI"), "BTS": ("ברטיסלבה", "SK"),
    "WAW": ("ורשה", "PL"), "KRK": ("קרקוב", "PL"), "KTW": ("קטוביץ", "PL"),
    "VNO": ("וילנה", "LT"), "RIX": ("ריגה", "LV"), "TLL": ("טאלין", "EE"),
    "KIV": ("קישינב", "MD"), "MLA": ("מלטה", "MT"),
    "ROM": ("רומא", "IT"), "MIL": ("מילאנו", "IT"), "VCE": ("ונציה", "IT"),
    "NAP": ("נאפולי", "IT"), "BLQ": ("בולוניה", "IT"), "CTA": ("קטניה", "IT"),
    "PMO": ("פלרמו", "IT"), "BRI": ("בארי", "IT"), "FLR": ("פירנצה", "IT"),
    "PAR": ("פריז", "FR"), "NCE": ("ניס", "FR"), "MRS": ("מרסיי", "FR"), "LYS": ("ליון", "FR"),
    "BER": ("ברלין", "DE"), "MUC": ("מינכן", "DE"), "FRA": ("פרנקפורט", "DE"),
    "LON": ("לונדון", "GB"), "AMS": ("אמסטרדם", "NL"), "BRU": ("בריסל", "BE"),
    "ZRH": ("ציריך", "CH"), "GVA": ("ז'נבה", "CH"), "CPH": ("קופנהגן", "DK"),
    "BCN": ("ברצלונה", "ES"), "MAD": ("מדריד", "ES"), "LIS": ("ליסבון", "PT"),
    "IST": ("איסטנבול", "TR"), "AYT": ("אנטליה", "TR"),
    "DXB": ("דובאי", "AE"), "AUH": ("אבו דאבי", "AE"), "SSH": ("שארם א-שייח'", "EG"),
    "ETH": ("אילת", "IL"), "NYC": ("ניו יורק", "US"),
    "RMO": ("קישינב", "MD"), "AER": ("סוצ'י", "RU"), "KRR": ("קרסנודר", "RU"),
}

COUNTRY_HE = {
    "GR": "יוון", "CY": "קפריסין", "HU": "הונגריה", "CZ": "צ'כיה", "AT": "אוסטריה",
    "RO": "רומניה", "BG": "בולגריה", "GE": "גאורגיה", "AM": "ארמניה", "AZ": "אזרבייג'ן",
    "AL": "אלבניה", "RS": "סרביה", "ME": "מונטנגרו", "HR": "קרואטיה", "SI": "סלובניה",
    "SK": "סלובקיה", "PL": "פולין", "LT": "ליטא", "LV": "לטביה", "EE": "אסטוניה",
    "MD": "מולדובה", "MT": "מלטה", "IT": "איטליה", "FR": "צרפת", "DE": "גרמניה",
    "GB": "בריטניה", "NL": "הולנד", "BE": "בלגיה", "CH": "שווייץ", "DK": "דנמרק",
    "ES": "ספרד", "PT": "פורטוגל", "TR": "טורקיה", "AE": "איחוד האמירויות",
    "EG": "מצרים", "IL": "ישראל", "US": "ארה\"ב", "RU": "רוסיה",
}

AIRLINES = {
    "LY": "אל על", "IZ": "ישראייר", "6H": "ארקיע", "BZ": "Blue Bird", "U8": "TUS",
    "W6": "Wizz Air", "W4": "Wizz Air", "W9": "Wizz Air", "A3": "Aegean",
    "OA": "Olympic", "CY": "Cyprus Airways", "TK": "Turkish", "PC": "Pegasus",
    "FZ": "flydubai", "A9": "Georgian Airways", "RO": "Tarom", "FB": "Bulgaria Air",
    "JU": "Air Serbia", "LO": "LOT", "OS": "Austrian", "LH": "Lufthansa",
    "AZ": "ITA Airways", "VY": "Vueling", "EK": "Emirates", "EY": "Etihad",
    "J2": "AZAL", "A4": "Azimuth", "GQ": "Sky Express", "TO": "Transavia",
    "WZ": "Red Wings",
}


# ---------- עזרים ----------

def load_env():
    path = os.path.join(ROOT, ".env")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def load_config():
    with open(os.path.join(ROOT, "config.json"), encoding="utf-8") as f:
        return json.load(f)


def http_json(url, token=None, timeout=30):
    headers = {"Accept": "application/json", "User-Agent": "deals-site/1.0"}
    if token:
        headers["X-Access-Token"] = token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def month_list(n):
    d = date.today().replace(day=1)
    out = []
    for _ in range(n):
        out.append(d.strftime("%Y-%m"))
        d = (d + timedelta(days=32)).replace(day=1)
    return out


def parse_dt(s):
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        try:
            return datetime.strptime(s[:10], "%Y-%m-%d")
        except ValueError:
            return None


# כתובות דפי ה-eSIM של Airalo לפי מדינה (נבדקו שהן קיימות). מדינה שלא ברשימה → חבילת אירופה.
ESIM_SLUG = {
    "GR": "greece", "CY": "cyprus", "IT": "italy", "HU": "hungary", "RO": "romania",
    "GE": "georgia", "AZ": "azerbaijan", "PL": "poland", "LT": "lithuania", "SK": "slovakia",
    "BG": "bulgaria", "MD": "moldova", "FR": "france", "AM": "armenia", "CZ": "czech-republic",
    "GB": "united-kingdom",
}


def partner_link(cfg, p, ctx):
    """בונה קישור שותפים (tp.media) לכפתור אחד – מלונות / אטרקציות / eSIM / הסעה."""
    target = p["url"]
    for k, v in ctx.items():
        target = target.replace("{%s}" % k, urllib.parse.quote(str(v)) if k == "city_en" else str(v))
    marker = str(cfg.get("marker", ""))
    if p.get("trs") and p.get("p") and p.get("campaign_id") and marker and "PUT_" not in marker:
        q = urllib.parse.urlencode({
            "campaign_id": p["campaign_id"], "marker": marker, "p": p["p"],
            "trs": p["trs"], "u": target,
        })
        return "https://tp.media/r?" + q
    return target


def partner_links(cfg, ctx):
    out = []
    for p in cfg.get("partner_links", []):
        if not p.get("url") or p.get("disabled"):
            continue
        if p.get("key") == "esim" and ctx.get("country") == "RU":
            continue  # Airalo לא מוכר חבילה לרוסיה
        out.append({
            "key": p.get("key"),
            "label": p.get("label", ""),
            "post_label": p.get("post_label", p.get("label", "")).replace("{city_he}", ctx["city_he"]),
            "url": partner_link(cfg, p, ctx),
        })
    return out


def flight_url(cfg, link):
    """קישור לטיסה ב-Aviasales, עטוף בקישור השותפים הרשמי של Travelpayouts (tp.media)."""
    marker = str(cfg.get("marker", ""))
    url = "https://www.aviasales.com" + (link if link.startswith("/") else "/" + link)
    prog = cfg.get("flights_program") or {}
    if marker and "PUT_" not in marker and prog.get("trs") and prog.get("p") and prog.get("campaign_id"):
        return "https://tp.media/r?" + urllib.parse.urlencode({
            "campaign_id": prog["campaign_id"], "marker": marker, "p": prog["p"],
            "trs": prog["trs"], "u": url,
        })
    if marker and "PUT_" not in marker:
        url += ("&" if "?" in url else "?") + "marker=" + urllib.parse.quote(marker)
    return url


def load_city_names(token):
    """שמות ערים באנגלית ומדינה לכל קוד, מתוך Travelpayouts (נשמר במטמון)."""
    os.makedirs(CACHE_DIR, exist_ok=True)
    path = os.path.join(CACHE_DIR, "cities.json")
    fresh = os.path.exists(path) and time.time() - os.path.getmtime(path) < 7 * 86400
    if not fresh:
        try:
            data = http_json(CITIES_URL, token)
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f)
        except Exception as e:  # לא קריטי
            print("  ! לא הצלחתי להוריד רשימת ערים:", e)
    try:
        with open(path, encoding="utf-8") as f:
            return {c["code"]: c for c in json.load(f)}
    except Exception:
        return {}


# ---------- שליפת מחירים ----------

def fetch_month(cfg, token, month, destination=None):
    params = {
        "origin": cfg["origin"],
        "departure_at": month,
        "one_way": "false",
        "direct": "true" if cfg.get("direct_only", True) else "false",
        "currency": cfg.get("currency", "usd"),
        "sorting": "price",
        "unique": "false",
        "limit": 1000,
        "page": 1,
    }
    if destination:
        params["destination"] = destination
    rows = []
    for page in range(1, 4):
        params["page"] = page
        url = API + "?" + urllib.parse.urlencode(params)
        res = http_json(url, token)
        if not res.get("success", True):
            raise RuntimeError(res.get("error") or res)
        batch = res.get("data") or []
        rows.extend(batch)
        if len(batch) < params["limit"]:
            break
        time.sleep(0.3)
    return rows


def fetch_real(cfg, token):
    rows = []
    for m in month_list(cfg.get("months_ahead", 6)):
        try:
            got = fetch_month(cfg, token, m)
            print("  %s: %d תוצאות" % (m, len(got)))
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                sys.exit("שגיאה: ה-token לא תקין או חסר (HTTP %d). בדקו את הקובץ .env" % e.code)
            print("  %s: שגיאה %s, מנסה לפי יעד..." % (m, e.code))
            got = []
        except Exception as e:
            print("  %s: שגיאה %s, מנסה לפי יעד..." % (m, e))
            got = []
        if not got:
            # גיבוי: אם השאילתה לכל היעדים לא החזירה כלום – שואלים יעד-יעד
            for dest in CITY_HE:
                if dest in ("OTP", "GYD"):
                    continue
                try:
                    got.extend(fetch_month(cfg, token, m, dest))
                except Exception:
                    pass
                time.sleep(0.2)
            print("  %s (לפי יעד): %d תוצאות" % (m, len(got)))
        rows.extend(got)
    return rows


def fake_rows(cfg):
    """נתוני דוגמה – רק כדי לראות איך האתר נראה."""
    random.seed(7)
    rows = []
    base = {"LCA": 79, "PFO": 89, "ATH": 109, "SKG": 129, "RHO": 139, "HER": 149,
            "BUD": 139, "PRG": 169, "BUH": 119, "SOF": 129, "VAR": 159, "TBS": 159,
            "BUS": 179, "EVN": 189, "BEG": 189, "TIA": 199, "ROM": 229, "MIL": 189,
            "VIE": 219, "KRK": 199, "LON": 299, "PAR": 289, "BER": 249}
    airlines = ["IZ", "6H", "LY", "W6", "A3", "BZ"]
    today = date.today()
    for dest, p in base.items():
        for _ in range(random.randint(2, 6)):
            dep = today + timedelta(days=random.randint(5, 150))
            nights = random.randint(3, 8)
            price = max(59, p + random.randint(-40, 45))
            ret = dep + timedelta(days=nights)
            rows.append({
                "origin": "TLV", "destination": dest, "price": price,
                "airline": random.choice(airlines), "transfers": 0, "return_transfers": 0,
                "departure_at": dep.isoformat() + "T0%d:30:00+02:00" % random.randint(5, 9),
                "return_at": ret.isoformat() + "T1%d:10:00+02:00" % random.randint(0, 9),
                "link": "/search/TLV%s%s%s1" % (dep.strftime("%d%m"), dest, ret.strftime("%d%m")),
            })
    return rows


# ---------- עיבוד ----------

def build_deals(cfg, rows, cities):
    max_price = max(cfg["tiers"])
    min_n, max_n = cfg.get("min_nights", 1), cfg.get("max_nights", 30)
    today = date.today()
    best = {}
    for r in rows:
        try:
            price = float(r.get("price") or r.get("value"))
        except (TypeError, ValueError):
            continue
        if price > max_price:
            continue
        if cfg.get("direct_only", True) and (r.get("transfers") or r.get("return_transfers")):
            continue
        dep, ret = parse_dt(r.get("departure_at")), parse_dt(r.get("return_at"))
        if not dep or not ret or dep.date() < today:
            continue
        nights = (ret.date() - dep.date()).days
        if nights < min_n or nights > max_n:
            continue
        dest = r.get("destination")
        key = (dest, dep.date(), ret.date())
        if key in best and best[key]["price"] <= price:
            continue
        best[key] = dict(r, price=price, _dep=dep, _ret=ret, _nights=nights)

    deals = []
    for (dest, _, _), r in best.items():
        city = cities.get(dest, {})
        name_he, cc = CITY_HE.get(dest, (None, None))
        cc = cc or city.get("country_code", "")
        city_en = city.get("name") or dest
        checkin, checkout = r["_dep"].strftime("%Y-%m-%d"), r["_ret"].strftime("%Y-%m-%d")
        ctx = {"city_en": city_en, "city_he": name_he or city_en, "checkin": checkin,
               "checkout": checkout, "country": cc, "esim_slug": ESIM_SLUG.get(cc, "europe")}
        # המחיר שמוצג = המחיר שהקישור עצמו מבטיח ל-Aviasales (expected_price), כדי שלא יהיה פער
        exp = urllib.parse.parse_qs(urllib.parse.urlparse(r.get("link") or "").query).get("expected_price")
        try:
            price = int(float(exp[0])) if exp else int(round(r["price"]))
        except ValueError:
            price = int(round(r["price"]))
        deals.append({
            "dest": dest,
            "city_he": name_he or city_en,
            "city_en": city_en,
            "country": cc,
            "country_he": COUNTRY_HE.get(cc, cc),
            "price": price,
            "tier": next(t for t in sorted(cfg["tiers"]) if price <= t),
            "depart": r.get("departure_at"),
            "return": r.get("return_at"),
            "nights": r["_nights"],
            "airline": r.get("airline", ""),
            "airline_name": AIRLINES.get(r.get("airline", ""), r.get("airline", "")),
            "flight_url": flight_url(cfg, r.get("link") or ""),
            "links": partner_links(cfg, ctx),
        })
    deals.sort(key=lambda d: (d["price"], d["depart"]))
    return deals


def main():
    demo = "--demo" in sys.argv
    load_env()
    cfg = load_config()
    token = os.environ.get("TRAVELPAYOUTS_TOKEN", "").strip()

    if demo:
        print("מצב דוגמה: יוצר נתונים מומצאים")
        rows, cities = fake_rows(cfg), {}
        for k, (he, cc) in CITY_HE.items():
            cities[k] = {"name": k, "country_code": cc}
        en = {"LCA": "Larnaca", "PFO": "Paphos", "ATH": "Athens", "SKG": "Thessaloniki",
              "RHO": "Rhodes", "HER": "Heraklion", "BUD": "Budapest", "PRG": "Prague",
              "BUH": "Bucharest", "SOF": "Sofia", "VAR": "Varna", "TBS": "Tbilisi",
              "BUS": "Batumi", "EVN": "Yerevan", "BEG": "Belgrade", "TIA": "Tirana",
              "ROM": "Rome", "MIL": "Milan", "VIE": "Vienna", "KRK": "Krakow",
              "LON": "London", "PAR": "Paris", "BER": "Berlin"}
        for k, v in en.items():
            cities[k]["name"] = v
    else:
        if not token:
            sys.exit("חסר token. העתיקו את .env.example ל-.env והדביקו בו את ה-token, "
                     "או הריצו: python3 fetch_deals.py --demo")
        print("מושך מחירים מ-Travelpayouts...")
        cities = load_city_names(token)
        rows = fetch_real(cfg, token)

    deals = build_deals(cfg, rows, cities)
    out = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "origin": cfg["origin"],
        "currency": cfg.get("currency", "usd").upper(),
        "tiers": sorted(cfg["tiers"]),
        "demo": demo,
        "deals": deals,
    }
    os.makedirs(SITE_DIR, exist_ok=True)
    with open(os.path.join(SITE_DIR, "deals.js"), "w", encoding="utf-8") as f:
        f.write("window.DEALS_DATA = ")
        json.dump(out, f, ensure_ascii=False)
        f.write(";\n")
    with open(os.path.join(SITE_DIR, "deals.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)

    by_tier = {t: sum(1 for d in deals if d["price"] <= t) for t in out["tiers"]}
    print("נשמרו %d דילים. " % len(deals) + ", ".join("עד %d$: %d" % (t, n) for t, n in by_tier.items()))
    if not demo:
        if "PUT_" in str(cfg.get("marker", "")):
            print("  ! שימו לב: לא הוגדר marker בקובץ config.json – הקישורים לא יזכו אתכם בעמלה.")
        for p in cfg.get("partner_links", []):
            if not p.get("disabled") and "partner_id=" not in p.get("url", "") and not (p.get("trs") and p.get("p") and p.get("campaign_id")):
                print("  ! קישורי '%s' עדיין בלי פרטי שותף (trs/p/campaign_id) – אין עליהם עמלה." % p.get("label", p.get("key")))


if __name__ == "__main__":
    main()
