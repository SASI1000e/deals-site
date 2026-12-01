"""'Rhodes today' on the home page: weather now, 3-day forecast, sea temperature and wave height along the coast.

Data: Open-Meteo forecast and marine APIs (free, no key, CC BY 4.0 - credited on the page). Runs hourly in GitHub
Actions with the other fetchers and writes cache/rhodes_today.json; build_rhodes.py copies it to site/rhodes-today.json.
Visitors' browsers only load our own JSON file.
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "cache", "rhodes_today.json")
TOWN = (36.43, 28.22)   # Rhodes Town
# Stretches of coast (points just offshore; the wave model grid is about 8 km)
SPOTS = [
    ("ixia", 36.458, 28.125), ("faliraki", 36.375, 28.208), ("aq", 36.292, 28.208), ("tsambika", 36.208, 28.208),
    ("lindos", 36.125, 28.208), ("kiotari", 35.958, 27.958), ("kamiros", 36.292, 27.792), ("prasonisi", 35.875, 27.792),
]


def get(url, params):
    req = urllib.request.Request(url + "?" + urllib.parse.urlencode(params), headers={"User-Agent": "rhodestravelers.com"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def main():
    w = get("https://api.open-meteo.com/v1/forecast", {
        "latitude": TOWN[0], "longitude": TOWN[1], "timezone": "Europe/Athens", "forecast_days": 3,
        "current": "temperature_2m,wind_speed_10m,wind_direction_10m,wind_gusts_10m,weather_code",
        "daily": "temperature_2m_max,temperature_2m_min,weather_code"})
    m = get("https://marine-api.open-meteo.com/v1/marine", {
        "latitude": ",".join(str(s[1]) for s in SPOTS), "longitude": ",".join(str(s[2]) for s in SPOTS),
        "timezone": "Europe/Athens", "current": "wave_height,sea_surface_temperature"})
    m = m if isinstance(m, list) else [m]
    spots, sst = [], []
    for (key, _, _), r in zip(SPOTS, m):
        c = r.get("current") or {}
        if c.get("wave_height") is not None:
            spots.append({"k": key, "w": round(c["wave_height"], 1)})
        if c.get("sea_surface_temperature") is not None:
            sst.append(c["sea_surface_temperature"])
    cur, d = w["current"], w["daily"]
    out = {
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
        "now": {"t": round(cur["temperature_2m"]), "wind": round(cur["wind_speed_10m"]), "gust": round(cur["wind_gusts_10m"]),
                "dir": cur["wind_direction_10m"], "code": cur["weather_code"]},
        "days": [{"d": d["time"][i], "max": round(d["temperature_2m_max"][i]), "min": round(d["temperature_2m_min"][i]),
                  "code": d["weather_code"][i]} for i in range(len(d["time"]))],
        "sea": round(sum(sst) / len(sst)) if sst else None,
        "spots": sorted(spots, key=lambda s: s["w"]),
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, separators=(",", ":"))
    print("fetch_today: %d°C, wind %d km/h, sea %s°C, %d coast points" % (out["now"]["t"], out["now"]["wind"], out["sea"], len(spots)))


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # never break the site build because of this block
        print("fetch_today: skipped (%s)" % e, file=sys.stderr)
