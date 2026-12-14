"""Generate Figure 2.11 (09_rto_jakarta.png): RTO delivery sites near BSD City, with the Fuji Academy
caregiver benchmark, in LLV house style and landscape at report text width.

Replaces the screenshot of the Greater Jakarta inset in web-apps/RTO_offshore_footprint.html. All
geometry and positions come from data/market/jakarta_inset_geo.json, written by
extract_jakarta_geo.py from the same web app; distances are great-circle (haversine) from BSD City.

Run from the repo root:  .venv/bin/python code/report/src/gen_rto_jakarta.py
"""
from __future__ import annotations

import json
import math

import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, PathPatch
from matplotlib.path import Path as MPath

import llv_style as st

ROOT = st.repo_root()
GEO = ROOT / "data" / "market" / "jakarta_inset_geo.json"
OUT_BASE = ROOT / "figures" / "3_delivery_model" / "09_rto_jakarta"

# Map frame (lon/lat). TSDC (107.00 E) is deliberately east of the frame and gets an edge pointer.
LON0, LON1 = 106.43, 106.975
LAT0, LAT1 = -6.36, -6.06

SEA = "#F2F6FA"          # as 08_rto_map
LAND = "#FDEBD8"         # Indonesia fill in 08_rto_map
ROAD = "#D9B892"
RAIL = "#4D4D4D"
BSD_NOW = "#C9CED6"
BSD_PLAN = "#EEF0F3"

# Report labels and delivery status (filled = ongoing, hollow = concluded). The web app flags only
# Holmesglen's UMT centre as historical (h:1); The Gordon's pilot (July-August 2026) has since
# concluded, so it is drawn hollow here although the web app still shows it as current.
SITE_NOTE = {
    "hol": ("Universitas Muhammadiyah Tangerang", "English centre, 2014–2020 (concluded)", True),
    "gor": ("Butchery Training Centre, Jakarta", "Pilot, July–August 2026 (concluded)", True),
    "une": ("Binawan University, Jakarta", "Cert III Individual Support, online (ongoing)", False),
}
TIER_COL = {1: st.NAVY, 2: st.BLUE}
DISPLAY = {"UNE": "UNE Partnerships"}

# Label block placement: top corner of the block, in points from the marker, and alignment
LABEL_OFF = {"hol": (-9, 13, "right"),
             "gor": (-8, 27, "right"),
             "une": (6, -9, "center")}


def haversine_km(a, b):
    r = math.pi / 180
    dlat, dlon = (b[1] - a[1]) * r, (b[0] - a[0]) * r
    x = math.sin(dlat / 2) ** 2 + math.cos(a[1] * r) * math.cos(b[1] * r) * math.sin(dlon / 2) ** 2
    return 2 * 6371 * math.asin(math.sqrt(x))


def geo_circle(c, km, n=180):
    """Points at a fixed great-circle distance from c."""
    r = math.pi / 180
    d = km / 6371
    lat1, lon1 = c[1] * r, c[0] * r
    pts = []
    for i in range(n + 1):
        b = 2 * math.pi * i / n
        lat2 = math.asin(math.sin(lat1) * math.cos(d) + math.cos(lat1) * math.sin(d) * math.cos(b))
        lon2 = lon1 + math.atan2(math.sin(b) * math.sin(d) * math.cos(lat1), math.cos(d) - math.sin(lat1) * math.sin(lat2))
        pts.append((lon2 / r, lat2 / r))
    return pts


def polygons(geom):
    return [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]


def poly_patch(rings, **kw):
    verts, codes = [], []
    for rg in rings:
        verts += [tuple(p) for p in rg]
        codes += [MPath.MOVETO] + [MPath.LINETO] * (len(rg) - 2) + [MPath.CLOSEPOLY]
    return PathPatch(MPath(verts, codes), **kw)


def halo(w=2.6, col=LAND):
    return [pe.withStroke(linewidth=w, foreground=col)]


