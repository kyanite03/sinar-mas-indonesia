"""Generate Figure 2.9 (rto_offshore_map.png) in report house style with direct RTO labels,
B&W-distinct tier shapes/luminance, non-overlapping BSD City callout, and high-contrast text.
Layout matches Fig 2.10 (gen_rto_jakarta.py): report text width, same margins, title/source sizes,
framed legend inside the map at lower left, and a ~1.8:1 landscape map frame. Sites north of the
frame (Da Nang, Manila) get edge pointers, as TSDC does in Fig 2.10.
"""
from __future__ import annotations

from pathlib import Path
import math
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import matplotlib.patches as mpatches

import chart_style as st
from gen_rto_jakarta import source_line

# Map frame (lon/lat): Sumatra to Fiji, Southeast Asia to Victoria
LON0, LON1 = 89.0, 182.0
LAT0, LAT1 = -39.6, 11.0

ROOT = st.repo_root()
SHP = ROOT / ".venv" / "lib" / "python3.15" / "site-packages" / "pyogrio" / "tests" / "fixtures" / "naturalearth_lowres" / "naturalearth_lowres.shp"
SITES_CSV = ROOT / "data" / "market" / "rto_offshore_sites.csv"
OUT_BASE = ROOT / "figures" / "maps" / "rto_offshore_map"


def quadratic_arc(x0, y0, x1, y1, bend=0.14, n=40):
    t = np.linspace(0, 1, n)
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = x1 - x0, y1 - y0
    cx, cy = mx - dy * bend, my + dx * bend
    xs = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t ** 2 * x1
    ys = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t ** 2 * y1
    return xs, ys


