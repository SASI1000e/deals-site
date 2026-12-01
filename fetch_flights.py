"""Recently found prices to Rhodes (RHO) for the /flights/ page.

Uses the same Travelpayouts token and affiliate setup as fetch_deals.py. The Travelpayouts price API is a
cache of searches made on Aviasales, so prices are "recently found", not live, and many origins have no data.
Only origins in the site's audience countries are kept; the page hides the block when nothing is left.

    python3 fetch_flights.py      -> writes cache/flight_prices.json
"""
import json
import os
import re
import sys
import time
import urllib.parse
from datetime import date, datetime, timezone

import fetch_deals as FD

OUT = os.path.join(FD.CACHE_DIR, "flight_prices.json")
# Countries of our readers (Travelpayouts country codes) - origins elsewhere are ignored
AUDIENCE = {"GB", "IE", "DE", "AT", "CH", "NL", "BE", "LU", "FR", "IT", "ES", "PT", "SE", "NO", "DK", "FI",
            "PL", "CZ", "SK", "HU", "IL", "GR", "CY", "RO", "BG", "SI", "HR", "EE", "LV", "LT", "MT", "IS"}
MONTHS = 12


def fetch(token, month, one_way):
    params = {"destination": "RHO", "departure_at": month, "one_way": "true" if one_way else "false",
              "currency": "eur", "sorting": "price", "unique": "false", "limit": 1000, "page": 1}
    res = FD.http_json(FD.API + "?" + urllib.parse.urlencode(params), token)
    return res.get("data") or []


def main():
    FD.load_env()
    token = os.environ.get("TRAVELPAYOUTS_TOKEN", "").strip()
    if not token:
        print("fetch_flights: no token, skipping")
        return
    cfg = FD.load_config()
    cities = FD.load_city_names(token)
    best = {}
    for month in FD.month_list(MONTHS):
        for one_way in (False, True):
            try:
                rows = fetch(token, month, one_way)
            except Exception as e:
                print("fetch_flights: %s %s failed: %s" % (month, "one-way" if one_way else "return", e))
                continue
            for r in rows:
                city = cities.get(r.get("origin"), {})
                if city.get("country_code") not in AUDIENCE or not r.get("price") or not r.get("link"):
                    continue
                if _age(r["link"], datetime.now(timezone.utc).date()) > OPT_MAX_AGE:   # only prices found in the last week
                    continue
                key = (r["origin"], month, one_way)
                if key not in best or r["price"] < best[key]["price"]:
                    best[key] = {
                        "origin": r["origin"], "city": city.get("name") or r["origin"], "country": city.get("country_code"),
                        "month": month, "one_way": one_way, "price": _shown(r), "found": _found(r["link"]),
                        "depart": (r.get("departure_at") or "")[:10], "return": (r.get("return_at") or "")[:10],
                        "direct": r.get("transfers") == 0 and (one_way or r.get("return_transfers") == 0),
                        "url": FD.flight_url(cfg, r["link"]),
                    }
            time.sleep(0.4)
    out = {"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "currency": "EUR",
           "rows": sorted(best.values(), key=lambda x: (x["price"], x["month"]))}
    os.makedirs(FD.CACHE_DIR, exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False)
    print("fetch_flights: %d prices from %d origins" % (len(out["rows"]), len({r["origin"] for r in out["rows"]})))
    fetch_options(token)


# Return-flight options shown as cards in the home page flight search (one query per departure city there)
OPT_OUT = os.path.join(FD.CACHE_DIR, "rhodes_options.json")
OPT_ORIGINS = ["LON", "MAN", "BHX", "BRS", "EMA", "LBA", "NCL", "LPL", "EDI", "GLA", "BFS", "DUB", "BER", "FRA", "MUC", "DUS",
               "HAM", "CGN", "STR", "VIE", "ZRH", "AMS", "BRU", "PAR", "ROM", "MIL", "MAD", "STO", "OSL", "CPH", "HEL", "WAW",
               "PRG", "BUD", "ATH", "TLV", "NYC"]
OPT_MAX_AGE = 7   # days since the price was found in a search


def _age(link, today):
    m = re.search(r"search_date=(\d{2})(\d{2})(\d{4})", link or "")
    if not m:
        return 99
    try:
        return (today - date(int(m.group(3)), int(m.group(2)), int(m.group(1)))).days
    except ValueError:
        return 99


def _shown(r):
    """The price Aviasales expects to show for this ticket (expected_price in the link), else the API price."""
    m = re.search(r"expected_price=(\d+)", r.get("link") or "")
    return int(m.group(1)) if m else round(r["price"])


def _found(link):
    """Date of the search that found this price, YYYY-MM-DD ('' if unknown)."""
    m = re.search(r"search_date=(\d{2})(\d{2})(\d{4})", link or "")
    return "%s-%s-%s" % (m.group(3), m.group(2), m.group(1)) if m else ""


def fetch_options(token):
    today, out = datetime.now(timezone.utc).date(), {}
    for o in OPT_ORIGINS:
        params = {"origin": o, "destination": "RHO", "one_way": "false", "currency": "eur", "sorting": "price",
                  "unique": "false", "limit": 1000, "page": 1}
        try:
            rows = FD.http_json(FD.API + "?" + urllib.parse.urlencode(params), token).get("data") or []
        except Exception as e:
            print("fetch_flights: options %s failed: %s" % (o, e))
            continue
        best = {}
        for r in rows:
            d, b = (r.get("departure_at") or "")[:10], (r.get("return_at") or "")[:10]
            if not (d and b and r.get("price") and r.get("link")) or _age(r["link"], today) > OPT_MAX_AGE:
                continue
            if d < today.isoformat():
                continue
            k = (d, b)
            if k not in best or r["price"] < best[k][2]:
                best[k] = [d, b, _shown(r), int(r.get("transfers") == 0 and r.get("return_transfers") == 0), r["link"]]
        if best:
            out[o] = sorted(best.values(), key=lambda x: x[2])
        time.sleep(0.3)
    with open(OPT_OUT, "w", encoding="utf-8") as f:
        json.dump({"updated": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"), "origins": out}, f, ensure_ascii=False, separators=(",", ":"))
    print("fetch_flights: %d card options from %d cities" % (sum(len(v) for v in out.values()), len(out)))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never break the site build because of this block
        print("fetch_flights: skipped (%s)" % e, file=sys.stderr)