def main():
    st.setup()
    geo = json.loads(GEO.read_text(encoding="utf-8"))
    by = {}
    for f in geo["features"]:
        by.setdefault(f["properties"]["layer"], []).append(f)
    pt = lambda layer: by[layer][0]["geometry"]["coordinates"]
    bsd, fuji, cgk, jkt = pt("bsd"), pt("fuji"), pt("airport"), pt("area_label")

    # Figure height follows the map: equal-area-looking frame (1 deg lon = cos(lat) x 1 deg lat)
    kx = math.cos(math.radians((LAT0 + LAT1) / 2))
    W = st.TEXT_WIDTH_MM * st.MM
    map_w = W - 0.08 - 0.05
    map_h = map_w * (LAT1 - LAT0) / ((LON1 - LON0) * kx)
    top_in, bottom_in = 0.50, 0.40
    H = map_h + top_in + bottom_in
    fig = plt.figure(figsize=(W, H), dpi=st.DPI)
    st.frame_figure(
        fig, "report",
        "Three Australian RTOs have delivered within 25 km of BSD City",
        "Ongoing and concluded delivery sites around BSD City, with the Fuji Academy caregiver benchmark",
    )
    source_line(fig, "Source: provider and partner announcements (§2.3.4); BSD City outline and roads "
                     "© OpenStreetMap contributors (ODbL); Fuji Academy: Pasardana (Nov 2025).")
    ax = fig.add_axes([0.08 / W, bottom_in / H, map_w / W, map_h / H])
    ax.set_facecolor(SEA)
    ax.set_xlim(LON0, LON1)
    ax.set_ylim(LAT0, LAT1)
    ax.set_aspect(1 / kx, adjustable="box", anchor="C")
    ax.set_xticks([])
    ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_color(st.BORDER)
        sp.set_linewidth(0.6)

    # Land
    for f in by["land"]:
        for rings in polygons(f["geometry"]):
            ax.add_patch(poly_patch(rings, fc=LAND, ec="none", zorder=1))

    # Toll roads
    for f in by["road"]:
        g = f["geometry"]
        lines = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
        for ln in lines:
            xs, ys = zip(*ln)
            ax.plot(xs, ys, color=ROAD, lw=0.7, solid_capstyle="round", zorder=2)

    # BSD City outline: not yet developed beneath developed
    for f in sorted(by["bsd_outline"], key=lambda f: f["properties"]["k"] != "plan"):
        plan = f["properties"]["k"] == "plan"
        for rings in polygons(f["geometry"]):
            ax.add_patch(poly_patch(rings, fc=BSD_PLAN if plan else BSD_NOW, ec=st.GREY,
                                    lw=0.6, ls=(0, (2.5, 1.5)) if plan else "-", zorder=3))

    # KRL commuter line
    xs, ys = zip(*by["rail"][0]["geometry"]["coordinates"])
    ax.plot(xs, ys, color=st.WHITE, lw=3.2, solid_capstyle="round", zorder=4)
    ax.plot(xs, ys, color=RAIL, lw=1.3, solid_capstyle="round", zorder=4)
    for f in by["rail_stop"]:
        x, y = f["geometry"]["coordinates"]
        big = f["properties"]["k"] == 1
        ax.plot(x, y, "o", ms=3.6 if big else 2.4, mfc=st.WHITE, mec=RAIL, mew=0.9 if big else 0.7, zorder=5)
        n = f["properties"]["name"]
        if f["properties"]["k"] == "end":
            ax.annotate(f"{n} (central Jakarta)", (x, y), xytext=(-5, 0), textcoords="offset points",
                        fontsize=6.5, color=INK2, ha="right", va="center", zorder=9, path_effects=halo())
        elif n.startswith("Cisauk"):
            ax.annotate(f"{n} station", (x, y), xytext=(0, -6), textcoords="offset points",
                        fontsize=6.5, color=INK2, ha="center", va="top", zorder=9, path_effects=halo())

    # 25 km ring
    xs, ys = zip(*geo_circle(bsd, 25))
    ax.plot(xs, ys, color=st.GREY, lw=0.8, ls=(0, (4, 3)), zorder=6)
    ring_lbl = geo_circle(bsd, 25, n=360)[30]            # bearing 30 deg (north-north-east)
    ax.text(*ring_lbl, " 25 km", fontsize=7, color=st.GREY, ha="left", va="center", zorder=9,
            path_effects=halo())

    # CGK airport
    ax.plot(*cgk, marker="s", ms=5.5, mfc=st.WHITE, mec=st.INK, mew=0.9, zorder=8)
    ax.annotate("Soekarno-Hatta Airport (CGK)", cgk, xytext=(-7, 0), textcoords="offset points",
                fontsize=7, fontweight="bold", color=st.INK, ha="right", va="center", zorder=9,
                path_effects=halo())

    # JAKARTA
    ax.text(*jkt, "JAKARTA", fontsize=9, fontweight="bold", color=st.GREY, ha="center", va="center",
            zorder=7, path_effects=halo())

    # RTO sites within the frame, with dashed connectors from BSD City
    sites = [f for f in by["rto_site"] if not f["properties"]["off_inset"]]
    for f in sites:
        p = f["properties"]
        c = f["geometry"]["coordinates"]
        col = TIER_COL[p["tier"]]
        ax.plot([bsd[0], c[0]], [bsd[1], c[1]], color=col, lw=1.0, ls=(0, (4, 2.5)), zorder=6)
    for f in sites:
        p = f["properties"]
        c = f["geometry"]["coordinates"]
        col = TIER_COL[p["tier"]]
        site, note, done = SITE_NOTE[p["id"]]
        ax.plot(*c, "o", ms=8, mfc=st.WHITE if done else col, mec=col if done else st.WHITE,
                mew=1.8 if done else 1.2, zorder=10)
        d = round(haversine_km(bsd, c))
        dx, dy, ha = LABEL_OFF[p["id"]]
        name = DISPLAY.get(p["provider"], p["provider"])
        ax.annotate(f"{name}, {d} km from BSD", c, xytext=(dx, dy), textcoords="offset points",
                    fontsize=7.2, color=col, fontweight="bold", ha=ha, va="top", zorder=11,
                    path_effects=halo(3))
        ax.annotate(f"{site}\n{note}", c, xytext=(dx, dy - 10), textcoords="offset points",
                    fontsize=6.4, color=INK2, ha=ha, va="top", linespacing=1.25, zorder=11,
                    path_effects=halo(2.6))

    # Off-frame TSDC: pointer at the east edge
    for f in by["rto_site"]:
        p = f["properties"]
        if not p["off_inset"]:
            continue
        c = f["geometry"]["coordinates"]
        d = round(haversine_km(bsd, c))
        col = TIER_COL[p["tier"]]
        y = min(max(c[1], LAT0 + 0.02), LAT1 - 0.02)
        ax.annotate("", xy=(LON1 - 0.002, y), xytext=(LON1 - 0.03, y),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.1, mutation_scale=8), zorder=11)
        ax.text(LON1 - 0.033, y, f"TSDC ({p['provider']}), East Jakarta,\n{d} km from BSD (ongoing)",
                fontsize=6.8, color=col, fontweight="bold", ha="right", va="center", linespacing=1.25,
                zorder=11, path_effects=halo(3))

    # BSD City
    ax.plot(*bsd, "o", ms=6.5, mfc=st.INK, mec=st.WHITE, mew=1.3, zorder=12)
    ax.annotate("BSD City", bsd, xytext=BSD_OFF[:2], textcoords="offset points", fontsize=8.5,
                fontweight="bold", color=st.INK, ha=BSD_OFF[2], va=BSD_OFF[3], zorder=12, path_effects=halo(3))

    # Fuji Academy (Japan caregiver benchmark)
    ax.plot(*fuji, "D", ms=6.5, mfc=st.ORANGE, mec=st.WHITE, mew=1.0, zorder=13)
    ax.annotate("Fuji Academy\n(Japan caregiver benchmark)", fuji, xytext=(-24, 40), textcoords="offset points",
                fontsize=7, fontweight="bold", color=st.ORANGE, ha="right", va="bottom", linespacing=1.2,
                zorder=13, path_effects=halo(3),
                arrowprops=dict(arrowstyle="-", color=st.ORANGE, lw=0.8, shrinkA=1, shrinkB=4, relpos=(1, 0)))

    # Legend
    handles = [
        Line2D([], [], ls="none", marker="o", ms=6.5, mfc=st.GREY, mec=st.WHITE, label="Ongoing delivery"),
        Line2D([], [], ls="none", marker="o", ms=6.5, mfc=st.WHITE, mec=st.GREY, mew=1.6, label="Concluded"),
        Line2D([], [], ls=(0, (4, 2.5)), color=st.NAVY, marker="o", ms=5, mfc=st.NAVY, mec=st.NAVY, label="Tier 1 RTO"),
        Line2D([], [], ls=(0, (4, 2.5)), color=st.BLUE, marker="o", ms=5, mfc=st.BLUE, mec=st.BLUE, label="Tier 2 RTO"),
        Line2D([], [], ls="none", marker="D", ms=5.5, mfc=st.ORANGE, mec=st.WHITE, label="Fuji Academy"),
        Patch(fc=BSD_NOW, ec=st.GREY, lw=0.6, label="BSD City, developed"),
        Patch(fc=BSD_PLAN, ec=st.GREY, lw=0.6, ls=(0, (2.5, 1.5)), label="BSD City, not yet developed"),
        Line2D([], [], color=RAIL, lw=1.3, marker="o", ms=3, mfc=st.WHITE, mec=RAIL, label="KRL commuter line"),
        Line2D([], [], color=ROAD, lw=0.9, label="Toll road"),
    ]
    leg = ax.legend(handles=handles, loc="lower left", fontsize=6.2, ncol=1, frameon=True,
                    handlelength=2.0, borderpad=0.6, labelspacing=0.45, framealpha=0.95)
    leg.get_frame().set_edgecolor(st.BORDER)
    leg.get_frame().set_linewidth(0.6)
    leg.set_zorder(20)

    st.save(fig, OUT_BASE, svg=False)
    print(f"Saved {OUT_BASE.relative_to(ROOT)}.png")


INK2 = "#333333"
BSD_OFF = (5, -6, "left", "top")


def source_line(fig, text):
    """Source line and rule as in st.frame_figure, wrapped by measured width so it also fits when
    the Arial fallback (DejaVu Sans, wider) is used."""
    w, h = fig.get_figwidth(), fig.get_figheight()
    words, lines, cur = text.split(), [], ""
    r = fig.canvas.get_renderer()
    for wd in words:
        trial = f"{cur} {wd}".strip()
        t = fig.text(0, 0, trial, fontsize=st.SOURCE_PT)
        if t.get_window_extent(r).width / fig.dpi > w - 0.08 - 0.05 and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = trial
        t.remove()
    lines.append(cur)
    src_h = (st.SOURCE_PT * 1.3 * len(lines) / 72 + 0.10) / h
    fig.add_artist(Line2D([0.08 / w, 1 - 0.05 / w], [src_h + 0.03 / h] * 2, transform=fig.transFigure,
                          color=st.RULE, lw=0.6))
    fig.text(0.08 / w, 0.05 / h, "\n".join(lines), ha="left", va="bottom", fontsize=st.SOURCE_PT,
             color=st.GREY, linespacing=1.3, parse_math=False)

if __name__ == "__main__":
    main()