def main():
    st.setup()
    world = gpd.read_file(SHP)
    sites = pd.read_csv(SITES_CSV)
    sites = sites[sites["tier"].astype(int) <= 4]   # Tier 5 = no accredited offshore delivery, so no offshore site to map
    on_map = sites[(sites["off_map"].fillna(0) != 1) & (sites["site_lon"] > 90)].copy()

    # Same frame arithmetic as Fig 2.10: text width, 0.08/0.05 in side margins, height follows the map
    kx = math.cos(math.radians((LAT0 + LAT1) / 2))
    W = st.TEXT_WIDTH_MM * st.MM
    map_w = W - 0.08 - 0.05
    map_h = map_w * (LAT1 - LAT0) / ((LON1 - LON0) * kx)
    top_in, bottom_in = 0.50, 0.40
    H = map_h + top_in + bottom_in
    fig = plt.figure(figsize=(W, H), dpi=st.DPI)
    st.frame_figure(
        fig, "report",
        "Four Australian RTOs already operate ongoing delivery in Indonesia",
        "Home campuses linked to verified offshore sites by RTO tier; shape and line style separate tiers in B&W",
    )
    source_line(fig, "Off-map: South & North Metro TAFE → Mauritius; TAFE NSW → China, Nepal, India; Chisholm → China, "
                     "Sri Lanka, Vietnam; South West TAFE → China; Angliss, TAFE SA → Sri Lanka. "
                     "Source: ASQA / training.gov.au; RTO offshore disclosures; report §2.3.4.")
    ax = fig.add_axes([0.08 / W, bottom_in / H, map_w / W, map_h / H])
    ax.set_facecolor("#F2F6FA")

    # Basemap: land, Indonesia highlighted, Australia subtle
    world.plot(ax=ax, color="#E4E9EF", edgecolor="#C4CDD8", linewidth=0.5, zorder=1)
    world[world["name"] == "Indonesia"].plot(ax=ax, color="#FDEBD8", edgecolor="#D49A6A", linewidth=0.7, zorder=2)
    world[world["name"] == "Australia"].plot(ax=ax, color="#DCE5F0", edgecolor="#A8B8CC", linewidth=0.6, zorder=2)

    # B&W-distinct tier styles: shape + luminance + colour
    tier_cfg = {
        1: dict(color=st.TIER[1], marker="o", ms=6.8, lw=1.1, ls="-", alpha=0.80, label="Tier 1: ongoing in Indonesia"),
        2: dict(color=st.TIER[2], marker="s", ms=5.8, lw=0.9, ls="--", alpha=0.70, label="Tier 2: past Indonesian projects"),
        3: dict(color=st.TIER[3], marker="D", ms=5.6, lw=0.8, ls=":", alpha=0.65, label="Tier 3: Asia-Pacific, not Indonesia"),
        4: dict(color=st.TIER[4], marker="^", ms=5.4, lw=0.7, ls=":", alpha=0.55, label="Tier 4: elsewhere"),
    }

    # Draw arcs from home campus to offshore site
    edge_x = {}
    for _, r in on_map.iterrows():
        t = int(r["tier"])
        cfg = tier_cfg[t]
        xs, ys = quadratic_arc(r["home_lon"], r["home_lat"], r["site_lon"], r["site_lat"], bend=0.10)
        ax.plot(xs, ys, color=cfg["color"], lw=cfg["lw"], ls=cfg["ls"], alpha=cfg["alpha"] * 0.65, zorder=3)
        if r["site_lat"] > LAT1:
            edge_x[r["site"]] = float(np.interp(LAT1, ys, xs))

    # Plot offshore sites
    for _, r in on_map.iterrows():
        t = int(r["tier"])
        cfg = tier_cfg[t]
        is_hist = pd.notna(r["historical"]) and float(r["historical"]) == 1  # read as float (1.0)
        fc = st.WHITE if is_hist else cfg["color"]
        ax.plot(r["site_lon"], r["site_lat"], marker=cfg["marker"], ms=cfg["ms"],
                mfc=fc, mec=st.WHITE if not is_hist else cfg["color"], mew=1.1, zorder=5)

    # Plot Australian home campuses (deduplicated by city)
    homes = [
        ("Darwin", 130.87, -12.37, (6, 2), "left"),
        ("Rockhampton", 150.51, -23.38, (6, 2), "left"),
        ("Brisbane", 153.03, -27.47, (6, -2), "left"),
        ("Armidale", 151.67, -30.50, (6, -3), "left"),
        ("Melbourne & Geelong (7)", 144.96, -37.81, (6, -2), "left"),
        ("Warrnambool", 142.48, -38.38, (-6, -4), "right"),
        ("Sydney", 151.21, -33.87, (8, -6), "left"),
        ("Adelaide", 138.60, -34.93, (-6, 0), "right"),
        ("Perth (2)", 115.86, -31.95, (6, 0), "left"),
    ]
    for name, lon, lat, (dx, dy), ha in homes:
        ax.plot(lon, lat, marker="s", ms=4.8, mfc=st.INK, mec=st.WHITE, mew=0.8, zorder=6)
        ax.annotate(name, (lon, lat), xytext=(dx, dy), textcoords="offset points",
                    fontsize=7.0, color=st.INK, fontweight="bold", ha=ha, va="center", zorder=7)

    # Proposed BSD City marker (bold ORANGE star + clean offset callout so it doesn't overlap Jakarta or Bali labels)
    bsd_lon, bsd_lat = 106.65, -6.30
    ax.plot(bsd_lon, bsd_lat, marker="*", ms=12.0, mfc=st.ORANGE, mec=st.INK, mew=0.7, zorder=8)
    ax.annotate("BSD City (proposed site)\n+ UNE, Holmesglen, The Gordon",
                xy=(bsd_lon, bsd_lat), xytext=(90.0, -16.0),
                fontsize=7.0, fontweight="bold", color=st.INK, ha="left", va="top",
                bbox=dict(boxstyle="round,pad=0.28", fc=st.WHITE, ec=st.ORANGE, lw=0.9),
                arrowprops=dict(arrowstyle="->", color=st.ORANGE, lw=1.0, connectionstyle="arc3,rad=0.15"),
                zorder=9)

    # Direct RTO labels for key sites
    site_labels = [
        ("CQU\n(Balikpapan)", 116.83, -1.27, (117.2, 5.2), "left", st.TIER[1]),
        ("Melbourne Poly\n(Bali)", 115.22, -8.65, (116.8, -14.8), "left", st.TIER[1]),
        ("TAFE QLD\n(Surabaya)", 112.63, -7.29, (110.0, -11.8), "center", st.TIER[2]),
        ("CDU TAFE\n(Timor-Leste)", 125.57, -8.56, (134.5, -7.2), "left", st.TIER[2]),
        ("TAFE QLD / APTC\n(Pacific: PNG, Fiji, Sol., Van.)", 159.95, -9.43, (157.0, -3.5), "center", st.TIER[2]),
        ("Box Hill & Angliss\n(Singapore)", 103.85, 1.32, (90.0, -1.5), "left", st.TIER[3]),
        ("TAFE NSW\n(Malaysia)", 101.87, 2.81, (90.0, 6.3), "left", st.TIER[3]),
        ("Chisholm\n(Kiribati)", 172.98, 1.45, (167.0, 6.5), "center", st.TIER[3]),
    ]
    text_col = {st.TIER[k]: st.TIER_TEXT[k] for k in st.TIER}  # AQUA is too pale for text
    for lbl, x, y, (tx, ty), ha, col in site_labels:
        ax.annotate(lbl, xy=(x, y), xytext=(tx, ty), fontsize=6.8, color=text_col[col],
                    fontweight="bold", ha=ha, va="center",
                    bbox=dict(boxstyle="round,pad=0.18", fc=st.WHITE, ec="none", alpha=1.0),
                    arrowprops=dict(arrowstyle="-", color=col, lw=0.65, alpha=0.75),
                    zorder=10)

    # Edge pointers for sites north of the frame (arc leaves the top edge here)
    edge_lbl = {"Da Nang": "William Angliss (Da Nang)", "Manila": "TAFE NSW (Manila)"}
    for i, (site, x) in enumerate(sorted(edge_x.items(), key=lambda kv: kv[1])):
        key = next((k for k in edge_lbl if k.lower() in site.lower()), None)
        assert key, f"no edge label for off-frame site {site!r}"
        ha = "right" if i == 0 else "left"   # westernmost points left of its arc, the other right
        txt = f"{edge_lbl[key]} ↑" if ha == "right" else f"↑ {edge_lbl[key]}"
        ax.annotate(txt, (x, LAT1 - 0.4), fontsize=6.8, color=st.TIER_TEXT[3],
                    fontweight="bold", ha=ha, va="top", zorder=10,
                    bbox=dict(boxstyle="round,pad=0.18", fc=st.WHITE, ec="none"))

    # High-contrast country/region labels (dark charcoal, >= 4.5:1 on map background)
    ax.text(133.5, -25.0, "AUSTRALIA", fontsize=9, color="#334155", fontweight="bold", ha="center", zorder=4)
    ax.text(120.9, 1.3, "INDONESIA", fontsize=7.8, color="#7C4A1E", fontweight="bold", ha="center", zorder=4)
    ax.text(172.0, -7.5, "PACIFIC", fontsize=9, color="#334155", fontweight="bold", ha="center", zorder=4)

    # Off-map sites are listed in the source line

    ax.set_xlim(LON0, LON1)
    ax.set_ylim(LAT0, LAT1)
    ax.set_aspect(1 / kx, adjustable="box", anchor="C")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("")
    ax.set_ylabel("")
    for sp in ax.spines.values():
        sp.set_color(st.BORDER)
        sp.set_linewidth(0.6)

    # Framed legend inside the map, lower left (as Fig 2.10)
    handles = [
        Line2D([0], [0], marker="o", color=st.TIER[1], ls="-", lw=1.1, ms=5.8, label="Tier 1: ongoing in Indonesia"),
        Line2D([0], [0], marker="s", color=st.TIER[2], ls="--", lw=0.9, ms=5.2, label="Tier 2: past Indonesian projects"),
        Line2D([0], [0], marker="D", color=st.TIER[3], ls=":", lw=0.8, ms=5.0, label="Tier 3: Asia-Pacific, not Indonesia"),
        Line2D([0], [0], marker="^", color=st.TIER[4], ls=":", lw=0.7, ms=5.0, label="Tier 4: elsewhere"),
        Line2D([0], [0], marker="o", color="none", mfc=st.WHITE, mec=st.GREY, mew=1.1, ms=5.8, label="Hollow: concluded"),
        Line2D([0], [0], marker="*", color="none", mfc=st.ORANGE, mec=st.INK, ms=8.8, label="BSD City (proposed)"),
    ]
    leg = ax.legend(handles=handles, loc="lower left", fontsize=6.2, ncol=1, frameon=True,
                    handlelength=2.0, borderpad=0.6, labelspacing=0.45, framealpha=0.95)
    leg.get_frame().set_edgecolor(st.BORDER)
    leg.get_frame().set_linewidth(0.6)
    leg.set_zorder(20)
    st.save(fig, OUT_BASE, svg=False)
    print(f"Saved {OUT_BASE}.png")


if __name__ == "__main__":
    main()
