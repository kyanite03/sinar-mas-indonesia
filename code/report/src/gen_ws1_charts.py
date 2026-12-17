"""Generate all Workstream 1 report figures in unified LLV house style (llv_style.py)
following the Evergreen-Emery Data Visualization Checklist (datavisualizationchecklist.com).

House rules enforced across every figure:
  - Palette: NAVY (#0E3D7E), BLUE (#257DE0), PALE_BLUE (#BBD5F5), GREY (#666666),
    with ORANGE (#F47230) reserved for at most ONE highlight/action focus per figure.
  - Text: Left-aligned bold NAVY takeaway title + GREY subtitle + bottom hairline source rule;
    horizontal text orientation; direct data labels on bars/endpoints.
  - Arrangement: Sorted by value (categorical bars) or chronological (time series);
    zero baseline on all bar charts.
  - Lines: No top/right/left spines, subtle pale bottom spine, subtle gridlines on value axis only,
    no tick marks on category axes.
  - Output: 300 dpi PNG + SVG on white background.

Run: .venv/bin/python code/report/src/gen_ws1_charts.py
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np

SRC = Path(__file__).resolve().parent
ROOT = SRC.parents[2]
sys.path.insert(0, str(SRC))
import llv_style as st

st.setup()

OUT = ROOT / "figures" / "ws1"
OUT.mkdir(parents=True, exist_ok=True)

SCRATCH = Path("/home/kai_m/.gemini/antigravity/brain/a4bd0b55-b9c2-40f0-8c06-73de43372bea/scratch/ws1_onedrive")


# ---------------------------------------------------------------------------
# Helper: cleanly frame pre-rendered map / workbook PNGs in LLV house style
# ---------------------------------------------------------------------------
def _frame_existing_png(
    src_path: Path,
    out_name: str,
    title: str,
    subtitle: str,
    source: str,
    crop_top: float = 0.0,
    crop_bottom: float = 0.0,
    crop_left: float = 0.0,
    crop_right: float = 0.0,
    figsize: tuple[float, float] = (7.4, 4.8),
):
    img = mpimg.imread(src_path)
    h, w = img.shape[:2]
    y0 = int(h * crop_top)
    y1 = int(h * (1.0 - crop_bottom))
    x0 = int(w * crop_left)
    x1 = int(w * (1.0 - crop_right))
    cropped = img[y0:y1, x0:x1]

    fig = plt.figure(figsize=figsize, dpi=st.DPI)
    bottom, top = st.frame_figure(fig, "report", title, subtitle, source)
    ax = fig.add_axes([0.02, bottom + 0.01, 0.96, max(0.1, top - bottom - 0.02)])
    ax.imshow(cropped)
    ax.axis("off")
    st.save(fig, OUT / out_name, svg=False)


# ---------------------------------------------------------------------------
# Figure 1.1: Priority industries bubble chart (§1.3)
# ---------------------------------------------------------------------------
def fig_ws1_industries():
    import pandas as pd

    ov = pd.read_csv(ROOT / "data" / "reference" / "industry_overview.csv").set_index("industry")
    pr = pd.read_csv(ROOT / "data" / "reference" / "employment_projections_industry.csv")
    pr_div = pr[pr["anzsic_level"] == 1].set_index("anzsic_code")

    specs = [
        ("Health Care & Social Assistance", "Health Care and Social Assistance", "Q", st.ORANGE, st.WHITE),
        ("Construction", "Construction", "E", st.NAVY, st.WHITE),
        ("Manufacturing", "Manufacturing", "C", st.BLUE, st.WHITE),
        ("Hospitality (Accom. & Food)", "Accommodation and Food Services", "H", st.PALE_BLUE, st.NAVY),
    ]

    names = [s[0] for s in specs]
    emp = [float(ov.loc[s[1], "employed"]) / 1e6 for s in specs]
    gr = [float(pr_div.loc[s[2], "projected_growth_2025_2030_pct"]) for s in specs]
    nj = [int(round(float(pr_div.loc[s[2], "change_2025_2030"]), -2)) for s in specs]
    cols = [s[3] for s in specs]
    edge_cols = [s[4] for s in specs]

    all_ind_25 = float(pr_div["employment_2025"].sum())
    all_ind_30 = float(pr_div["employment_2030"].sum())
    all_ind_gr = 100.0 * (all_ind_30 / all_ind_25 - 1.0)

    hc_gr = gr[0]
    hc_nj = nj[0]

    fig, ax = plt.subplots(figsize=(7.4, 4.4), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        f"Healthcare leads 5-year growth (+{hc_gr + 1e-9:.1f}%) and new jobs ({hc_nj:,}; 61,100 blue-collar)",
        "Four priority ANZSIC divisions: Feb 2026 employment (x), 5-year projected growth (y), and new jobs to 2030 (bubble area)",
        "Source: ABS/JSA Labour Force Trending (Feb 2026) & Employment Projections (May 2025–2030), whole-industry ANZSIC divisions (C, E, H, Q). Blue-collar care subset (ANZSIC 84–86 & 879) = 61,100 new jobs.",
    )

    offsets = {
        "Health Care & Social Assistance": (-0.19, 0.70, "right", st.ORANGE, "bold"),
        "Construction": (0.14, 1.05, "left", st.NAVY, "bold"),
        "Manufacturing": (-0.11, -0.25, "right", st.INK, "normal"),
        "Hospitality (Accom. & Food)": (0.11, -0.55, "left", st.INK, "normal"),
    }

    for x, y, n, c, ec, lab in zip(emp, gr, nj, cols, edge_cols, names):
        ax.scatter(x, y, s=n / 100, color=c, alpha=0.90, edgecolor=ec, linewidth=1.6, zorder=3)
        dx, dy, ha, tc, fw = offsets[lab]
        if lab == "Health Care & Social Assistance":
            txt = f"{lab}\n{n:,} new jobs\n(61,100 blue-collar)"
        else:
            txt = f"{lab}\n{n:,} new jobs"
        ax.text(x + dx, y + dy, txt, ha=ha, va="center",
                fontsize=8.2, color=tc, fontweight=fw, linespacing=1.25)

    ax.axhline(all_ind_gr, color=st.GREY, lw=1.0, ls="--", zorder=1)
    ax.text(2.70, all_ind_gr + 0.25, f"All industries: +{all_ind_gr:.1f}%",
            ha="right", va="bottom", fontsize=7.6, color=st.GREY)

    ax.set_xlim(0.35, 2.75)
    ax.set_ylim(0, 15.5)
    ax.set_xlabel("Employed, February 2026 (millions)", fontsize=8.2, color=st.GREY)
    ax.set_ylabel("Projected growth, May 2025–May 2030", fontsize=8.2, color=st.GREY)
    ax.yaxis.set_major_locator(mtick.MultipleLocator(3))
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f"{int(v)}%"))
    st.style_axes(ax, "y")
    ax.xaxis.grid(True)
    ax.tick_params(axis="x", length=3, color=st.BORDER, width=0.6)

    fig.subplots_adjust(left=0.10, right=0.96, top=top - 0.02, bottom=bottom + 0.10)
    st.save(fig, OUT / "fig_ws1_industries")


# ---------------------------------------------------------------------------
# Figure 1.2: Aged & disabled carer 10-year trend + projection (§1.4.1)
# ---------------------------------------------------------------------------
def fig_ws1_carer_trend():
    series = [
        (2016, 148.568), (2017, 159.838), (2018, 173.052), (2019, 190.111),
        (2020, 212.518), (2021, 238.221), (2022, 265.549), (2023, 292.240),
        (2024, 320.464), (2025, 349.196), (2026, 376.326),
    ]
    yrs = [y for y, _ in series]
    vals = [v for _, v in series]
    growth = [(yrs[i], 100 * (vals[i] / vals[i - 1] - 1)) for i in range(1, len(vals))]
    proj_ann = 100 * ((409.92675698408505 / 370.153695258105) ** (1 / 5) - 1)  # ~2.06%

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 3.8), dpi=st.DPI, gridspec_kw={"width_ratios": [1, 1.15]})
    bottom, top = st.frame_figure(
        fig, "report",
        "Aged and disabled carers more than doubled in a decade, now projected to slow",
        "Employment grew every year from 149k to 376k (incl. 2020); JSA projects ~2%/yr to 2030 as NDIS growth moderates",
        "Source: JSA Labour Force Trending, national occupation trend (ANZSCO 4231, Feb each year); JSA Employment Projections (May 2025–May 2030, +10.7% over 5 yrs).",
    )

    a1.fill_between(yrs, vals, color=st.PALE_BLUE, alpha=0.75)
    a1.plot(yrs, vals, color=st.NAVY, lw=2.0)
    a1.scatter([yrs[0], yrs[-1]], [vals[0], vals[-1]], color=st.NAVY, s=26, zorder=4)
    a1.text(yrs[0], vals[0] + 18, "149k", ha="left", fontsize=8.2, fontweight="bold", color=st.NAVY)
    a1.text(yrs[-1], vals[-1] + 18, "376k", ha="right", fontsize=8.2, fontweight="bold", color=st.NAVY)
    a1.set_ylim(0, 440)
    a1.set_xticks([2016, 2018, 2020, 2022, 2024, 2026])
    a1.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{int(x)}k"))
    a1.set_title("Employed (thousands), Feb each year", loc="left", fontsize=8.6, fontweight="bold", color=st.NAVY, pad=6)
    st.style_axes(a1, "y")

    gy = [x for x, _ in growth]
    gv = [y for _, y in growth]
    a2.plot(gy, gv, color=st.BLUE, lw=2.0, marker="o", markersize=4.8, markeredgecolor=st.WHITE, markeredgewidth=1.0, zorder=3)
    for x, y in growth:
        if x in (2017, 2021):
            a2.text(x, y + 0.75, f"{y:.1f}%", ha="center", fontsize=8.0, fontweight="bold", color=st.NAVY)
        elif x == 2026:
            a2.text(x, y + 0.85, f"{y:.1f}%", ha="center", fontsize=8.0, fontweight="bold", color=st.NAVY)
    a2.axvspan(2026.2, 2030.2, color=st.FILL, zorder=0)
    a2.plot([2026.25, 2030.0], [proj_ann, proj_ann], color=st.ORANGE, lw=2.2, ls="--", zorder=3)
    a2.text(2028.1, proj_ann + 0.9, "JSA projection:\n~2.1% / yr to 2030", ha="center", fontsize=7.8, fontweight="bold", color=st.ORANGE)
    a2.set_ylim(0, 14.5)
    a2.set_xlim(2016.5, 2030.5)
    a2.set_xticks([2017, 2019, 2021, 2023, 2025, 2027, 2029])
    a2.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{int(x)}%"))
    a2.set_title("Annual growth: past decade vs projection", loc="left", fontsize=8.6, fontweight="bold", color=st.NAVY, pad=6)
    st.style_axes(a2, "y")

    fig.subplots_adjust(left=0.07, right=0.97, top=top - 0.07, bottom=bottom + 0.08, wspace=0.18)
    st.save(fig, OUT / "fig_ws1_carer_trend")


# ---------------------------------------------------------------------------
# Figure G.1: Blue-collar healthcare workforce by occupation (Appendix G)
# ---------------------------------------------------------------------------
def fig_ws1_healthcare_workforce():
    # Sorted horizontal bars in LLV house style (maximizes perceptual accuracy per Evergreen-Emery)
    items = [
        ("Aged and Disabled Carers", 326.7, True),
        ("Nursing Support & Personal Care Workers", 101.0, True),
        ("Indirect support roles (10 groups)", 65.4, False),
        ("Welfare Support Workers", 47.8, True),
        ("Dental Assistants", 27.8, True),
        ("Medical Technicians", 27.5, True),
        ("Ambulance Officers & Paramedics", 22.3, True),
        ("Other direct care roles (5 groups)", 20.6, True),
    ]
    tot = sum(v for _, v, _ in items)
    labels = [x[0] for x in items]
    vals = [x[1] for x in items]
    colors = [st.NAVY if i == 0 else (st.ORANGE if not x[2] else st.BLUE) for i, x in enumerate(items)]

    fig, ax = plt.subplots(figsize=(7.4, 4.0), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Aged and disabled carers account for over half (51%) of blue-collar healthcare",
        "Estimated blue-collar healthcare workforce by occupation, Feb 2026 (~639k total: 573.7k direct care, 65.4k indirect support)",
        "Source: JSA Labour Force Trending (Feb 2026); ABS Census 2021 (place of work); team estimate (Method B; cross-check Method A = 597k). Orange = indirect support.",
    )

    y = np.arange(len(items))
    ax.barh(y, vals, color=colors, height=0.64)
    for i, (lab, v, is_direct) in enumerate(items):
        pct = v / tot * 100
        fw = "bold" if i in (0, 2) else "normal"
        tc = st.ORANGE if not is_direct else (st.NAVY if i == 0 else st.INK)
        ax.text(v + 5, i, f"{v:,.1f}k ({pct:.0f}%)", va="center", ha="left", fontsize=8.0, fontweight=fw, color=tc)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.2, color=st.INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 405)
    ax.xaxis.set_visible(False)
    st.style_axes(ax, "x")
    ax.spines["bottom"].set_visible(False)
    ax.xaxis.grid(False)

    fig.subplots_adjust(left=0.38, right=0.96, top=top - 0.02, bottom=bottom + 0.03)
    st.save(fig, OUT / "fig_ws1_healthcare_workforce")


# ---------------------------------------------------------------------------
# Figure 1.3: Construction employment 2006-2035 (§1.4.2)
# ---------------------------------------------------------------------------
def fig_ws1_construction_employment():
    actual = [
        872, 886, 901, 914, 925, 932, 941, 952, 964, 972,
        978, 981, 981, 980, 978, 980, 983, 989, 993, 1000,
        1004, 1006, 1004, 998, 991, 983, 980, 982, 989, 995,
        1001, 1006, 1013, 1020, 1025, 1029, 1032, 1034, 1038, 1044,
        1052, 1062, 1072, 1086, 1105, 1125, 1144, 1158, 1169, 1174,
        1174, 1172, 1172, 1174, 1177, 1178, 1177, 1172, 1165, 1159,
        1154, 1149, 1149, 1160, 1180, 1208, 1241, 1272, 1296, 1313,
        1323, 1331, 1336, 1340, 1344, 1349, 1352, 1353, 1359, 1366,
        1372,
    ]
    t = [2006 + 1 / 12 + i * 0.25 for i in range(len(actual))]
    pt = [2025 + 4 / 12, 2030 + 4 / 12, 2035 + 4 / 12]
    pv = [1348, 1441, 1509]

    fig, ax = plt.subplots(figsize=(7.4, 3.8), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Construction employment grew 57% over 20 years and is projected to reach 1.51m",
        "Australian construction employment: actual trend (Feb 2006–Feb 2026) and JSA projection (May 2025–May 2035)",
        "Source: JSA Industry Data — Feb 2026 (ABS Labour Force Survey trend); JSA 2025 Employment Projections (Victoria University).",
    )

    ax.axvspan(t[-1], 2035.6, color=st.FILL, zorder=0)
    ax.plot(t, actual, color=st.NAVY, lw=2.2, label="Actual employment (trend)", zorder=3)
    ax.plot([t[-1], pt[1], pt[2]], [actual[-1], pv[1], pv[2]], color=st.ORANGE, lw=2.2, ls="--", label="Projected employment", zorder=3)
    ax.scatter([t[0], t[-1]], [actual[0], actual[-1]], color=st.NAVY, s=28, zorder=4)
    ax.scatter(pt[1:], pv[1:], color=st.ORANGE, s=28, zorder=4)

    ax.text(t[0] + 0.3, actual[0] - 58, "872k\nFeb 2006", fontsize=7.8, fontweight="bold", color=st.NAVY, ha="left")
    ax.text(t[-1], actual[-1] + 42, "1,372k\nFeb 2026", fontsize=7.8, fontweight="bold", color=st.NAVY, ha="center")
    ax.text(pt[1], pv[1] + 42, "1,441k\nMay 2030", fontsize=7.8, fontweight="bold", color=st.ORANGE, ha="center")
    ax.text(pt[2] - 0.1, pv[2] + 42, "1,509k\nMay 2035", fontsize=7.8, fontweight="bold", color=st.ORANGE, ha="right")

    ax.text(2014.0, 1345, "+57% over 20 years\n(Feb 2006–Feb 2026)", fontsize=8.2, color=st.NAVY, ha="center")
    ax.text(2030.8, 1295, "+12% projected\n(May 2025–May 2035)", fontsize=8.2, fontweight="bold", color=st.ORANGE, ha="center")

    ax.set_xlim(2005.5, 2035.8)
    ax.set_ylim(800, 1650)
    ax.set_xticks([2010, 2015, 2020, 2025, 2030, 2035])
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f"{v / 1000:.1f}M"))
    ax.set_ylabel("People employed", fontsize=8.2, color=st.GREY)
    ax.legend(frameon=False, loc="upper left", fontsize=8.0)
    st.style_axes(ax, "y")

    fig.subplots_adjust(left=0.09, right=0.97, top=top - 0.02, bottom=bottom + 0.07)
    st.save(fig, OUT / "fig_ws1_construction_employment")


# ---------------------------------------------------------------------------
# Figure 1.4: Top 4 construction trades 2025 vs 2035 (§1.4.2)
# ---------------------------------------------------------------------------
def fig_ws1_construction_top4_trades():
    # Sorted by 2035 employment; ORANGE highlights the two licence-free pilot trades
    trades = [
        ("Electricians (licensed)", 195, 218, False, 12),
        ("Carpenters & Joiners (licence-free)", 149, 166, True, 11),
        ("Plumbers (licensed)", 104, 114, False, 10),
        ("Painting Trades Workers (licence-free)", 54, 58, True, 8),
    ]
    labels = [t[0] for t in trades]
    v25 = [t[1] for t in trades]
    v35 = [t[2] for t in trades]
    pilot = [t[3] for t in trades]

    fig, ax = plt.subplots(figsize=(7.4, 3.6), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "All four core construction trades grow 8–12% to 2035; two are licence-free",
        "Employment in 2025 (pale) vs 2035 projected (dark), thousands; growth labels use JSA unrounded projections; orange = licence-free pilot trades",
        "Source: JSA 2025 Employment Projections (Victoria University), Table 6. Electricians and plumbers require state licensing (excluded from 2027–28 pilot under Rule U1).",
    )

    y = np.arange(len(trades))
    h = 0.34
    ax.barh(y - h / 2, v25, height=h, color=[st.PALE_BLUE if not p else "#FCD4BC" for p in pilot], label="2025 baseline")
    ax.barh(y + h / 2, v35, height=h, color=[st.NAVY if not p else st.ORANGE for p in pilot], label="2035 projected")

    for i, (a, b, p, pct) in enumerate(zip(v25, v35, pilot, [t[4] for t in trades])):
        tc = st.ORANGE if p else st.NAVY
        ax.text(a + 3, i - h / 2, f"{a}k", va="center", ha="left", fontsize=7.8, color=st.GREY)
        ax.text(b + 3, i + h / 2, f"{b}k (+{pct:.0f}%)", va="center", ha="left", fontsize=8.0, fontweight="bold", color=tc)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.3, color=st.INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 265)
    ax.xaxis.set_visible(False)
    st.style_axes(ax, "x")
    ax.spines["bottom"].set_visible(False)
    ax.xaxis.grid(False)

    fig.subplots_adjust(left=0.36, right=0.96, top=top - 0.02, bottom=bottom + 0.04)
    st.save(fig, OUT / "fig_ws1_construction_top4_trades")


# ---------------------------------------------------------------------------
# Figure 1.6: Manufacturing projected employment change by subdivision (§1.4.3)
# ---------------------------------------------------------------------------
def fig_ws1_mfg_subdivision_growth():
    rows = [
        ("Primary metal", 8.63, "+13.7%"),
        ("Machinery & equipment", 8.42, "+7.0%"),
        ("Chemicals (incl. pharma)", 7.57, "+14.4%"),
        ("Furniture & other", 5.42, "+6.3%"),
        ("Transport equipment", 4.25, "+5.9%"),
        ("Fabricated metal", 2.30, "+3.1%"),
        ("Textile, clothing & footwear", 1.86, "+6.1%"),
        ("Petroleum & coal", 1.60, "+27.3%"),
        ("Beverage & tobacco", 1.43, "+4.2%"),
        ("Polymer & rubber", 0.98, "+4.2%"),
        ("Non-metallic mineral", 0.90, "+3.0%"),
        ("Pulp & paper", 0.35, "+2.1%"),
        ("Wood product", -0.06, "-0.2%"),
        ("Food product", -0.26, "-0.1%"),
        ("Printing", -0.67, "-2.6%"),
    ]
    labels = [r[0] for r in rows]
    vals = [r[1] for r in rows]
    pcts = [r[2] for r in rows]
    cols = [st.NAVY if v > 0 else st.ORANGE for v in vals]

    fig, ax = plt.subplots(figsize=(7.4, 4.9), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Metals, machinery and chemicals drive ~25k of manufacturing's 43k new jobs",
        "Projected change in manufacturing employment by subdivision, May 2025 to May 2030 ('000 persons)",
        "Source: JSA and Victoria University 2025, Employment Projections, May 2025 to May 2035, Table 5. Orange = projected decline.",
    )

    y = np.arange(len(rows))
    ax.barh(y, vals, color=cols, height=0.68)
    ax.axvline(0, color=st.INK, lw=0.8)

    for i, (v, p) in enumerate(zip(vals, pcts)):
        sign = "+" if v > 0 else ""
        cnt = f"{sign}{int(round(v * 1000)):,} ({p})"
        x_pos = max(v, 0) + 0.18
        tc = st.ORANGE if v < 0 else (st.NAVY if i < 3 else st.INK)
        fw = "bold" if i < 3 or v < 0 else "normal"
        ax.text(x_pos, i, cnt, va="center", ha="left", fontsize=7.6, color=tc, fontweight=fw)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.0, color=st.INK)
    ax.invert_yaxis()
    ax.set_xlim(-1.2, 11.8)
    ax.set_xlabel("Projected change in employment, May 2025–May 2030 ('000 persons)", fontsize=8.0, color=st.GREY)
    st.style_axes(ax, "x")

    fig.subplots_adjust(left=0.28, right=0.96, top=top - 0.02, bottom=bottom + 0.09)
    st.save(fig, OUT / "fig_ws1_mfg_subdivision_growth")


# ---------------------------------------------------------------------------
# Figure G.5: Primary 482 grants in manufacturing by citizenship (Appendix G)
# ---------------------------------------------------------------------------
def fig_ws1_mfg_482_grants():
    rows = [
        ("Philippines", 1625),
        ("China", 637),
        ("India", 512),
        ("United Kingdom", 303),
        ("South Africa", 173),
        ("Sri Lanka", 159),
        ("Vietnam", 138),
        ("Indonesia", 75),
        ("Nepal", 62),
        ("Malaysia", 51),
        ("Thailand", 15),
    ]
    labels = [r[0] for r in rows]
    vals = [r[1] for r in rows]
    cols = [st.ORANGE if lab == "Indonesia" else (st.NAVY if lab == "Philippines" else st.PALE_BLUE) for lab in labels]

    fig, ax = plt.subplots(figsize=(7.4, 4.1), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "The Philippines dominates manufacturing 482 visas (1,625); Indonesia holds 75 (1.4%)",
        "Primary subclass 482 visas granted where sponsor industry = Manufacturing, by citizenship, FY2025–26",
        "Source: Department of Home Affairs 2026, BP0014 Temporary Resident (Skilled) visas granted, primary applicants (locked 30 September 2026).",
    )

    y = np.arange(len(rows))
    ax.barh(y, vals, color=cols, height=0.66)
    for i, (lab, v) in enumerate(rows):
        tc = st.ORANGE if lab == "Indonesia" else (st.NAVY if lab == "Philippines" else st.INK)
        fw = "bold" if lab in ("Indonesia", "Philippines") else "normal"
        ax.text(v + 24, i, f"{v:,}", va="center", ha="left", fontsize=8.0, color=tc, fontweight=fw)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.2, color=st.INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 1850)
    ax.set_xlabel("Primary 482 visas granted (sponsor industry = Manufacturing), 2025–26", fontsize=8.0, color=st.GREY)
    st.style_axes(ax, "x")

    fig.subplots_adjust(left=0.20, right=0.96, top=top - 0.02, bottom=bottom + 0.10)
    st.save(fig, OUT / "fig_ws1_mfg_482_grants")


# ---------------------------------------------------------------------------
# Figure 1.7: Hospitality employment 2006-2035 (§1.4.4)
# ---------------------------------------------------------------------------
def fig_ws1_hospitality_employment():
    nan = float("nan")
    actual = [
        669, 670, 675, 682, 689, 695, 699, 701, 704, 707,
        711, 714, 719, 726, 733, 737, 741, 746, 751, 758,
        764, 766, 765, 762, 762, 766, 772, 778, 782, 784,
        784, 784, 787, 794, 803, 813, 820, 825, 828, 831,
        836, 843, 849, 854, 860, 867, 872, 874, 877, 880,
        883, 888, 894, 902, 908, 912, 915, nan, nan, nan,
        nan, nan, nan, nan, 913, 919, 925, 931, 932, 930,
        926, 924, 929, 938, 949, 955, 958, 960, 962, 965,
        967,
    ]
    t = [2006 + 1 / 12 + i * 0.25 for i in range(len(actual))]
    pt = [2025 + 4 / 12, 2030 + 4 / 12, 2035 + 4 / 12]
    pv = [962, 995, 1054]

    fig, ax = plt.subplots(figsize=(7.4, 3.8), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Hospitality employment rose 45% over 20 years and is projected to pass 1.05m",
        "Accommodation & Food Services employment: actual trend (Feb 2006–Feb 2026) and JSA projection (May 2025–May 2035)",
        "Source: JSA Industry Data — Feb 2026 (ABS Labour Force Survey trend); JSA 2025 Employment Projections (Victoria University).",
    )

    ax.axvspan(2020.25, 2022.0, color=st.RULE, zorder=0)
    ax.text(2021.12, 775, "COVID-19\ndata gap", fontsize=7.0, color=st.GREY, ha="center", va="center")
    ax.axvspan(t[-1], 2035.6, color=st.FILL, zorder=0)

    ax.plot(t, actual, color=st.NAVY, lw=2.2, label="Actual employment (trend)", zorder=3)
    ax.plot(pt, pv, color=st.ORANGE, lw=2.2, ls="--", label="Projected employment", zorder=3)
    ax.scatter([t[0], t[-1]], [actual[0], actual[-1]], color=st.NAVY, s=28, zorder=4)
    ax.scatter(pt[1:], pv[1:], color=st.ORANGE, s=28, zorder=4)

    ax.text(t[0] + 0.3, actual[0] - 42, "669k\nFeb 2006", fontsize=7.8, fontweight="bold", color=st.NAVY, ha="left")
    ax.text(t[-1] - 0.1, actual[-1] + 28, "967k\nFeb 2026", fontsize=7.8, fontweight="bold", color=st.NAVY, ha="center")
    ax.text(pt[1], pv[1] + 28, "995k\nMay 2030", fontsize=7.8, fontweight="bold", color=st.ORANGE, ha="center")
    ax.text(pt[2] - 0.1, pv[2] + 26, "1,054k\nMay 2035", fontsize=7.8, fontweight="bold", color=st.ORANGE, ha="right")

    ax.text(2013.5, 960, "+45% over 20 years\n(Feb 2006–Feb 2026)", fontsize=8.2, color=st.NAVY, ha="center")
    ax.text(2030.8, 865, "+10% projected\n(May 2025–May 2035)", fontsize=8.2, fontweight="bold", color=st.ORANGE, ha="center")

    ax.set_xlim(2005.5, 2035.8)
    ax.set_ylim(600, 1150)
    ax.set_xticks([2010, 2015, 2020, 2025, 2030, 2035])
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f"{int(v):,}k"))
    ax.set_ylabel("People employed", fontsize=8.2, color=st.GREY)
    ax.legend(frameon=False, loc="upper left", fontsize=8.0)
    st.style_axes(ax, "y")

    fig.subplots_adjust(left=0.10, right=0.97, top=top - 0.02, bottom=bottom + 0.07)
    st.save(fig, OUT / "fig_ws1_hospitality_employment")


# ---------------------------------------------------------------------------
# Figure 1.8: Kitchen job ads vs all occupations (§1.4.4)
# ---------------------------------------------------------------------------
def fig_ws1_hospitality_kitchen_ads():
    rows = [
        ("Cooks", 1159, 1302, st.ORANGE),
        ("Chefs", 3280, 3659, st.NAVY),
        ("Bakers & Pastrycooks", 417, 449, st.BLUE),
        ("All occupations", 221_306, 220_012, st.PALE),
    ]
    labels = [r[0] for r in rows]
    changes = [(r[2] / r[1] - 1) * 100 for r in rows]
    cols = [r[3] for r in rows]

    fig, ax = plt.subplots(figsize=(7.4, 3.6), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Kitchen job ads rose 8–12% year-on-year while all-occupation ads fell 0.6%",
        "Year-on-year change in online job ads, October 2025 to October 2026 (3-month moving average)",
        "Source: JSA Internet Vacancy Index, ANZSCO 4-digit occupations, Oct 2026 (3-month moving average; all industries). Occupations: Chefs (3513), Cooks (3514), Bakers & Pastrycooks (3511).",
    )

    y = np.array([0, 1, 2, 3.25])
    ax.barh(y, changes, color=cols, height=0.58)
    ax.axvline(0, color=st.INK, lw=0.8)
    ax.axhline(2.62, color=st.RULE, lw=0.8, ls="--")

    ax.text(17.5, -0.58, "Online ads\nOct 2025 → Oct 2026", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color=st.GREY)
    for yi, (name, b, a, col), chg in zip(y, rows, changes):
        if chg >= 0:
            ax.text(chg + 0.3, yi, f"+{chg:.1f}%", va="center", ha="left", fontsize=8.4, fontweight="bold", color=col)
        else:
            ax.text(chg - 0.3, yi, f"{chg:.1f}%", va="center", ha="right", fontsize=8.4, fontweight="bold", color=st.GREY)
        ax.text(17.5, yi, f"{b:,} → {a:,}", va="center", ha="center", fontsize=8.0, color=st.INK)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8.4, fontweight="bold", color=st.INK)
    ax.invert_yaxis()
    ax.set_xlim(-3.2, 21.5)
    ax.set_xticks([0, 5, 10, 15])
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f"+{int(v)}%" if v > 0 else f"{int(v)}%"))
    ax.set_xlabel("Year-on-year change in online job ads", fontsize=8.0, color=st.GREY)
    st.style_axes(ax, "x")

    fig.subplots_adjust(left=0.24, right=0.96, top=top - 0.04, bottom=bottom + 0.11)
    st.save(fig, OUT / "fig_ws1_hospitality_kitchen_ads")


# ---------------------------------------------------------------------------
# Figure G.7: Hospitality jobs & vacancies by state (Appendix G)
# ---------------------------------------------------------------------------
def fig_ws1_hospitality_state_vacancies():
    states = ["NSW", "VIC", "QLD", "WA", "SA", "TAS", "ACT", "NT"]
    jobs_share = [32.4, 25.2, 21.5, 10.1, 6.3, 2.0, 1.7, 0.9]
    vac_share = [22.4, 27.9, 25.0, 13.2, 4.1, 3.5, 2.4, 1.5]
    per_100 = [1.8, 2.9, 3.0, 3.4, 1.7, 4.6, 3.7, 4.3]

    fig, ax = plt.subplots(figsize=(7.4, 4.4), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "VIC, QLD and WA hold 66% of hospitality vacancies; TAS and NT have highest intensity",
        "State share of national hospitality jobs (pale) vs vacancies (navy), and vacancies per 100 jobs (right), Jun qtr 2026",
        "Source: ABS Labour Account modelled state estimates, June quarter 2026 (filled jobs include second jobs; TAS/NT/ACT indicative). Orange rates exceed Australia average (2.6).",
    )

    y = np.arange(len(states))
    h = 0.36
    ax.barh(y - h / 2, jobs_share, height=h, color=st.PALE_BLUE, label="Share of national hospitality jobs")
    ax.barh(y + h / 2, vac_share, height=h, color=st.NAVY, label="Share of national hospitality vacancies")

    ax.text(39.5, -0.65, "Vacancies /\n100 jobs", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color=st.GREY)
    for i, (js, vs, rate) in enumerate(zip(jobs_share, vac_share, per_100)):
        ax.text(js + 0.5, i - h / 2, f"{js:.1f}%", va="center", ha="left", fontsize=7.6, color=st.GREY)
        ax.text(vs + 0.5, i + h / 2, f"{vs:.1f}%", va="center", ha="left", fontsize=7.6, fontweight="bold", color=st.NAVY)
        rc = st.ORANGE if rate >= 4.0 else (st.NAVY if rate > 2.6 else st.GREY)
        ax.text(39.5, i, f"{rate:.1f}", va="center", ha="center", fontsize=8.4, fontweight="bold", color=rc)

    ax.text(39.5, len(states) - 0.15, "AUS: 2.6", ha="center", va="top", fontsize=7.4, color=st.GREY)
    ax.set_yticks(y)
    ax.set_yticklabels(states, fontsize=8.4, fontweight="bold", color=st.INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 44)
    ax.set_xticks([0, 10, 20, 30])
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f"{int(v)}%"))
    ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.42, -0.25), ncol=2, fontsize=7.8)
    st.style_axes(ax, "x")

    fig.subplots_adjust(left=0.09, right=0.96, top=top - 0.05, bottom=bottom + 0.17)
    st.save(fig, OUT / "fig_ws1_hospitality_state_vacancies")


# ---------------------------------------------------------------------------
# Figure G.9: Hospitality training costs (Appendix G)
# ---------------------------------------------------------------------------
def fig_ws1_hospitality_training_costs():
    idr_per_aud = 12_204
    courses = [
        ("Cert III in Commercial Cookery\n(Cooks — pilot pathway)", 21_840, "1 year", st.ORANGE),
        ("Cert III in Patisserie\n(Pastrycooks — pilot pathway)", 21_840, "1 year", st.ORANGE),
        ("Cert III + Cert IV Kitchen Management\n(Chefs)", 32_760, "1.5 years", st.BLUE),
        ("Diploma of Hospitality Management\n(Chefs, package)", 41_980, "2 years", st.NAVY),
        ("Adv. Diploma of Hospitality Mgmt\n(Chefs, package)", 51_200, "2.5 years", st.NAVY),
    ]
    labels = [c[0] for c in courses]
    fees = [c[1] for c in courses]
    durs = [c[2] for c in courses]
    cols = [c[3] for c in courses]

    fig, ax = plt.subplots(figsize=(7.4, 3.8), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Onshore hospitality tuition runs A$21.8k (1 yr) to A$51.2k (2.5 yrs)",
        "Full-fee international student tuition (2026 benchmark) and duration; orange = 1-year Cert III pilot pathways",
        "Source: William Angliss Institute (Melbourne) International Course Fees 2026 (tuition only). IDR converted at Rp 12,204 per A$1 (RBA, 2 Dec 2026).",
    )

    y = np.arange(len(courses))
    ax.barh(y, fees, color=cols, height=0.60)
    ax.text(87_000, -0.58, "Duration", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color=st.GREY)
    for i, (fee, dur, col) in enumerate(zip(fees, durs, cols)):
        idr_m = fee * idr_per_aud / 1e6
        tc = st.ORANGE if col == st.ORANGE else st.NAVY
        ax.text(fee + 1_100, i, f"A${fee:,} (Rp {idr_m:.1f}m)", va="center", ha="left", fontsize=7.8, fontweight="bold", color=tc)
        ax.text(87_000, i, dur, va="center", ha="center", fontsize=8.0, color=st.INK)

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7.9, color=st.INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 95_000)
    ax.set_xticks([0, 10_000, 20_000, 30_000, 40_000, 50_000])
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: "0" if v == 0 else f"A${int(v/1000)}k"))
    ax.set_xlabel("Full-fee international tuition, 2026 (A$)", fontsize=8.0, color=st.GREY)
    st.style_axes(ax, "x")

    fig.subplots_adjust(left=0.33, right=0.96, top=top - 0.04, bottom=bottom + 0.11)
    st.save(fig, OUT / "fig_ws1_hospitality_training_costs")


def _au_state_geometries():
    """Return {state_code: shapely_geometry} for the 8 Australian states/territories."""
    import geopandas as gpd
    from shapely.geometry import Polygon, box

    shp = ROOT / ".venv" / "lib" / "python3.15" / "site-packages" / "pyogrio" / "tests" / "fixtures" / "naturalearth_lowres" / "naturalearth_lowres.shp"
    world = gpd.read_file(shp)
    au = world[world["name"] == "Australia"].geometry.iloc[0]
    parts = sorted(au.geoms, key=lambda g: g.area, reverse=True)
    mainland, tas = parts[0], parts[1]

    wa = mainland.intersection(box(110, -40, 129.0, -10))
    nt = mainland.intersection(box(129.0, -26.0, 138.0, -10))
    sa = mainland.intersection(box(129.0, -40.0, 141.0, -26.0))

    qld_mask = Polygon([
        (138.0, -10.0), (156.0, -10.0), (156.0, -28.16),
        (153.55, -28.16), (152.5, -28.35), (151.8, -28.9), (150.5, -28.6),
        (149.0, -29.0), (141.0, -29.0), (141.0, -26.0), (138.0, -26.0),
    ])
    qld = mainland.intersection(qld_mask)

    vic_mask = Polygon([
        (141.0, -40.0), (141.0, -34.02), (142.1, -34.2), (143.6, -35.3),
        (144.8, -36.05), (146.9, -36.08), (148.2, -36.8), (149.98, -37.51),
        (151.0, -40.0),
    ])
    vic = mainland.intersection(vic_mask)

    act = Polygon([
        (148.78, -35.12), (149.38, -35.12), (149.38, -35.92), (148.78, -35.92),
    ])
    nsw = mainland.difference(wa).difference(nt).difference(sa).difference(qld).difference(vic).difference(act)

    return {
        "WA": wa, "NT": nt, "SA": sa, "QLD": qld,
        "NSW": nsw, "VIC": vic, "TAS": tas, "ACT": act,
    }


# ---------------------------------------------------------------------------
# Figure 1.9: 2x2 Australian state growth choropleth across all 4 sectors (§1.5)
# ---------------------------------------------------------------------------
def fig_ws1_state_growth_map():
    import geopandas as gpd
    from matplotlib.colors import LinearSegmentedColormap, Normalize
    from matplotlib.cm import ScalarMappable

    states = _au_state_geometries()

    # JSA 2025 Employment Projections, Table 2 (matches Table G.16b)
    panels = [
        ("Health Care & Social Assistance", 23,
         {"NSW": 20, "VIC": 26, "QLD": 25, "SA": 16, "WA": 27, "TAS": 12, "NT": 18, "ACT": 23}),
        ("Construction", 12,
         {"NSW": 13, "VIC": 15, "QLD": 11, "SA": 10, "WA": 6, "TAS": 10, "NT": 5, "ACT": 12}),
        ("Manufacturing", 12,
         {"NSW": 12, "VIC": 12, "QLD": 11, "SA": 9, "WA": 12, "TAS": 9, "NT": 3, "ACT": 11}),
        ("Accommodation & Food Services", 10,
         {"NSW": 9, "VIC": 11, "QLD": 10, "SA": 8, "WA": 10, "TAS": 6, "NT": 8, "ACT": 10}),
    ]

    cmap = LinearSegmentedColormap.from_list(
        "llv_blues", ["#EAF2FB", "#B7D5F4", "#6CAEE8", "#257DE0", "#0E3D7E"]
    )
    norm = Normalize(vmin=0, vmax=28)

    # Interior label coordinates (lon, lat) and callout configs for small states
    interior = {
        "WA": (121.6, -25.2),
        "NT": (133.5, -19.8),
        "SA": (135.7, -30.0),
        "QLD": (144.6, -22.2),
        "NSW": (146.6, -32.3),
    }
    callouts = {
        "VIC": ((144.6, -36.9), (140.5, -40.8), "right"),
        "ACT": ((149.1, -35.5), (154.2, -36.3), "left"),
        "TAS": ((146.6, -42.1), (151.0, -42.5), "left"),
    }

    fig, axes = plt.subplots(2, 2, figsize=(7.4, 6.4), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Healthcare leads 10-year growth in every state; trades and hospitality vary by region",
        "Projected 10-year employment growth by state and territory, May 2025 to May 2035 (all occupations in each division)",
        "Source: Jobs and Skills Australia, 2025 Employment Projections, Table 2 (full state data in companion Excel Data Pack). Shared colour scale across all four panels.",
    )

    for ax, (title, aus_val, vals) in zip(axes.flat, panels):
        gdf = gpd.GeoDataFrame(
            {"state": list(states.keys()), "val": [vals[k] for k in states.keys()]},
            geometry=list(states.values()),
        )
        gdf.plot(
            ax=ax, column="val", cmap=cmap, norm=norm,
            edgecolor="#FFFFFF", linewidth=0.75, zorder=2,
        )
        ax.set_title(f"{title} (AUS +{aus_val}%)", fontsize=8.0, fontweight="bold",
                     color=st.NAVY, loc="left", pad=3)

        for code, (lx, ly) in interior.items():
            v = vals[code]
            tc = "#FFFFFF" if v >= 16 else st.INK
            ax.text(lx, ly, f"{code}\n+{v}%", ha="center", va="center",
                    fontsize=7.0, fontweight="bold", color=tc, linespacing=1.15, zorder=4)

        for code, (xy, xytext, ha) in callouts.items():
            v = vals[code]
            ax.annotate(
                f"{code} +{v}%", xy=xy, xytext=xytext, ha=ha, va="center",
                fontsize=6.8, fontweight="bold", color=st.INK,
                arrowprops=dict(arrowstyle="-", color=st.GREY, lw=0.65),
                zorder=5,
            )

        ax.set_xlim(112.0, 159.5)
        ax.set_ylim(-44.6, -9.8)
        ax.set_aspect("equal")
        ax.axis("off")

    fig.subplots_adjust(left=0.02, right=0.98, top=top - 0.03, bottom=bottom + 0.12,
                        wspace=0.04, hspace=0.14)

    cax = fig.add_axes([0.24, bottom + 0.062, 0.52, 0.018])
    sm = ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
    cb.set_ticks([0, 5, 10, 15, 20, 25])
    cb.set_ticklabels(["0%", "5%", "10%", "15%", "20%", "25%+"])
    cb.ax.tick_params(labelsize=7.2, length=2.5, color=st.GREY, labelcolor=st.INK)
    cb.outline.set_edgecolor(st.BORDER)
    cb.outline.set_linewidth(0.5)
    cb.set_label("Projected 10-year employment growth (%)", fontsize=7.5, color=st.GREY, labelpad=2)

    st.save(fig, OUT / "fig_ws1_state_growth_map", svg=False)


# ---------------------------------------------------------------------------
# Figure G.3: Manufacturing 10-year state growth map (Appendix G)
# ---------------------------------------------------------------------------
def fig_ws1_mfg_state_growth():
    import geopandas as gpd
    import pandas as pd
    from matplotlib.colors import LinearSegmentedColormap, Normalize
    from matplotlib.cm import ScalarMappable

    states = _au_state_geometries()
    proj = pd.read_csv(ROOT / "data" / "reference" / "employment_projections_state.csv")
    all_ind = dict(zip(proj["state"], proj["projected_growth_2025_2035_pct"]))

    # JSA 2025/2026 Employment Projections, Table 2: Manufacturing 10-year growth (May 2025 to May 2035)
    mfg_vals = {
        "NSW": 12.5, "VIC": 12.4, "WA": 11.5, "QLD": 10.7,
        "ACT": 10.7, "SA": 9.4, "TAS": 9.0, "NT": 2.6,
    }

    cmap = LinearSegmentedColormap.from_list(
        "llv_blues", ["#EAF2FB", "#B7D5F4", "#6CAEE8", "#257DE0", "#0E3D7E"]
    )
    norm = Normalize(vmin=0, vmax=14)

    interior = {
        "WA": (121.6, -25.2),
        "NT": (133.5, -19.8),
        "SA": (135.7, -29.4),
        "QLD": (144.6, -22.2),
        "NSW": (146.4, -32.2),
    }
    callouts = {
        "VIC": ((144.6, -37.0), (140.4, -41.2), "right"),
        "ACT": ((149.1, -35.5), (153.8, -36.3), "left"),
        "TAS": ((146.6, -42.1), (151.2, -42.6), "left"),
    }

    fig, ax = plt.subplots(figsize=(6.8, 5.2), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "NSW (+12.5%), VIC (+12.4%) and WA (+11.5%) lead 10-year manufacturing growth",
        "Projected manufacturing employment growth by state and territory, May 2025 to May 2035 (Australia: +11.7%, 874,300 to 976,300)",
        "Source: JSA 2026, Employment Projections: Outlook for states and territories, Table 2. All-industry 10-year growth shown in parentheses.",
    )

    gdf = gpd.GeoDataFrame(
        {"state": list(states.keys()), "val": [mfg_vals[k] for k in states.keys()]},
        geometry=list(states.values()),
    )
    gdf.plot(ax=ax, column="val", cmap=cmap, norm=norm, edgecolor="#FFFFFF", linewidth=0.85, zorder=2)

    for code, (lx, ly) in interior.items():
        v = mfg_vals[code]
        dark = v >= 8.5
        tc = "#FFFFFF" if dark else st.INK
        sc = "#E6F0FA" if dark else st.GREY
        ax.text(lx, ly + 0.1, f"{code}\n+{v:.1f}%", ha="center", va="bottom",
                fontsize=8.0, fontweight="bold", color=tc, linespacing=1.15, zorder=4)
        ax.text(lx, ly - 0.35, f"(all industries {all_ind[code]:.1f}%)", ha="center", va="top",
                fontsize=5.6, color=sc, zorder=4)

    for code, (xy, (tx, ty), ha) in callouts.items():
        v = mfg_vals[code]
        arrow_start = (tx + 0.5, ty + 0.1) if ha == "right" else (tx - 0.5, ty - 0.1)
        ax.annotate("", xy=xy, xytext=arrow_start,
                    arrowprops=dict(arrowstyle="-", color=st.GREY, lw=0.75), zorder=5)
        ax.text(tx, ty + 0.05, f"{code} +{v:.1f}%", ha=ha, va="bottom",
                fontsize=7.8, fontweight="bold", color=st.INK, zorder=5)
        ax.text(tx, ty - 0.3, f"(all industries {all_ind[code]:.1f}%)", ha=ha, va="top",
                fontsize=5.8, color=st.GREY, zorder=5)

    ax.set_xlim(112.0, 163.5)
    ax.set_ylim(-45.5, -9.8)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.subplots_adjust(left=0.02, right=0.98, top=top - 0.02, bottom=bottom + 0.13)

    cax = fig.add_axes([0.24, bottom + 0.068, 0.52, 0.022])
    sm = ScalarMappable(cmap=cmap, norm=norm)
    sm.set_array([])
    cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
    cb.set_ticks([0, 2, 4, 6, 8, 10, 12, 14])
    cb.set_ticklabels(["0%", "2%", "4%", "6%", "8%", "10%", "12%", "14%"])
    cb.ax.tick_params(labelsize=7.4, length=2.5, color=st.GREY, labelcolor=st.INK)
    cb.outline.set_edgecolor(st.BORDER)
    cb.outline.set_linewidth(0.5)
    cb.set_label("Projected 10-year manufacturing employment growth (%)  |  Australia: +11.7%",
                 fontsize=7.5, color=st.GREY, labelpad=3)

    st.save(fig, OUT / "fig_ws1_mfg_state_growth", svg=False)


# ---------------------------------------------------------------------------
# Figure 1.10: Indonesian factor by priority sector (§1.6)
# ---------------------------------------------------------------------------
def fig_ws1_indonesian_factor():
    sectors = [
        "Accommodation &\nFood Services",
        "Health Care &\nSocial Assistance",
        "Manufacturing",
        "Construction",
    ]
    idn_factor = [3.38, 1.04, 0.75, 0.23]
    sesa_factor = [1.99, 1.54, 0.98, 0.31]
    anz_factor = [0.78, 0.90, 1.03, 1.14]

    fig, ax = plt.subplots(figsize=(7.2, 4.1), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Indonesians over-index in hospitality (3.4×) but trail regional peers in care and trades",
        "Workforce representation factor across all blue-collar occupations in the 4 priority sectors (1.0 = national average)",
        "Source: ABS Census 2021 TableBuilder (6-digit OCCP × 4-digit BPLP; 55 blue-collar unit groups across the 4 priority sectors, 1.84M workers; latest complete census).",
    )

    y = np.arange(len(sectors))
    h = 0.25
    ax.barh(y - h, idn_factor, height=h, color=st.ORANGE, label="Indonesia-born")
    ax.barh(y, sesa_factor, height=h, color=st.NAVY, label="SE & South Asia ex-Indonesia (17 nations)")
    ax.barh(y + h, anz_factor, height=h, color=st.PALE_BLUE, label="ANZ (Australia & New Zealand)")
    ax.axvline(1.0, color=st.GREY, ls="--", lw=1.1, zorder=1)
    ax.text(1.0, -0.52, "All-Australia average = 1.0", fontsize=7.5, color=st.GREY, ha="center", va="bottom")

    lbl_bbox = dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.85)
    for i, (v_idn, v_s, v_a) in enumerate(zip(idn_factor, sesa_factor, anz_factor)):
        ax.text(v_idn + 0.06, i - h, f"{v_idn:.2f}×", va="center", ha="left", fontsize=7.8, fontweight="bold", color=st.ORANGE, bbox=lbl_bbox, zorder=3)
        ax.text(v_s + 0.06, i, f"{v_s:.2f}×", va="center", ha="left", fontsize=7.8, color=st.NAVY, bbox=lbl_bbox, zorder=3)
        ax.text(v_a + 0.06, i + h, f"{v_a:.2f}×", va="center", ha="left", fontsize=7.8, color=st.GREY, bbox=lbl_bbox, zorder=3)

    ax.set_yticks(y)
    ax.set_yticklabels(sectors, fontsize=8.4, color=st.INK)
    ax.set_ylim(len(sectors) - 0.45, -0.68)
    ax.set_xlim(0, 4.0)
    ax.set_xlabel("Representation factor (sector share ÷ all-employed share; 1.0 = national average)", fontsize=8.1, color=st.GREY, labelpad=4)
    ax.legend(frameon=False, loc="lower right", fontsize=7.8)
    st.style_axes(ax, "x")

    fig.subplots_adjust(left=0.22, right=0.95, top=top - 0.02, bottom=bottom + 0.11)
    st.save(fig, OUT / "fig_ws1_indonesian_factor")


# ---------------------------------------------------------------------------
# Figure 1.5: Manufacturing focus-trade job ads (§1.4.3)
# ---------------------------------------------------------------------------
def fig_ws1_mfg_job_ads():
    """Plot online job ads (3-month moving average) for the 4 focus manufacturing occupations."""
    target_codes = {
        3232: ("Metal Fitters & Machinists (3232)", st.NAVY),
        3223: ("Structural Steel & Welding (3223)", st.BLUE),
        3511: ("Bakers & Pastrycooks (3511)", st.ORANGE),
        3941: ("Cabinetmakers (3941)", st.AQUA),
    }
    series: dict[int, list[tuple[float, float]]] = {code: [] for code in target_codes}
    csv_path = ROOT / "data" / "reference" / "ivi_occupation_state_timeseries.csv"
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row["state"] != "Australia":
                continue
            code = int(row["anzsco_code"])
            if code not in target_codes:
                continue
            m_str = row["month"]
            if not ("2021-10-01" <= m_str <= "2026-10-01"):
                continue
            yr, mo, _ = map(int, m_str.split("-"))
            x_val = yr + (mo - 1) / 12.0
            series[code].append((x_val, float(row["vacancies_3mma"])))

    fig, ax = plt.subplots(figsize=(7.4, 4.3), dpi=st.DPI)
    bottom, top = st.frame_figure(
        fig, "report",
        "Metal fitter (3,007) and welder (1,669) ads anchor manufacturing demand",
        "Online job ads for the four focus manufacturing occupations, October 2021 to October 2026 (3-month moving average)",
        "Source: JSA 2026, Internet Vacancy Index, ANZSCO 4-digit occupations, Australia (3-month moving average, October 2026).",
    )

    for code, (label, col) in target_codes.items():
        pts = sorted(series[code])
        xs = [p[0] for p in pts]
        ys = [p[1] for p in pts]
        ax.plot(xs, ys, color=col, lw=2.0, label=label, zorder=3)
        ax.scatter([xs[-1]], [ys[-1]], color=col, s=24, zorder=4)
        end_lbl = f"{int(round(ys[-1])):,}"
        if code == 3511:
            ax.annotate(
                end_lbl, xy=(xs[-1], ys[-1]), xytext=(xs[-1] + 0.14, ys[-1] + 185),
                fontsize=8.2, fontweight="bold", color=col, va="center", ha="left",
                arrowprops=dict(arrowstyle="-", color=col, lw=0.75, shrinkA=0, shrinkB=2),
                zorder=5,
            )
        elif code == 3941:
            ax.annotate(
                end_lbl, xy=(xs[-1], ys[-1]), xytext=(xs[-1] + 0.14, ys[-1] - 115),
                fontsize=8.2, fontweight="bold", color=col, va="center", ha="left",
                arrowprops=dict(arrowstyle="-", color=col, lw=0.75, shrinkA=0, shrinkB=2),
                zorder=5,
            )
        else:
            ax.text(xs[-1] + 0.08, ys[-1], end_lbl, fontsize=8.2, fontweight="bold", color=col, va="center", ha="left")

    ax.set_xlim(2021.70, 2027.22)
    ax.set_ylim(0, 4550)
    ax.set_xticks([2021.75, 2022.75, 2023.75, 2024.75, 2025.75, 2026.75])
    ax.set_xticklabels(["Oct\n2021", "Oct\n2022", "Oct\n2023", "Oct\n2024", "Oct\n2025", "Oct\n2026"])
    ax.yaxis.set_major_formatter(mtick.FuncFormatter(st.thousands))
    ax.set_ylabel("Online job ads (3-month average)", fontsize=8.2, color=st.GREY)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.48, -0.15), ncol=2, fontsize=8.0)
    st.style_axes(ax, "y")

    fig.subplots_adjust(left=0.10, right=0.96, top=top - 0.02, bottom=bottom + 0.19)
    st.save(fig, OUT / "fig_ws1_mfg_job_ads")


# ---------------------------------------------------------------------------
# Figure G.5: Manufacturing 482 holders + overseas-born share (Appendix G)
# ---------------------------------------------------------------------------
def fig_ws1_mfg_overseas_workers():
    """Plot 2-panel manufacturing 482 visa holders (2016-2026) and overseas-born workforce share."""
    years = np.arange(2016, 2027)
    x_lbls = [f"{y % 100:02d}" for y in years]

    # Panel (a): 30 Sep primary 482 visa holders with a manufacturing sponsor.
    # 2016-2025 extracted from backup chart; 2026 pinned to audited Home Affairs BP0014 values (sum = 14,233).
    nsw = np.array([1616, 1524, 1616, 1593, 1501, 1363, 1340, 1983, 2902, 3706, 4193], dtype=float)
    vic = np.array([1286, 1241, 1149, 1149, 1080, 1011, 1080, 1700, 2182, 2711, 3170], dtype=float)
    qld = np.array([735, 689, 758, 781, 781, 735, 758, 1126, 2091, 2895, 3464], dtype=float)
    wa = np.array([965, 781, 689, 689, 666, 597, 666, 965, 1746, 2091, 2401], dtype=float)
    other = np.array([368, 345, 276, 276, 253, 253, 230, 345, 620, 804, 1005], dtype=float)
    # Indonesians (right axis); 2022 = 29, 2026 = 150 pinned.
    idn = np.array([32, 34, 29, 29, 27, 19, 29, 51, 79, 113, 150], dtype=float)

    # Panel (b): Overseas-born share of manufacturing workers, year to August (%).
    # 2016-2025 extracted from backup chart; 2026 (and AUS 2016) pinned to audited ABS LFS values.
    rp_series = [
        ("WA",   st.NAVY,   "-",  [39.9, 44.6, 45.5, 41.5, 43.9, 42.3, 45.5, 44.1, 45.6, 47.1, 48.0]),
        ("VIC",  st.BLUE,   "-",  [36.2, 38.0, 38.6, 40.7, 40.4, 40.4, 39.8, 43.8, 42.5, 45.2, 44.3]),
        ("NSW",  "#2E75B6", "-",  [38.4, 39.3, 39.5, 39.6, 38.1, 42.8, 40.0, 37.0, 43.8, 43.5, 41.1]),
        ("AUS",  st.ORANGE, "--", [34.2, 35.6, 36.5, 36.3, 36.0, 38.4, 37.0, 37.9, 39.7, 40.3, 39.8]),
        ("QLD",  "#8FAADC", "-",  [30.3, 29.5, 30.0, 29.4, 28.9, 33.0, 30.7, 32.7, 33.4, 31.9, 32.9]),
        ("SA",   st.PALE,   "-",  [22.5, 26.2, 28.9, 26.7, 27.8, 30.0, 27.9, 28.8, 32.0, 28.5, 29.7]),
    ]

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.8, 4.2), dpi=st.DPI, gridspec_kw={"width_ratios": [1.05, 1.0]})
    bottom, top = st.frame_figure(
        fig, "report",
        "Manufacturing 482 holders tripled since 2021; WA relies most on overseas workers (48%)",
        "(a) Primary 482 visa holders with a manufacturing sponsor & Indonesians (right axis); (b) overseas-born workforce share, 2016–2026",
        "Source: (a) Home Affairs 2026, BP0014 primary holders (30 Sep); (b) ABS Labour Force Survey via TableBuilder (years to Aug; TAS/NT/ACT samples too small).",
    )

    # Panel (a) stacked bars
    w = 0.72
    b_vic = nsw
    b_qld = b_vic + vic
    b_wa = b_qld + qld
    b_oth = b_wa + wa
    a1.bar(years, nsw, width=w, color=st.NAVY, label="NSW", zorder=2)
    a1.bar(years, vic, width=w, bottom=b_vic, color=st.BLUE, label="VIC", zorder=2)
    a1.bar(years, qld, width=w, bottom=b_qld, color="#7AA6DE", label="QLD", zorder=2)
    a1.bar(years, wa, width=w, bottom=b_wa, color=st.PALE_BLUE, label="WA", zorder=2)
    a1.bar(years, other, width=w, bottom=b_oth, color=st.RULE, label="Other states", zorder=2)

    a1.set_ylim(0, 16000)
    a1.set_yticks(range(0, 16001, 2000))
    a1.yaxis.set_major_formatter(mtick.FuncFormatter(st.thousands))
    a1.set_xticks(years)
    a1.set_xticklabels(x_lbls)
    a1.set_ylabel("Primary visa holders", fontsize=8.0, color=st.GREY)
    a1.set_title("(a) 482 visa holders with a manufacturing sponsor,\n30 Sep", loc="left", fontsize=8.0, fontweight="bold", color=st.NAVY, pad=6)
    st.style_axes(a1, "y")

    # Panel (a) right axis: Indonesians
    a1r = a1.twinx()
    line_idn = a1r.plot(
        years, idn, color=st.ORANGE, lw=1.9, marker="o", markersize=3.6,
        label="Indonesians (right axis)", zorder=5,
    )
    a1r.text(2026 - 0.15, 150 + 6, "150", ha="right", va="bottom", fontsize=7.6, fontweight="bold", color=st.ORANGE, zorder=6)
    a1r.set_ylim(0, 200)
    a1r.set_yticks(range(0, 201, 25))
    a1r.tick_params(axis="y", colors=st.ORANGE, labelsize=7.5, length=3, width=0.6)
    for s in ("top", "left", "bottom"):
        a1r.spines[s].set_visible(False)
    a1r.spines["right"].set_visible(True)
    a1r.spines["right"].set_color(st.ORANGE)
    a1r.spines["right"].set_linewidth(0.8)

    h1, l1 = a1.get_legend_handles_labels()
    h2, l2 = a1r.get_legend_handles_labels()
    a1.legend(h1 + h2, l1 + l2, frameon=False, loc="upper left", fontsize=7.0, handlelength=1.4, labelspacing=0.3)

    # Panel (b) overseas-born share lines
    for name, col, ls, vals in rp_series:
        lw = 1.8 if name in ("WA", "AUS") else 1.5
        a2.plot(years, vals, color=col, lw=lw, ls=ls, zorder=4 if name == "WA" else 3)
        y_end = vals[-1]
        y_off = 0.0
        if name == "NSW":
            y_off = 0.25
        elif name == "AUS":
            y_off = -0.35
        a2.text(2026.25, y_end + y_off, f"{name} {y_end:.1f}%", va="center", ha="left", fontsize=7.4, fontweight="bold" if name in ("WA", "AUS") else "normal", color=col)

    a2.set_xlim(2015.6, 2028.7)
    a2.set_ylim(18, 52)
    a2.set_yticks(range(20, 51, 5))
    a2.set_xticks(years)
    a2.set_xticklabels(x_lbls)
    a2.set_ylabel("%", fontsize=8.0, color=st.GREY)
    a2.set_title("(b) Overseas-born share of manufacturing\nworkers, year to August", loc="left", fontsize=8.0, fontweight="bold", color=st.NAVY, pad=6)
    st.style_axes(a2, "y")

    fig.subplots_adjust(left=0.09, right=0.97, top=top - 0.09, bottom=bottom + 0.08, wspace=0.28)
    st.save(fig, OUT / "fig_ws1_mfg_overseas_workers")


# ---------------------------------------------------------------------------
# Framed high-res maps & Manufacturing workbook PNGs (consistent LLV framing)
# ---------------------------------------------------------------------------
def frame_maps_and_mfg_series():
    if not SCRATCH.exists():
        print("Scratch archive not present; skipping framed map/mfg regeneration.")
        return

    # Figure G.2: Construction 10-year state growth map (ppt_media/image4.png)
    _frame_existing_png(
        SCRATCH / "ppt_media/image4.png",
        "fig_ws1_construction_state_growth",
        "Victoria (+15%), NSW (+13%) and ACT (+12%) lead 10-year construction growth",
        "Projected construction employment growth by state and territory, May 2025 to May 2035 (Australia: +12%)",
        "Source: JSA 2025 Employment Projections (Victoria University), Table 2. All-industry 10-year growth shown in parentheses.",
        figsize=(6.8, 5.2),
    )

    # Figure G.3: Manufacturing GDP share (Image 1 — crop bottom 'Image 1.' caption)
    _frame_existing_png(
        SCRATCH / "Manufacturing Sector Graphics/Image 1.png",
        "fig_ws1_mfg_gdp",
        "Manufacturing's GDP share fell from 13.7% in 1989–90 to 5.1% in 2025–26",
        "Manufacturing share of Australian GDP, current prices, 1989–90 to 2025–26",
        "Source: ABS 2026, Australian National Accounts: State Accounts 2025–26, Table 10, current prices (released 18 November 2026).",
        crop_bottom=0.16,
        figsize=(7.4, 4.1),
    )

    # Figure G.8: Hospitality state growth map (Picture4.png — crop top black title & bottom source)
    _frame_existing_png(
        SCRATCH / "Hospitality Sector Graphics/Picture4.png",
        "fig_ws1_hospitality_state_growth",
        "Victoria (+11%), QLD (+10%) and WA (+10%) lead 10-year hospitality growth",
        "Projected hospitality employment growth by state and territory, May 2025 to May 2035 (Australia: +10%)",
        "Source: JSA 2025 Employment Projections (Victoria University), Table 2. Accommodation and Food Services; all-industry growth in parentheses.",
        crop_top=0.09,
        crop_bottom=0.05,
        figsize=(6.8, 5.2),
    )


if __name__ == "__main__":
    fig_ws1_industries()
    fig_ws1_carer_trend()
    fig_ws1_healthcare_workforce()
    fig_ws1_construction_employment()
    fig_ws1_construction_top4_trades()
    fig_ws1_mfg_job_ads()
    fig_ws1_mfg_subdivision_growth()
    fig_ws1_mfg_482_grants()
    fig_ws1_mfg_overseas_workers()
    fig_ws1_hospitality_employment()
    fig_ws1_hospitality_kitchen_ads()
    fig_ws1_hospitality_state_vacancies()
    fig_ws1_hospitality_training_costs()
    fig_ws1_state_growth_map()
    fig_ws1_mfg_state_growth()
    fig_ws1_indonesian_factor()
    frame_maps_and_mfg_series()
    print("Generated all unified LLV-style WS1 figures in", OUT)
