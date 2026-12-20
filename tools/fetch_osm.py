#!/usr/bin/env python3
import json, time, urllib.parse, urllib.request, urllib.error
from pathlib import Path

BBOX = "33.158,130.395,33.169,130.407"
QUERY = f"""[out:json][timeout:180];
(
  way["highway"]({BBOX});
  way["building"]({BBOX});
  way["waterway"]({BBOX});
  way["natural"="water"]({BBOX});
);
out body geom;"""
ENDPOINTS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
]

def fetch():
    body = urllib.parse.urlencode({"data": QUERY}).encode()
    errors = []
    for attempt in range(4):
        for endpoint in ENDPOINTS:
            try:
                req = urllib.request.Request(endpoint, data=body, headers={
                    "Content-Type": "application/x-www-form-urlencoded",
                    "User-Agent": "Local-Watch-MapImporter/1.0 (GitHub Actions)",
                    "Accept": "application/json",
                })
                with urllib.request.urlopen(req, timeout=210) as response:
                    raw = response.read()
                data = json.loads(raw)
                if "elements" not in data:
                    raise ValueError("Overpass response has no elements")
                return data
            except Exception as exc:
                errors.append(f"{endpoint}: {type(exc).__name__}: {exc}")
        time.sleep(min(30 * (attempt + 1), 120))
    raise RuntimeError("All Overpass endpoints failed:\\n" + "\\n".join(errors))

def feature(geometry, tags):
    return {"type": "Feature", "properties": tags or {}, "geometry": geometry}

def main():
    data = fetch()
    roads, buildings, water = [], [], []
    for el in data["elements"]:
        if el.get("type") != "way" or not el.get("geometry"):
            continue
        nodes = [[p["lon"], p["lat"]] for p in el["geometry"]]
        tags = el.get("tags", {})
        closed = len(nodes) >= 4 and nodes[0] == nodes[-1]
        if "highway" in tags and len(nodes) >= 2:
            roads.append(feature({"type": "LineString", "coordinates": nodes}, tags))
        if "building" in tags and closed:
            buildings.append(feature({"type": "Polygon", "coordinates": [nodes]}, tags))
        if "waterway" in tags and len(nodes) >= 2:
            water.append(feature({"type": "LineString", "coordinates": nodes}, tags))
        if tags.get("natural") == "water" and closed:
            water.append(feature({"type": "Polygon", "coordinates": [nodes]}, tags))
    if not roads or not buildings:
        raise RuntimeError(f"Insufficient OSM data: roads={len(roads)}, buildings={len(buildings)}")
    out = Path("data")
    out.mkdir(exist_ok=True)
    for name, features in [
        ("roads.geojson", roads), ("buildings.geojson", buildings), ("water.geojson", water)
    ]:
        payload = {
            "type": "FeatureCollection",
            "name": name,
            "generator": "Local-Watch GitHub Actions OSM importer",
            "copyright": "© OpenStreetMap contributors",
            "features": features,
        }
        (out / name).write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")
        print(f"Wrote data/{name}: {len(features)} features")
    print(f"OSM elements received: {len(data['elements'])}")

if __name__ == "__main__":
    main()
