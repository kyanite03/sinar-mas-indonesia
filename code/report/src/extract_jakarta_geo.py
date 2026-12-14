"""Extract the Jakarta / BSD City inset geometry embedded in web-apps/RTO_offshore_footprint.html.

The web app's drawInset() draws Java (window.JAVA, TopoJSON), the BSD City outline (window.BSDG),
toll roads (window.ROADS), the KRL commuter line (window.RAIL), BSD City, the Fuji Academy benchmark
(FUJI), CGK airport and the RTO delivery sites in P. This script pulls those globals out of the HTML,
decodes the TopoJSON arcs in Python and writes plain lon/lat GeoJSON-like data, clipped to the
Jakarta area, to data/market/jakarta_inset_geo.json for gen_rto_jakarta.py.

Run from the repo root:  .venv/bin/python code/report/src/extract_jakarta_geo.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HTML = ROOT / "web-apps" / "RTO_offshore_footprint.html"
OUT = ROOT / "data" / "market" / "jakarta_inset_geo.json"

BBOX = (106.40, -6.55, 107.10, -6.0)   # lon_min, lat_min, lon_max, lat_max


# ----------------------------------------------------------------------------- HTML parsing
def js_global(src: str, name: str):
    """Decode the JSON literal assigned to window.<name>."""
    i = src.index(f"window.{name}=") + len(f"window.{name}=")
    return json.JSONDecoder().raw_decode(src[i:])[0]


def js_lonlat(src: str, pattern: str) -> list[float]:
    m = re.search(pattern, src)
    if not m:
        raise ValueError(f"pattern not found: {pattern}")
    return [float(m.group(1)), float(m.group(2))]


def js_sites(src: str) -> list[dict]:
    """Parse the provider list P (JS object literals, not JSON) for the fields the inset uses."""
    block = src[src.index("const P=["):src.index("];", src.index("const P=["))]
    out = []
    for prov in re.finditer(r"\{r:(\d+),id:'(\w+)',n:'([^']+)',t:(\d),.*?st:'([^']*)',\s*s:\[(.*?)\]\}", block, re.S):
        rank, pid, name, tier, status, sites = prov.groups()
        for s in re.finditer(r"\{n:'((?:[^'\\]|\\.)*)',c:\[([-\d.]+),([-\d.]+)\]([^{}]*?)d:'((?:[^'\\]|\\.)*)'", sites):
            sname, lon, lat, flags, desc = s.groups()
            out.append(dict(rank=int(rank), id=pid, provider=name, tier=int(tier), provider_status=status,
                            site=sname.replace("\\'", "'"), lon=float(lon), lat=float(lat),
                            historical=int("h:1" in flags), off_inset=int("ix:1" in flags),
                            off_map=int("om:1" in flags), detail=desc.replace("\\'", "'")))
    return out


# ----------------------------------------------------------------------------- TopoJSON
def decode_arcs(topo: dict) -> list[list[list[float]]]:
    """Quantised, delta-encoded arcs -> absolute lon/lat."""
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    arcs = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx
            y += dy
            pts.append([x * sx + tx, y * sy + ty])
        arcs.append(pts)
    return arcs


def ring(arcs, idxs):
    pts = []
    for i in idxs:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]
        pts.extend(a if not pts else a[1:])
    return pts


def topo_polygons(topo: dict) -> list[list[list[list[float]]]]:
    arcs = decode_arcs(topo)
    polys = []
    for g in topo["objects"]["c"]["geometries"]:
        parts = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
        for poly in parts:
            polys.append([ring(arcs, r) for r in poly])
    return polys


# ----------------------------------------------------------------------------- clipping
def clip_ring(pts, bbox):
    """Sutherland-Hodgman clip of a closed ring to an axis-aligned box."""
    x0, y0, x1, y1 = bbox
    edges = [(lambda p: p[0] >= x0, 0, x0), (lambda p: p[0] <= x1, 0, x1),
             (lambda p: p[1] >= y0, 1, y0), (lambda p: p[1] <= y1, 1, y1)]
    for inside, axis, v in edges:
        if not pts:
            break
        res = []
        for i, cur in enumerate(pts):
            prev = pts[i - 1]
            if inside(cur):
                if not inside(prev):
                    res.append(cross(prev, cur, axis, v))
                res.append(cur)
            elif inside(prev):
                res.append(cross(prev, cur, axis, v))
        pts = res
    if pts and pts[0] != pts[-1]:
        pts.append(pts[0])
    return pts if len(pts) >= 4 else []


def cross(p, q, axis, v):
    t = (v - p[axis]) / (q[axis] - p[axis])
    return [p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])]


def in_bbox(c, bbox=BBOX):
    return bbox[0] <= c[0] <= bbox[2] and bbox[1] <= c[1] <= bbox[3]


def any_in(coords):
    if coords and isinstance(coords[0], (int, float)):
        return in_bbox(coords)
    return any(any_in(c) for c in coords)


def r4(coords):
    if coords and isinstance(coords[0], (int, float)):
        return [round(coords[0], 5), round(coords[1], 5)]
    return [r4(c) for c in coords]


def feat(geom_type, coords, **props):
    return {"type": "Feature", "properties": props, "geometry": {"type": geom_type, "coordinates": r4(coords)}}


# ----------------------------------------------------------------------------- main
def main():
    src = HTML.read_text(encoding="utf-8")
    feats = []

    # Land (Java), clipped to the box
    for poly in topo_polygons(js_global(src, "JAVA")):
        rings = [r for r in (clip_ring(rg, BBOX) for rg in poly) if r]
        if rings:
            feats.append(feat("Polygon", rings, layer="land", name="Java"))

    # BSD City outline: k = 'now' (developed) or 'plan' (not yet developed)
    for f in js_global(src, "BSDG")["features"]:
        feats.append(feat(f["geometry"]["type"], f["geometry"]["coordinates"], layer="bsd_outline", k=f["properties"]["k"]))

    # Toll roads
    roads = js_global(src, "ROADS")
    for f in roads["features"]:
        if any_in(f["geometry"]["coordinates"]):
            feats.append(feat(f["geometry"]["type"], f["geometry"]["coordinates"], layer="road", name=f["properties"].get("n")))
    for name, c, anchor in roads.get("labels", []):
        feats.append(feat("Point", c, layer="road_label", name=name, anchor=anchor))

    # KRL commuter line and stations; k: 'end' = terminus, 1 = BSD-area station, 0 = other
    rail = js_global(src, "RAIL")
    feats.append(feat("LineString", rail["line"], layer="rail", name="KRL Rangkasbitung line"))
    for name, x, y, k in rail["stops"]:
        feats.append(feat("Point", [x, y], layer="rail_stop", name=name, k=k))

    # Points of interest
    bsd = js_lonlat(src, r"const BSD=\[([-\d.]+),([-\d.]+)\]")
    feats.append(feat("Point", bsd, layer="bsd", name="BSD City"))
    feats.append(feat("Point", js_lonlat(src, r"const FUJI=\{c:\[([-\d.]+),([-\d.]+)\]"),
                      layer="fuji", name="Fuji Academy", note="Japan caregiver benchmark"))
    feats.append(feat("Point", js_lonlat(src, r"// airport\s*\{const a=proj\(\[([-\d.]+),([-\d.]+)\]\)"),
                      layer="airport", name="Soekarno-Hatta Airport (CGK)"))
    feats.append(feat("Point", js_lonlat(src, r":\[([-\d.]+),([-\d.]+)\]\);svg\.append\('text'\)[^;]*?text\('JAKARTA'\)"),
                      layer="area_label", name="JAKARTA"))

    # RTO delivery sites within the box (historical = concluded; off_inset = outside the web inset frame)
    for s in js_sites(src):
        if s["off_map"] or not in_bbox([s["lon"], s["lat"]]):
            continue
        props = {k: v for k, v in s.items() if k not in ("lon", "lat")}
        feats.append(feat("Point", [s["lon"], s["lat"]], layer="rto_site", **props))

    out = {"type": "FeatureCollection",
           "bbox": list(BBOX),
           "source": "Extracted from web-apps/RTO_offshore_footprint.html by code/report/src/extract_jakarta_geo.py. "
                     "BSD City outline, roads and rail: OpenStreetMap contributors (ODbL); land: Natural Earth.",
           "features": feats}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    counts = {}
    for f in feats:
        counts[f["properties"]["layer"]] = counts.get(f["properties"]["layer"], 0) + 1
    print(f"Wrote {OUT.relative_to(ROOT)}: {counts}")


if __name__ == "__main__":
    main()
