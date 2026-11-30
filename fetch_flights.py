"""Recently found prices to Rhodes (RHO) for the /flights/ page.

Uses the same Travelpayouts token and affiliate setup as fetch_deals.py. The Travelpayouts price API is a
cache of searches made on Aviasales, so prices are "recently found", not live, and many origins have no data.
Only origins in the site's audience countries are kept; the page hides the block when nothing is left.

    python3 fetch_flights.py      -> writes cache/flight_prices.json
"""
import json
import os
import sys
import time
import urllib.parse
from datetime import datetime, timezone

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
                key = (r["origin"], month, one_way)
                if key not in best or r["price"] < best[key]["price"]:
                    best[key] = {
                        "origin": r["origin"], "city": city.get("name") or r["origin"], "country": city.get("country_code"),
                        "month": month, "one_way": one_way, "price": round(r["price"]),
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


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never break the site build because of this block
        print("fetch_flights: skipped (%s)" % e, file=sys.stderr)
