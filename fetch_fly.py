"""Cheap return flights in the next 10 days, from major cities worldwide, for the /fly/ page ("Yalla Fly").

Same Travelpayouts token and affiliate setup as fetch_deals.py. Prices come from the Travelpayouts cache of recent
Aviasales searches, so they are "found recently", not live. Writes cache/fly_deals.json.
"""
import json
import re
import os
import sys
import time
import urllib.parse
from datetime import date, datetime, timedelta, timezone

import fetch_deals as FD

OUT = os.path.join(FD.CACHE_DIR, "fly_deals.json")
DAYS = 10
MAX_PRICE = 199         # visitors can choose up to $99 (default), $149 or $199
MAX_AGE = 3             # only prices found in searches from the last 3 days (older ones have often changed)

# Departure cities (Travelpayouts city codes)
ORIGINS = ["TLV", "LON", "MAN", "DUB", "PAR", "BER", "FRA", "MUC", "HAM", "AMS", "BRU", "MAD", "BCN", "LIS",
           "ROM", "MIL", "VIE", "ZRH", "PRG", "BUD", "WAW", "KRK", "CPH", "STO", "OSL", "HEL", "ATH", "IST",
           "BUH", "SOF", "DXB", "NYC", "LAX", "CHI", "MIA", "YTO", "MEX", "SAO", "BKK", "TYO", "SYD", "SIN", "DEL"]


def fetch(token, origin, month):
    params = {"origin": origin, "departure_at": month, "one_way": "false", "currency": "usd",
              "sorting": "price", "unique": "false", "limit": 1000, "page": 1}
    res = FD.http_json(FD.API + "?" + urllib.parse.urlencode(params), token)
    return res.get("data") or []


def age(link, today):
    """Days since the search that found this price (from search_date=DDMMYYYY in the Aviasales link)."""
    m = re.search(r"search_date=(\d{2})(\d{2})(\d{4})", link)
    if not m:
        return 99
    try:
        return (today - date(int(m.group(3)), int(m.group(2)), int(m.group(1)))).days
    except ValueError:
        return 99


def shown_price(r):
    """The price Aviasales expects to show for this ticket (expected_price in the link), else the API price."""
    m = re.search(r"expected_price=(\d+)", r.get("link") or "")
    return int(m.group(1)) if m else int(r["price"])


def main():
    FD.load_env()
    token = os.environ.get("TRAVELPAYOUTS_TOKEN", "").strip()
    if not token:
        print("fetch_fly: no token, skipping")
        return
    cfg = FD.load_config()
    cities = FD.load_city_names(token)
    start = date.today()
    end = start + timedelta(days=DAYS)
    months = sorted({start.strftime("%Y-%m"), end.strftime("%Y-%m")})
    out = {}
    for o in ORIGINS:
        rows = []
        for m in months:
            try:
                rows += fetch(token, o, m)
            except Exception as e:
                print("fetch_fly: %s %s failed: %s" % (o, m, e))
            time.sleep(0.3)
        best, best_direct = {}, {}   # cheapest per destination, and cheapest direct one
        for r in rows:
            d = (r.get("departure_at") or "")[:10]
            b = (r.get("return_at") or "")[:10]
            if not (start.isoformat() <= d <= end.isoformat()) or not r.get("price") or not r.get("destination") or not r.get("link"):
                continue
            if not b or b <= d:   # at least one night away (no same-day returns)
                continue
            k = r.get("destination")
            if k == o or age(r["link"], start) > MAX_AGE:
                continue
            direct = r.get("transfers") == 0 and r.get("return_transfers") == 0
            c = cities.get(k, {})
            x = {"to": k, "city": c.get("name") or k, "cc": c.get("country_code") or "",
                 "p": shown_price(r), "d": d, "r": b, "direct": direct, "l": r.get("link") or ""}
            if k not in best or r["price"] < best[k]["_p"]:
                best[k] = dict(x, _p=r["price"])
            if direct and (k not in best_direct or r["price"] < best_direct[k]["_p"]):
                best_direct[k] = dict(x, _p=r["price"])
        offers = sorted(best.values(), key=lambda x: x["p"])
        keep = [x for x in offers if x["p"] <= MAX_PRICE][:60]
        # a direct flight for destinations whose cheapest option has stops (shown only with "Direct only")
        names = {x["to"] for x in keep}
        keep += [dict(v, alt=1) for k, v in best_direct.items() if k in names and not best[k]["direct"] and v["p"] <= MAX_PRICE]
        keep = sorted(({kk: vv for kk, vv in x.items() if kk != "_p"} for x in keep), key=lambda x: x["p"])
        oc = cities.get(o, {})
        out[o] = {"name": oc.get("name") or o, "cc": oc.get("country_code") or "", "offers": keep}
    data = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "from": start.isoformat(),
            "to": end.isoformat(), "max": MAX_PRICE, "origins": out}
    os.makedirs(FD.CACHE_DIR, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
    n99 = sum(1 for v in out.values() for x in v["offers"] if x["p"] <= MAX_PRICE)
    print("fetch_fly: %d origins, %d offers under $%d" % (len(out), n99, MAX_PRICE))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never break the site build because of this page
        print("fetch_fly: skipped (%s)" % e, file=sys.stderr)
