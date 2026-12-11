"""Generate Figure 2.11 (08_rto_map.png) in LLV house style with direct RTO labels,
B&W-distinct tier shapes/luminance, non-overlapping BSD City callout, and high-contrast text.
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import matplotlib.patches as mpatches

import llv_style as st

ROOT = st.repo_root()
SHP = ROOT / ".venv" / "lib" / "python3.15" / "site-packages" / "pyogrio" / "tests" / "fixtures" / "naturalearth_lowres" / "naturalearth_lowres.shp"
SITES_CSV = ROOT / "data" / "market" / "rto_offshore_sites.csv"
OUT_BASE = ROOT / "figures" / "3_delivery_model" / "08_rto_map"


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
    on_map = sites[(sites["off_map"].fillna(0) != 1) & (sites["site_lon"] > 90)].copy()

    fig = plt.figure(figsize=(st.TEXT_WIDTH_MM * st.MM, 4.9), dpi=st.DPI)
    ax = fig.add_axes([0.02, 0.14, 0.96, 0.72])
    ax.set_facecolor("#F2F6FA")

    # Basemap: land, Indonesia highlighted, Australia subtle
    world.plot(ax=ax, color="#E4E9EF", edgecolor="#C4CDD8", linewidth=0.5, zorder=1)
    world[world["name"] == "Indonesia"].plot(ax=ax, color="#FDEBD8", edgecolor="#D49A6A", linewidth=0.7, zorder=2)
    world[world["name"] == "Australia"].plot(ax=ax, color="#DCE5F0", edgecolor="#A8B8CC", linewidth=0.6, zorder=2)

    # B&W-distinct tier styles: shape + luminance + colour
    tier_cfg = {
        1: dict(color=st.NAVY, marker="o", ms=6.8, lw=1.1, ls="-", alpha=0.80, label="Tier 1: ongoing in Indonesia"),
        2: dict(color=st.BLUE, marker="s", ms=5.8, lw=0.9, ls="--", alpha=0.70, label="Tier 2: Indonesian projects / Pacific"),
        3: dict(color="#6D4C9E", marker="D", ms=5.6, lw=0.8, ls=":", alpha=0.65, label="Tier 3: SE Asia only (Singapore, Vietnam)"),
        4: dict(color=st.GREY, marker="^", ms=5.4, lw=0.7, ls=":", alpha=0.55, label="Tier 4: knowledge partner / elsewhere"),
    }

    # Draw arcs from home campus to offshore site
    for _, r in on_map.iterrows():
        t = int(r["tier"])
        cfg = tier_cfg[t]
        xs, ys = quadratic_arc(r["home_lon"], r["home_lat"], r["site_lon"], r["site_lat"], bend=0.10)
        ax.plot(xs, ys, color=cfg["color"], lw=cfg["lw"], ls=cfg["ls"], alpha=cfg["alpha"] * 0.65, zorder=3)

    # Plot offshore sites
    for _, r in on_map.iterrows():
        t = int(r["tier"])
        cfg = tier_cfg[t]
        is_hist = pd.notna(r["historical"]) and str(r["historical"]).strip() == "1"
        fc = st.WHITE if is_hist else cfg["color"]
        ax.plot(r["site_lon"], r["site_lat"], marker=cfg["marker"], ms=cfg["ms"],
                mfc=fc, mec=st.WHITE if not is_hist else cfg["color"], mew=1.1, zorder=5)

    # Plot Australian home campuses (deduplicated by city)
    homes = [
        ("Darwin", 130.87, -12.37, (6, 2), "left"),
        ("Rockhampton", 150.51, -23.38, (6, 2), "left"),
        ("Brisbane", 153.03, -27.47, (6, -2), "left"),
        ("Armidale", 151.67, -30.50, (6, -3), "left"),
        ("Melbourne & Geelong (6)", 144.96, -37.81, (6, -2), "left"),
        ("Perth (2)", 115.86, -31.95, (6, 0), "left"),
    ]
    for name, lon, lat, (dx, dy), ha in homes:
        ax.plot(lon, lat, marker="s", ms=4.8, mfc=st.INK, mec=st.WHITE, mew=0.8, zorder=6)
        ax.annotate(name, (lon, lat), xytext=(dx, dy), textcoords="offset points",
                    fontsize=6.8, color=st.INK, fontweight="bold", ha=ha, va="center", zorder=7)

    # Proposed BSD City marker (bold ORANGE star + clean offset callout so it doesn't overlap Jakarta or Bali labels)
    bsd_lon, bsd_lat = 106.65, -6.30
    ax.plot(bsd_lon, bsd_lat, marker="*", ms=11.5, mfc=st.ORANGE, mec=st.INK, mew=0.7, zorder=8)
    ax.annotate("BSD City (proposed site)\n+ UNE, Holmesglen, The Gordon",
                xy=(bsd_lon, bsd_lat), xytext=(95.2, -18.5),
                fontsize=6.5, fontweight="bold", color=st.INK, ha="left", va="top",
                bbox=dict(boxstyle="round,pad=0.25", fc=st.WHITE, ec=st.ORANGE, lw=0.9),
                arrowprops=dict(arrowstyle="->", color=st.ORANGE, lw=1.0, connectionstyle="arc3,rad=0.15"),
                zorder=9)

    # Direct RTO labels for key sites
    site_labels = [
        ("CQU\n(Balikpapan)", 116.83, -1.27, (117.8, 3.6), "left", st.NAVY),
        ("Melbourne Poly\n(Bali)", 115.22, -8.65, (116.8, -14.8), "left", st.NAVY),
        ("TAFE QLD\n(Surabaya)", 112.63, -7.29, (110.8, -1.8), "right", st.BLUE),
        ("CDU TAFE\n(Timor-Leste)", 125.57, -8.56, (126.2, -3.5), "left", st.BLUE),
        ("TAFE QLD / APTC\n(Pacific: PNG, Fiji, Sol., Van.)", 159.95, -9.43, (157.0, -3.5), "center", st.BLUE),
        ("Box Hill & Angliss\n(Singapore)", 103.85, 1.32, (95.2, 5.2), "left", "#6D4C9E"),
        ("William Angliss\n(Da Nang)", 108.22, 16.05, (111.5, 16.0), "left", "#6D4C9E"),
        ("Kangan\n(Phnom Penh)", 104.92, 11.56, (95.2, 12.2), "left", st.GREY),
    ]
    for lbl, x, y, (tx, ty), ha, col in site_labels:
        ax.annotate(lbl, xy=(x, y), xytext=(tx, ty), fontsize=6.4, color=col,
                    fontweight="bold", ha=ha, va="center",
                    arrowprops=dict(arrowstyle="-", color=col, lw=0.6, alpha=0.7),
                    zorder=8)

    # High-contrast country/region labels (dark charcoal, >= 4.5:1 on map background)
    ax.text(133.5, -25.0, "AUSTRALIA", fontsize=8.0, color="#334155", fontweight="bold", ha="center", zorder=4)
    ax.text(122.0, -0.5, "INDONESIA", fontsize=7.5, color="#7C4A1E", fontweight="bold", ha="center", zorder=4)
    ax.text(171.0, -7.5, "PACIFIC", fontsize=7.5, color="#334155", fontweight="bold", ha="center", zorder=4)

    # Off-map notes
    ax.text(95.5, -36.5, "Off-map: South & North Metro TAFE → Mauritius; Kangan → India, China",
            fontsize=6.4, color="#334155", style="italic", ha="left", zorder=7)

    ax.set_xlim(94, 180)
    ax.set_ylim(-41, 20)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlabel("")
    ax.set_ylabel("")
    for sp in ax.spines.values():
        sp.set_color(st.BORDER)
        sp.set_linewidth(0.6)

    # Compact legend strip beneath map
    handles = [
        Line2D([0], [0], marker="o", color=st.NAVY, ls="-", lw=1.1, ms=5.5, label="Tier 1: ongoing in Indonesia"),
        Line2D([0], [0], marker="s", color=st.BLUE, ls="--", lw=0.9, ms=5.0, label="Tier 2: Indonesia projects / Pacific"),
        Line2D([0], [0], marker="D", color="#6D4C9E", ls=":", lw=0.8, ms=4.8, label="Tier 3: SE Asia only"),
        Line2D([0], [0], marker="^", color=st.GREY, ls=":", lw=0.7, ms=4.8, label="Tier 4: elsewhere"),
        Line2D([0], [0], marker="*", color="none", mfc=st.ORANGE, mec=st.INK, ms=8.5, label="BSD City (proposed)"),
    ]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.01),
              ncol=3, fontsize=6.8, handlelength=1.8, columnspacing=1.2, frameon=False)

    st.frame_figure(
        fig, "report",
        "Four Australian RTOs already operate ongoing campuses in Indonesia",
        "Australian home campuses linked to verified offshore sites by RTO tier (shape + line style distinguish tiers in B&W)",
        "Source: data/market/rto_offshore_sites.csv; report §2.3.4.",
    )
    st.save(fig, OUT_BASE, svg=False)
    print(f"Saved {OUT_BASE}.png")


if __name__ == "__main__":
    main()
