#!/usr/bin/env python3
"""Robust Overpass fetch for the AGENT-005 run.

Same query as the skill's fetch_osm.py, but retries several public Overpass
endpoints and only saves a response that parses as JSON. Falls back to the
official OSM API (XML) if every Overpass mirror fails.

Usage: python fetch_osm_retry.py <out>  (lat/lon/radius are the Mode A target)
Data (c) OpenStreetMap contributors, ODbL.
"""
import json
import math
import sys
import time
import urllib.parse
import urllib.request

LAT, LON, RADIUS = 56.6324963, 47.9089755, 150
UA = {"User-Agent": "city3d-skill/0.1 (+https://github.com/ildargiv/city3d-skill)"}


def overpass():
    around = f"around:{RADIUS * 1.2:.0f},{LAT},{LON}"
    query = f"""[out:json][timeout:180];
(
  nwr({around})[building];
  nwr({around})["building:part"];
  way({around})[highway];
  nwr({around})[landuse];
  nwr({around})[leisure];
  nwr({around})[natural];
  nwr({around})[waterway];
  nwr({around})[amenity];
  nwr({around})[place=square];
);
(._;>;);
out body;"""
    body = urllib.parse.urlencode({"data": query}).encode()
    urls = [
        "https://overpass.kumi.systems/api/interpreter",
        "https://overpass-api.de/api/interpreter",
        "https://overpass.private.coffee/api/interpreter",
    ]
    for i in range(6):
        url = urls[i % len(urls)]
        try:
            req = urllib.request.Request(url, data=body, headers=UA)
            with urllib.request.urlopen(req, timeout=180) as r:
                data = r.read()
            d = json.loads(data)
            print(f"OK {url}: {len(d.get('elements', []))} elements")
            return data, "json"
        except Exception as e:  # busy mirrors answer 429/502/504
            print(f"{url}: {e!r}"[:200], file=sys.stderr)
            time.sleep(3 * (i + 1))
    return None, None


def osm_api():
    # 150 m box around the tower, padded; official OSM API returns .osm XML.
    dlat = RADIUS / 111320.0
    dlon = RADIUS / (111320.0 * math.cos(math.radians(LAT)))
    bbox = f"{LON - dlon:.6f},{LAT - dlat:.6f},{LON + dlon:.6f},{LAT + dlat:.6f}"
    url = f"https://api.openstreetmap.org/api/0.6/map?bbox={bbox}"
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=180) as r:
        data = r.read()
    print(f"OK OSM API bbox={bbox}: {len(data)} bytes xml")
    return data, "osm"


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "source/map.json"
    data, kind = overpass()
    if data is None:
        print("Overpass unavailable, falling back to the official OSM API", file=sys.stderr)
        data, kind = osm_api()
        out = out.rsplit(".", 1)[0] + ".osm"
    with open(out, "wb") as f:
        f.write(data)
    print(f"saved {out}")


if __name__ == "__main__":
    main()
