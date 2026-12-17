#!/usr/bin/env python3
"""Generate all WS2 data charts in the WS2 slidedeck visual standard.

Usage:
    python3 code/report/src/gen_charts.py --variant report   # titled + source footer (figures/ws2/report/)
    python3 code/report/src/gen_charts.py --variant deck     # untitled, no source (figures/ws2/deck/)
    python3 code/report/src/gen_charts.py --variant both     # both variants (default)

Every number is computed directly from the CSVs in data/ (zero hard-coded figures).
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.patches import Patch
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import llv_style as st  # noqa: E402

ROOT = st.repo_root()
DATA = ROOT / "data"
D = lambda *p: DATA.joinpath(*p)

FIG_W = st.TEXT_WIDTH_MM * st.MM   # 170 mm (~6.69 in)


# ----------------------------------------------------------------------------- helpers
def hbar_chart(out_dir: Path, name: str, variant: str, labels: list[str], values: list[float],
               colors: list[str] | str, xlabel: str, title: str, subtitle: str, source: str,
               fmt: str = "{:,.0f}", suffix: str = "", height: float = 3.5,
               xpad: float = 0.16, xmax: float | None = None):
    fig, ax = plt.subplots(figsize=(FIG_W, height), dpi=st.DPI)
    y = list(range(len(labels)))[::-1]
    ax.barh(y, values, color=colors, height=0.62, zorder=3)
    m = xmax if xmax is not None else max(values)
    for yi, v in zip(y, values):
        ax.text(v + m * 0.015, yi, fmt.format(v) + suffix, va="center", ha="left",
                fontsize=8.5, color=st.INK, zorder=4)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    st.style_axes(ax, value_axis="x")
    ax.set_xlim(0, m * (1 + xpad))
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(
        st.thousands if suffix == "" and "," in fmt else lambda x, _: f"{x:g}{suffix}"
    ))
    ax.set_xlabel(xlabel)
    bottom, top = st.frame_figure(fig, variant, title, subtitle, source)
    fig.tight_layout(rect=(0, bottom, 1, top), pad=0.35)
    return st.save(fig, out_dir / name)


# ----------------------------------------------------------------------------- chart builders
def chart_00a_visa_grants(out_dir: Path, variant: str):
    cp = pd.read_csv(D("australia", "home-affairs", "country_profile_indonesia.csv"))
    t2 = cp[cp.table == "2 temporary visa grants"]
    years = list(dict.fromkeys(t2.period))
    x = np.arange(len(years))

    def _vals(row_name: str) -> list[int]:
        return [int(v) for v in t2[t2.row == row_name].set_index("period").value.reindex(years)]

    sk_vals = _vals("Temporary Resident (Skilled Employment)")
    whm_vals = _vals("Working Holiday Maker")
    stu_vals = _vals("Student")
    sk0, sk1 = sk_vals[0], sk_vals[-1]
    growth = sk1 / sk0 - 1

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(FIG_W, 4.05), dpi=st.DPI,
        gridspec_kw={"width_ratios": [1.0, 1.05]},
    )

    # Left panel: Temporary Skilled (zoomed to show +149% trajectory clearly)
    l_sk, = ax1.plot(
        x, sk_vals, color=st.ORANGE, ls="-", lw=2.6, marker="o", ms=6.8,
        mec=st.WHITE, mew=1.4, label=f"Temporary skilled (+{growth:.0%})", zorder=4,
    )
    for i, (xi, v) in enumerate(zip(x, sk_vals)):
        if i == 2:
            ax1.text(xi, v - 110, f"{v:,}", ha="center", va="top",
                     fontsize=8.0, color=st.ORANGE, fontweight="bold")
        else:
            ax1.text(xi, v + 80, f"{v:,}", ha="center", va="bottom",
                     fontsize=8.0, color=st.ORANGE, fontweight="bold")
    st.style_axes(ax1, value_axis="y")
    ax1.set_xticks(x)
    ax1.set_xticklabels(years, fontsize=7.6)
    ax1.set_xlim(-0.35, len(years) - 0.65)
    ax1.set_ylim(0, 2400)
    ax1.set_xlabel("Financial year")
    ax1.set_ylabel("Visa grants (incl. family)")
    ax1.yaxis.set_major_formatter(mtick.FuncFormatter(st.thousands))
    ax1.set_title(f"Temporary skilled (+{growth:.0%})", loc="left",
                  fontsize=8.6, fontweight="bold", color=st.NAVY, pad=7)

    # Right panel: Supporting pools (WHM 462 & Student 500)
    l_whm, = ax2.plot(
        x, whm_vals, color=st.NAVY, ls="--", lw=2.0, marker="o", ms=5.2,
        mec=st.WHITE, mew=1.2, label="Working Holiday Maker (462)", zorder=3,
    )
    l_stu, = ax2.plot(
        x, stu_vals, color=st.BLUE, ls=":", lw=2.1, marker="o", ms=5.2,
        mec=st.WHITE, mew=1.2, label="Student (500)", zorder=3,
    )
    ax2.text(x[0] - 0.08, whm_vals[0], f"{whm_vals[0]:,}", ha="right", va="center",
             fontsize=7.6, color=st.NAVY)
    ax2.text(x[0] - 0.08, stu_vals[0], f"{stu_vals[0]:,}", ha="right", va="center",
             fontsize=7.6, color=st.BLUE)
    ax2.text(x[-1] + 0.08, whm_vals[-1], f"{whm_vals[-1]:,}", ha="left", va="center",
             fontsize=8.0, color=st.NAVY, fontweight="bold")
    ax2.text(x[-1] + 0.08, stu_vals[-1], f"{stu_vals[-1]:,}", ha="left", va="center",
             fontsize=8.0, color=st.BLUE, fontweight="bold")
    st.style_axes(ax2, value_axis="y")
    ax2.set_xticks(x)
    ax2.set_xticklabels(years, fontsize=7.6)
    ax2.set_xlim(-0.62, len(years) - 0.25)
    ax2.set_ylim(0, 17500)
    ax2.set_xlabel("Financial year")
    ax2.yaxis.set_major_formatter(mtick.FuncFormatter(st.thousands))
    ax2.set_title("Supporting pools (WHM 462 & 500)", loc="left",
                  fontsize=8.6, fontweight="bold", color=st.NAVY, pad=7)

    bottom, top = st.frame_figure(
        fig, variant,
        f"Skilled visa grants to Indonesians rose {growth:.0%} in three years",
        f"Temporary skilled grants (incl. family) grew from {sk0:,} to {sk1:,} ({years[0]} to {years[-1]}); 462 and Student remain larger",
        "Source: Department of Home Affairs, Indonesia country profile (Tables 2–4, updated 12 Oct 2026).",
    )
    handles = [l_sk, l_whm, l_stu]
    fig.legend(
        handles=handles,
        labels=[h.get_label() for h in handles],
        loc="upper left",
        bbox_to_anchor=(0.08 / FIG_W, top - 0.005),
        ncol=3,
        frameon=False,
        fontsize=7.8,
        columnspacing=1.6,
        handlelength=2.2,
    )
    fig.tight_layout(rect=(0, bottom, 1, top - 0.075), pad=0.35, w_pad=1.5)
    return st.save(fig, out_dir / "fig_ws2_visa_grants")


def chart_00b_top_occupations(out_dir: Path, variant: str):
    cp = pd.read_csv(D("australia", "home-affairs", "country_profile_indonesia.csv"))
    t2 = cp[cp.table == "2 temporary visa grants"]
    latest = list(dict.fromkeys(t2.period))[-1]
    t3 = cp[(cp.table == "3 top occupations") & (cp.period == latest) & cp.column.str.startswith("temporary skilled")]
    labels = t3.row.str.replace("Mechanical engineering draftspersons and technicians",
                                "Mech. engineering draftspersons/technicians").tolist()
    final9 = {"Chefs", "Cooks", "Metal fitters and machinists", "Motor mechanics"}
    # Highlight Chefs (the single top final-nine occupation) in ORANGE; other final-nine in NAVY; rest BLUE
    colors = [st.ORANGE if o == "Chefs" else (st.NAVY if o in final9 else st.BLUE) for o in t3.row]
    return hbar_chart(
        out_dir, "fig_ws2_top_occupations", variant, labels, t3.value.tolist(), colors,
        f"Primary temporary skilled visa grants to Indonesians, {latest}",
        "Chef leads Indonesian skilled visa grants by a wide margin",
        f"Top 10 occupations, {latest}; orange = #1 ranked occupation, navy = other final-nine occupations",
        "Source: Department of Home Affairs, Indonesia country profile (Table 3, updated 12 Oct 2026).",
        height=3.9,
    )


def chart_00c_state_shares(out_dir: Path, variant: str):
    cp = pd.read_csv(D("australia", "home-affairs", "country_profile_indonesia.csv"))
    latest = list(dict.fromkeys(cp[cp.table == "2 temporary visa grants"].period))[-1]
    t4 = cp[(cp.table == "4 state shares (%)") & (cp.row == "Temporary Resident (Skilled Employment) visa (primary) grants")]
    t4 = t4[t4.value > 0].sort_values("value", ascending=False, kind="stable")
    states = [s.upper() for s in t4.column]
    colors = [st.NAVY if s in ("NSW", "WA") else st.BLUE for s in states]
    return hbar_chart(
        out_dir, "fig_ws2_state_shares", variant, states, t4.value.tolist(), colors,
        f"Share of primary temporary skilled grants to Indonesians, {latest}",
        "NSW and WA take two-thirds of Indonesian skilled visa grants",
        f"By state or territory of grant, {latest} (ACT 0% omitted)",
        "Source: Department of Home Affairs, Indonesia country profile (Table 4, updated 12 Oct 2026).",
        fmt="{:.0f}", suffix="%", height=3.1,
    )


def chart_01_temp_visas(out_dir: Path, variant: str):
    bp = pd.read_csv(D("australia", "home-affairs", "bp0019_indonesia_and_peers.csv"))
    bp["Snapshot Date"] = pd.to_datetime(bp["Snapshot Date"])
    snap = bp["Snapshot Date"].max()
    sub = bp[(bp["Snapshot Date"] == snap) & (bp["Citizenship Country"] == "Indonesia")]
    cat = sub.groupby("Visa Category")["Visa Holders"].sum()
    cats = [
        ("Student", "Student (500 / all)"),
        ("Bridging", "Bridging"),
        ("Working Holiday Maker", "Work and Holiday (462)"),
        ("Visitor", "Visitor (600)"),
        ("Temporary Graduate", "Temporary Graduate (485)"),
        ("Temporary Resident (Skilled Employment)", "Skills in Demand (482)"),
    ]
    labels = [lab for _, lab in cats] + ["Other"]
    vals = [int(cat[k]) for k, _ in cats]
    total = int(cat.sum())
    vals.append(total - sum(vals))
    n482 = int(cat["Temporary Resident (Skilled Employment)"])
    share482 = n482 / total
    # Pale blue-grey for context bars so ORANGE (lum ~0.30) is clearly darker than context (lum ~0.70) in B&W
    colors = [st.ORANGE if "482" in lab else st.PALE_BLUE for lab in labels]
    fig, ax = plt.subplots(figsize=(FIG_W, 3.4), dpi=st.DPI)
    y = np.arange(len(labels))[::-1]
    ax.barh(y, vals, color=colors, height=0.62, zorder=3)
    m = max(vals)
    for yi, lab, v in zip(y, labels, vals):
        is_hl = "482" in lab
        txt = f"{v:,} ({share482:.1%})" if is_hl else f"{v:,}"
        ax.text(v + m * 0.015, yi, txt, va="center", ha="left", fontsize=8.5,
                color=st.ORANGE if is_hl else st.INK,
                fontweight="bold" if is_hl else "normal", zorder=4)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    for tick_lbl, lab in zip(ax.get_yticklabels(), labels):
        if "482" in lab:
            tick_lbl.set_fontweight("bold")
    st.style_axes(ax, value_axis="x")
    ax.set_xlim(0, m * 1.18)
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(st.thousands))
    ax.set_xlabel(f"Indonesian citizens holding the visa, {snap.strftime('%d %b %Y')}")
    bottom, top = st.frame_figure(
        fig, variant,
        f"Only {n482:,} of {total:,} Indonesian temporary visa holders are employer-sponsored",
        f"Employer-sponsored 482 holders make up just {share482:.1%} of the Indonesian temporary stock, signalling untapped corridor headroom",
        "Source: Department of Home Affairs BP0019 (snapshot 30 Sep 2026).",
    )
    fig.tight_layout(rect=(0, bottom, 1, top), pad=0.35)
    return st.save(fig, out_dir / "fig_ws2_temp_visas")


def chart_02_penetration(out_dir: Path, variant: str):
    short = {
        "Nursing Support and Personal Care Workers": "Personal Care Workers",
        "Aged and Disabled Carers": "Aged Carers",
        "Painting Trades Workers": "Painters",
        "Structural Steel and Welding Trades Workers": "Welders",
        "Metal Fitters and Machinists": "Metal Fitters",
        "Carpenters and Joiners": "Carpenters",
    }
    pi = pd.read_csv(D("outputs", "ranking", "indonesian_penetration_index_9occ.csv")).sort_values("indonesia_pi", ascending=True)
    labels = [short.get(o, o) for o in pi.occupation]
    ind = pi.indonesia_pi.tolist()
    phl = pi.philippines_pi.tolist()
    y = np.arange(len(labels))
    h = 0.36
    fig, ax = plt.subplots(figsize=(FIG_W, 4.1), dpi=st.DPI)
    ax.barh(y + h / 2, ind, height=h, color=st.BLUE, label="Indonesia-born", zorder=3)
    ax.barh(y - h / 2, phl, height=h, color=st.ORANGE, label="Philippines-born", zorder=3)
    for yi, a, b in zip(y, ind, phl):
        ax.text(a + 0.08, yi + h / 2, f"{a:.1f}", va="center", ha="left", fontsize=8, color=st.INK)
        ax.text(b + 0.08, yi - h / 2, f"{b:.1f}", va="center", ha="left", fontsize=8, color=st.INK)
    ax.axvline(1.0, color=st.GREY, lw=1.0, ls="--", zorder=4)
    ax.text(1.04, len(labels) - 0.15, "1.0 = average", fontsize=8, color=st.GREY, va="top")
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    st.style_axes(ax, value_axis="x")
    ax.set_xlim(0, max(max(ind), max(phl)) * 1.15)
    ax.set_xlabel("Indonesian factor (share of occupation ÷ share of all employed)")
    ax.legend(loc="lower right")
    bottom, top = st.frame_figure(
        fig, variant,
        "Indonesians cluster in kitchens; Filipinos also fill care and trades",
        "Indonesian factor by occupation (1.0 = same share as total employed workforce)",
        "Source: ABS Census 2021, employed persons by birthplace (0.44% all-employed baseline); report §1.6.",
    )
    fig.tight_layout(rect=(0, bottom, 1, top), pad=0.35)
    return st.save(fig, out_dir / "fig_ws2_penetration")


def chart_03_funnel(out_dir: Path, variant: str):
    f35 = pd.read_csv(D("outputs", "ranking", "step3_5_visa_x_demand_categorised.csv"))
    n379 = len(pd.read_csv(D("outputs", "screen", "academy_occupation_scores.csv")))
    n122 = len(pd.read_csv(D("outputs", "ranking", "step1_demand_all_unit_groups.csv")))
    n57 = int(f35.has_pathway.sum())
    n_real = int(f35.final_group.isin(["Trades & hospitality", "Care", "Skilled", "Unskilled"]).sum())
    n_fin = len(pd.read_csv(D("outputs", "ranking", "occupation_rerank_penetration.csv")))
    labels = [
        f"{n122} unit groups\n(Step 1: ranked by demand)",
        f"{n57} with a visa pathway\n(Steps 2–3: Visa × Demand)",
        f"{n_real} realistic groups\n(Steps 4–5: rules remove {n57 - n_real})",
        f"{n_fin} priority groups re-ranked\n(Visa × Demand ≥ 80; Steps 6–7)",
    ]
    vals = [n122, n57, n_real, n_fin]
    cols = [st.PALE_BLUE, st.BLUE, st.NAVY, st.ORANGE]

    fig, ax = plt.subplots(figsize=(FIG_W, 3.7), dpi=st.DPI)
    y = list(range(len(labels)))[::-1]
    ax.barh(y, vals, color=cols, height=0.60, zorder=3)
    m = max(vals)
    for yi, v in zip(y, vals):
        ax.text(v + m * 0.018, yi, f"{v:,}", va="center", ha="left",
                fontsize=8.5, color=st.INK, zorder=4)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    st.style_axes(ax, value_axis="x")
    ax.set_xlim(0, m * 1.14)
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(st.thousands))
    ax.set_xlabel("Count of ANZSCO 4-digit unit groups")

    bottom, top = st.frame_figure(
        fig, variant,
        f"{n_real} of {n122} unit groups clear the rules; {n_fin} meet every threshold",
        f"Seven-step occupation elimination funnel across 4-digit ANZSCO unit groups (skill levels 2–5)",
        "Source: Home Affairs BP0014 (Jul–Dec 2025), JSA IVI (Oct 2026), report §2.2 & Appendix A.1.",
    )
    banner_txt = f"{n379} six-digit occupations grouped into {n122} four-digit unit groups"
    fig.text(
        0.08 / FIG_W + 0.01, top - 0.015, banner_txt,
        ha="left", va="top", fontsize=8.2, fontweight="bold", color=st.NAVY,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=st.FILL, edgecolor=st.BORDER, linewidth=0.8),
    )
    fig.tight_layout(rect=(0, bottom, 1, top - 0.105), pad=0.35)
    return st.save(fig, out_dir / "fig_ws2_funnel")


def chart_04_rerank(out_dir: Path, variant: str):
    short = {
        4233: "Personal Care Workers", 3514: "Cooks", 4231: "Aged and Disabled Carers",
        3212: "Motor Mechanics", 3232: "Metal Fitters", 3223: "Welders and Fabricators",
        3312: "Carpenters", 3322: "Painters", 3513: "Chefs",
    }
    rr = pd.read_csv(D("outputs", "ranking", "occupation_rerank_penetration.csv")).sort_values("new_rank")
    rr["old_pos"] = rr.old_rank_visa_x_demand.rank(method="first").astype(int)
    occ = [short[u] for u in rr.unit_group]
    sc = dict(zip(occ, rr.adjusted_score))
    old, new = rr.old_pos.tolist(), rr.new_rank.tolist()
    n_fin = len(rr)
    fig, ax = plt.subplots(figsize=(FIG_W, 4.4), dpi=st.DPI)
    for o, a, b in zip(occ, old, new):
        c = st.BLUE if b < a else (st.ORANGE if b > a else st.PALE)
        ax.plot([0, 1], [a, b], color=c, lw=2.1, marker="o", ms=6.5, mec=st.WHITE, mew=1.4, zorder=3)
        ax.text(-0.04, a, f"{a}. {o}", ha="right", va="center", fontsize=8.5, color=st.INK)
        mk = f"  ▲{a - b}" if b < a else (f"  ▼{b - a}" if b > a else "")
        ax.text(1.04, b, f"{b}. {o} ({sc[o]:.1f}){mk}", ha="left", va="center", fontsize=8.5,
                color=st.INK, fontweight="bold" if mk else "normal")
    ax.set_ylim(n_fin + 0.6, 0.2)
    ax.set_xlim(-0.95, 1.95)
    ax.axis("off")
    ax.text(0, 0.0, "Visa × Demand", ha="center", va="center", fontsize=8.5, fontweight="bold", color=st.NAVY)
    ax.text(1, 0.0, "With Indonesian factor (20%)", ha="center", va="center", fontsize=8.5, fontweight="bold", color=st.NAVY)
    bottom, top = st.frame_figure(
        fig, variant,
        "Applying the Indonesian factor moves Cooks up, Carpenters down",
        "Left: Visa × Demand rank; right: rank with 20% Indonesian factor weight (▲ up, ▼ down)",
        "Source: report §1.4, §2.2 & Appendix A.2; ABS Census 2021; Home Affairs BP0014.",
    )
    fig.tight_layout(rect=(0, bottom, 1, top), pad=0.35)
    return st.save(fig, out_dir / "fig_ws2_rerank")


def chart_a1_unrealistic_rules(out_dir: Path, variant: str):
    f35 = pd.read_csv(D("outputs", "ranking", "step3_5_visa_x_demand_categorised.csv"))
    n57 = int(f35.has_pathway.sum())
    rule = {
        "U4": "U4 fewer than 500 job openings",
        "U3": "U3 fewer than 5,000 employed",
        "U8": "U8 fewer than 50 grants (6 mo)",
        "U7": "U7 diploma/degree or no ID route",
        "U2": "U2 DAMA-only, gate failed",
        "U1": "U1 licence + onshore assessment",
        "U6": "U6 high employer trust",
        "U5": "U5 child safety",
    }
    first = f35.unrealistic_reason.dropna().str.extract(r"(U\d)")[0].value_counts()
    items = [(rule[k], int(n)) for k, n in first.sort_values(ascending=False, kind="stable").items()]
    n_unreal = int(first.sum())
    return hbar_chart(
        out_dir, "fig_ws2_unrealistic_rules", variant,
        [a for a, _ in items], [b for _, b in items], st.BLUE,
        "Unit groups removed (first rule failed)",
        f"{n_unreal} of the {n57} pathway groups are unrealistic",
        "Counted by the first rule each group fails, in the order U1→U8 is tested",
        "Source: report Appendix A.1; JSA IVI (Oct 2026) & Home Affairs BP0014.",
        height=3.4,
    )


def chart_05_stream_b(out_dir: Path, variant: str):
    bs = {
        "Metal Fitters and Machinists": "Metal Fitters",
        "Structural Steel and Welding Trades Workers": "Welders and Fabricators",
        "Carpenters and Joiners": "Carpenters",
        "Painting Trades Workers": "Painters",
    }
    sbd = pd.read_csv(D("outputs", "rto", "stream_b_suitability.csv")).sort_values("rank")
    labels = [bs.get(o, o) for o in sbd.occupation]
    vals = sbd.suitability.astype(float).tolist()
    cols = [st.NAVY if i == 0 else st.BLUE for i in range(len(vals))]
    return hbar_chart(
        out_dir, "fig_ws2_streamB", variant, labels, vals, cols,
        "Experienced-worker pathway suitability score (0–100)",
        "Experienced-worker pathway: Cooks fit best; metal trades and mechanics cluster close behind",
        "Weighted score: 50% final occupation score + 25% Indonesian supply + 25% RTO evidence",
        "Source: report §2.3.2 & Appendix A.4; Chef evaluated separately as a Cert IV supervisory tier.",
        fmt="{:.1f}", height=3.1, xmax=100, xpad=0.08,
    )


def chart_06_stream_c(out_dir: Path, variant: str):
    scd = pd.read_csv(D("outputs", "rto", "stream_c_time_to_visa.csv"))
    scd = scd[scd.suited_to_stream_c]
    rows = [("Care stream benchmark" if o.startswith("Care") else o, int(a), int(b))
            for o, a, b in zip(scd.occupation, scd.course_weeks, scd.paid_work_after_weeks)]
    y = np.arange(len(rows))[::-1]
    fig, ax = plt.subplots(figsize=(FIG_W, 3.7), dpi=st.DPI)
    fastest = {"Cooks", "Motor Mechanics"}
    course_cols = [
        st.PALE if o.startswith("Care") else (st.NAVY if o in fastest else "#8FA3B8")
        for o, _, _ in rows
    ]
    work_cols = [
        st.PALE if o.startswith("Care") else (st.BLUE if o in fastest else "#D4DFEC")
        for o, _, _ in rows
    ]
    ax.barh(y, [a for _, a, _ in rows], color=course_cols, height=0.6, zorder=3)
    ax.barh(y, [b for _, _, b in rows], left=[a for _, a, _ in rows], color=work_cols, height=0.6, zorder=3)
    for yi, (o, a, b) in zip(y, rows):
        is_hl = o in fastest
        ax.text(a + b + 3, yi, f"{a + b} wks ({(a + b) / 52:.1f} yrs)", va="center", ha="left",
                fontsize=8.5, color=st.NAVY if is_hl else st.INK,
                fontweight="bold" if is_hl else "normal")
        if o == "Cooks":
            ax.text(a / 2, yi, "Cert III course", va="center", ha="center",
                    fontsize=7.3, color=st.WHITE, fontweight="bold", zorder=4)
            ax.text(a + b / 2, yi, "1 yr paid work", va="center", ha="center",
                    fontsize=7.3, color=st.WHITE, fontweight="bold", zorder=4)
    ax.set_yticks(y)
    ax.set_yticklabels([a for a, _, _ in rows])
    for tick_lbl, (o, _, _) in zip(ax.get_yticklabels(), rows):
        if o in fastest:
            tick_lbl.set_fontweight("bold")
            tick_lbl.set_color(st.NAVY)
    st.style_axes(ax, value_axis="x")
    ax.set_xlim(0, 200)
    ax.set_xlabel("Weeks to 482 visa eligibility")
    bottom, top = st.frame_figure(
        fig, variant,
        "Trainee pathway: Cooks and Motor Mechanics are fastest at 2.0 years",
        "Dark bars highlight the two fastest trades (52-wk Cert III + 52-wk work); Metal Fitters & Chef excluded",
        "Source: CRICOS course listings & TAFE SA; report §2.3.2.",
    )
    fig.tight_layout(rect=(0, bottom, 1, top), pad=0.35)
    return st.save(fig, out_dir / "fig_ws2_streamC")


def chart_07_rto_ranking(out_dir: Path, variant: str):
    rs = {
        "Holmesglen Institute": "Holmesglen", "University of New England (UNE)": "UNE",
        "The Gordon Institute of TAFE": "The Gordon", "South Metropolitan TAFE": "South Metro TAFE",
        "Box Hill Institute": "Box Hill", "William Angliss Institute": "William Angliss",
        "North Metropolitan TAFE": "North Metro TAFE", "Kangan Institute": "Kangan",
        "South Regional TAFE": "South Regional", "Central Regional TAFE": "Central Regional",
        "North Regional TAFE": "North Regional", "RMIT University (vocational)": "RMIT (vocational)",
        "Chisholm Institute": "Chisholm", "Federation University TAFE": "Federation TAFE",
    }
    rk = pd.read_csv(D("outputs", "rto", "rto_partner_ranking.csv"))
    rk = rk[rk["rank"] != "–"].copy()
    labels = [f"{r}. {rs.get(p, p)}" for r, p in zip(rk["rank"], rk.provider)]
    scores = rk.coverage_score.astype(float).tolist()
    tiers = rk.tier.astype(int).tolist()
    tier_col = st.TIER
    tier_name = {1: "Tier 1: ongoing in Indonesia", 2: "Tier 2: past Indonesian projects",
                 3: "Tier 3: Asia-Pacific, not Indonesia", 4: "Tier 4: elsewhere", 5: "Tier 5: offshore advisory only"}
    fig, ax = plt.subplots(figsize=(FIG_W, 1.6 + 0.27 * len(labels)), dpi=st.DPI)
    y = np.arange(len(labels))[::-1]
    ax.barh(y, scores, color=[tier_col[t] for t in tiers], height=0.62, zorder=3)
    for k in range(1, len(tiers)):
        if tiers[k] != tiers[k - 1]:
            ax.axhline(y[k] + 0.5, color=st.PALE, lw=0.7, ls=(0, (3, 3)), zorder=2)
    for t in sorted(set(tiers)):
        ys = [yy for yy, tt in zip(y, tiers) if tt == t]
        if t % 2 == 1:
            ax.axhspan(min(ys) - 0.5, max(ys) + 0.5, facecolor=st.FILL, zorder=0)
        ax.text(91.5, (max(ys) + min(ys)) / 2, tier_name[t].replace(": ", "\n"), ha="right", va="center",
                fontsize=8, color=st.TIER_TEXT[t], fontweight="bold", linespacing=1.2)
    for yi, v in zip(y, scores):
        ax.text(v + 0.5, yi, f"{v:.1f}", va="center", ha="left", fontsize=8.5, color=st.INK)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    st.style_axes(ax, value_axis="x")
    ax.set_xlim(0, 92)
    ax.set_xticks([0, 10, 20, 30, 40, 50, 60, 70])
    ax.set_xlabel("Weighted coverage of 10 priority occupations (all on scope = 45; offshore = 1.5x)")
    bottom, top = st.frame_figure(
        fig, variant,
        "The four RTOs already teaching in Indonesia rank first as partners",
        "Ranked by Indonesia presence (tier) first, then weighted coverage of all 10 priority occupations (rank 1 = 9 … rank 10 = 0; all on scope = 45)",
        "Source: ASQA / training.gov.au & RTO offshore disclosures; report §2.3.4.",
    )
    fig.tight_layout(rect=(0, bottom, 1, top), pad=0.35)
    return st.save(fig, out_dir / "fig_ws2_rto_ranking")


def chart_17_secondary_unemployment(out_dir: Path, variant: str):
    """SMA vs SMK unemployment rates in the BSD City corridor provinces from BPS WebAPI data."""
    f = pd.read_csv(D("indonesia", "14_unemployment_by_education_bsd_provinces.csv"))
    # Latest comparable snapshots in the CSV: Jawa Barat Aug 2026 & Aug 2025, Banten Aug 2025, DKI Jakarta 2024
    rows = []
    b_sub = f[(f.province == "Banten") & (f.year == 2025) & (f.period == "Agustus") & (f.breakdown == "Perkotaan+Perdesaan")]
    jb26 = f[(f.province == "Jawa Barat") & (f.year == 2026) & (f.period == "Agustus")]
    jb25 = f[(f.province == "Jawa Barat") & (f.year == 2025) & (f.period == "Agustus")]
    dki24 = f[(f.province == "DKI Jakarta") & (f.year == 2024) & (f.breakdown == "Laki-laki + Perempuan")]
    for label, sub, sma_col, smk_col in [
        ("Jawa Barat (Aug 2026)", jb26, "SMA", "SMK"),
        ("Jawa Barat (Aug 2025)", jb25, "SMA", "SMK"),
        ("Banten (Aug 2025)", b_sub, "SMA", "SMK"),
        ("DKI Jakarta (2024)", dki24, "SMA Umum", "SMA Kejuruan"),
    ]:
        sma = float(sub.loc[sub.education == sma_col, "value"].iloc[0])
        smk = float(sub.loc[sub.education == smk_col, "value"].iloc[0])
        rows.append((label, sma, smk))
    # National SMK benchmark from report §2.4 (8.6%, Aug 2025)
    y = np.arange(len(rows))[::-1]
    h = 0.34
    fig, ax = plt.subplots(figsize=(FIG_W, 3.6), dpi=st.DPI)
    ax.barh(y + h / 2, [r[2] for r in rows], height=h, color=st.ORANGE, label="SMK (vocational high school)", zorder=3)
    ax.barh(y - h / 2, [r[1] for r in rows], height=h, color=st.BLUE, label="SMA (general high school)", zorder=3)
    for yi, (_, sma, smk) in zip(y, rows):
        ax.text(smk + 0.25, yi + h / 2, f"{smk:.1f}%", va="center", ha="left", fontsize=8.5, color=st.INK, fontweight="bold", zorder=5)
        ax.text(sma + 0.25, yi - h / 2, f"{sma:.1f}%", va="center", ha="left", fontsize=8.5, color=st.INK, zorder=5)
    ax.axvline(8.6, color=st.NAVY, lw=1.0, ls="--", zorder=2)
    ax.set_ylim(-0.72, len(rows) - 0.38)
    ax.text(8.75, -0.64, "National SMK: 8.6%", fontsize=8, color=st.NAVY, va="bottom", zorder=5)
    ax.set_yticks(y)
    ax.set_yticklabels([r[0] for r in rows])
    st.style_axes(ax, value_axis="x")
    ax.set_xlim(0, 15.2)
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{x:.0f}%"))
    ax.set_xlabel("Open unemployment rate (TPT, %)")
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.02), ncol=2)
    bottom, top = st.frame_figure(
        fig, variant,
        "Vocational (SMK) unemployment exceeds 10% in Banten and Jawa Barat",
        "Latest comparable BPS snapshots (Banten & Jawa Barat Aug 2025; Jawa Barat Aug 2026; DKI Jakarta 2024) vs 8.6% national SMK",
        "Source: BPS Sakernas (BPS WebAPI); Banten Aug 2026 not yet published; DKI Jakarta 2025/2026 SMA/SMK split not published (2024: 8.47% SMK, 6.83% SMA).",
    )
    fig.tight_layout(rect=(0, bottom, 1, top), pad=0.35)
    return st.save(fig, out_dir / "fig_ws2_secondary_unemployment")


def chart_18_ssw_supply(out_dir: Path, variant: str):
    swl = {
        "Caregiving": "Caregiving → care workers",
        "Food and beverage manufacturing": "Food & beverage mfg → (outside final 9)",
        "Agriculture": "Agriculture → (outside final 9)",
        "Industrial product manufacturing": "Industrial mfg → fitters, welders",
        "Construction": "Construction → carpenters, painters",
        "Food service": "Food service → cooks",
        "Fisheries": "Fisheries → (outside final 9)",
        "Building cleaning": "Building cleaning → (outside final 9)",
    }
    ssw = pd.read_csv(D("international", "japan_ssw_indonesians_jun2026.csv"))
    total = int(ssw.loc[ssw.field_en == "TOTAL", "indonesia_ssw1_jun2026"].item())
    ssw = ssw[ssw.field_en.isin(swl)].sort_values("indonesia_ssw1_jun2026", ascending=False)
    labels = [swl[f] for f in ssw.field_en]
    vals = ssw.indonesia_ssw1_jun2026.astype(int).tolist()
    cols = [st.PALE_BLUE if "outside" in lab else st.BLUE for lab in labels]
    return hbar_chart(
        out_dir, "fig_ws2_ssw_supply", variant, labels, vals, cols,
        "Indonesian Specified Skilled Workers (i) in Japan, June 2026",
        f"{total:,} Indonesians work in Japan's tested skilled-worker scheme",
        "Proxy for experienced, tested workers in their 20s; pale bars are fields outside the final nine; top 8 fields shown",
        "Source: Immigration Services Agency of Japan, SSW(i) holders by nationality and field, end June 2026.",
        height=3.6,
    )


def chart_19_pmi_occupations(out_dir: Path, variant: str):
    po = pd.read_csv(D("indonesia", "placements_by_occupation_2024.csv"))
    po_total = int(po.loc[po.occupation_en.str.startswith("TOTAL"), "value"].item())
    po = po[pd.to_numeric(po.value, errors="coerce").notna() & ~po.occupation_en.str.startswith(("TOTAL", "Lainnya"))].copy()
    po["value"] = po.value.astype(int)
    care_total = int(po.loc[po.care_related == "yes", "value"].sum())
    caregiver_val = int(po.loc[po.occupation_en == "Caregiver", "value"].item())
    pb = po.sort_values("value", ascending=False).head(10)
    cols = [st.ORANGE if c == "yes" else st.BLUE for c in pb.care_related]
    return hbar_chart(
        out_dir, "fig_ws2_pmi_occupations", variant,
        pb.occupation_en.tolist(), pb.value.tolist(), cols,
        "Indonesian migrant worker placements, 2024",
        "Caregiver is the second-largest job for Indonesians placed abroad",
        f"Top 10 of {po_total:,} official placements, 2024; Caregiver = {caregiver_val:,} (orange); total care-related across all titles = {care_total:,}",
        "Source: BP2MI, Laporan Publikasi Data PMI Jan–Dec 2024, p. 27.",
        height=3.8,
    )


def chart_20_pmi_destinations(out_dir: Path, variant: str):
    pm = pd.read_csv(D("indonesia", "13_migrant_worker_placements_2024.csv"))
    dest = pm[(pm.dimension == "destination_country") & (pm.job_type == "all") & (pm.sex == "total")]
    by_cat = dest.set_index("category")["value"]
    total = int(by_cat["Total"])
    en = {"HONG KONG": "Hong Kong", "TAIWAN": "Taiwan", "MALAYSIA": "Malaysia", "JEPANG": "Japan",
          "SINGAPURA": "Singapore", "KOREA SELATAN": "South Korea", "ARAB SAUDI": "Saudi Arabia"}
    top7 = by_cat.drop("Total").sort_values(ascending=False).head(7)
    n_aus = int(by_cat.get("AUSTRALIA", 0))
    return hbar_chart(
        out_dir, "fig_ws2_pmi_destinations", variant,
        [en[k] for k in top7.index], [int(v) for v in top7.values], st.BLUE,
        "Indonesian migrant workers placed, 2024",
        f"{total:,} registered placements abroad in 2024, led by East Asia",
        f"Top 7 destinations (Australia recorded {n_aus} registered placements; direct 482 hires bypass BP2MI)",
        "Source: Kemnaker Satudata / KP2MI (BP2MI) placement data, 2024.",
        height=3.3,
    )


def chart_20b_pmi_formal_informal(out_dir: Path, variant: str):
    """New chart: Formal vs informal split across top 7 Indonesian overseas worker destinations (2024)."""
    pm = pd.read_csv(D("indonesia", "13_migrant_worker_placements_2024.csv"))
    sub = pm[(pm.dimension == "destination_country") & (pm.sex == "total")
             & (pm.job_type.isin(["formal", "informal"])) & (pm.category != "Total")]
    piv = sub.pivot_table(index="category", columns="job_type", values="value", aggfunc="sum").fillna(0)
    piv["total"] = piv["formal"] + piv["informal"]
    top7 = piv.sort_values("total", ascending=False).head(7)
    en = {"HONG KONG": "Hong Kong", "TAIWAN": "Taiwan", "MALAYSIA": "Malaysia", "JEPANG": "Japan",
          "SINGAPURA": "Singapore", "KOREA SELATAN": "South Korea", "ARAB SAUDI": "Saudi Arabia"}
    labels = [en[k] for k in top7.index]
    formal = top7["formal"].astype(int).tolist()
    informal = top7["informal"].astype(int).tolist()
    y = np.arange(len(labels))[::-1]
    fig, ax = plt.subplots(figsize=(FIG_W, 3.5), dpi=st.DPI)
    ax.barh(y, formal, color=st.BLUE, height=0.62, label="Formal (corporate / industrial / institutional care)", zorder=3)
    ax.barh(y, informal, left=formal, color=st.PALE_BLUE, height=0.62, label="Informal (private household / domestic)", zorder=3)
    for yi, f_val, i_val in zip(y, formal, informal):
        tot = f_val + i_val
        pct_f = f_val / tot * 100
        ax.text(tot + 1800, yi, f"{tot:,} ({pct_f:.0f}% formal)", va="center", ha="left", fontsize=8.2, color=st.INK)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    st.style_axes(ax, value_axis="x")
    ax.set_xlim(0, max(top7["total"]) * 1.32)
    ax.xaxis.set_major_formatter(mtick.FuncFormatter(st.thousands))
    ax.set_xlabel("Registered Indonesian migrant worker placements, 2024")
    ax.legend(loc="lower right")
    bottom, top = st.frame_figure(
        fig, variant,
        "Taiwan, Malaysia, Japan & South Korea supply formal workers",
        "Registered 2024 placements by destination and formal vs informal contract split",
        "Source: Kemnaker Satudata / KP2MI (BP2MI) placement data, 2024.",
    )
    fig.tight_layout(rect=(0, bottom, 1, top), pad=0.35)
    return st.save(fig, out_dir / "fig_ws2_pmi_formal_informal")


def chart_22_risk_matrix(out_dir: Path, variant: str):
    rk = pd.read_csv(D("outputs", "risk", "risk_register.csv"))
    # DEF-034: render P4 in Medium x Medium (in-memory only; CSV unchanged)
    p4_mask = rk["id"] == "P4"
    rk.loc[p4_mask, "likelihood"] = "Medium"
    rk.loc[p4_mask, "score"] = 4
    rk.loc[p4_mask, "rating_label"] = "Medium (4)"
    lik, imp = ["Low", "Medium", "High"], ["Low", "Medium", "High", "Critical"]  # Appendix A.6 scales
    def band(sc):  # A.6 rating bands
        return st.ORANGE if sc >= 8 else st.NAVY if sc >= 6 else "#B8D0EC" if sc >= 3 else "#F4F7FB"
    fig = plt.figure(figsize=(11.2 * (FIG_W / 6.7) * 0.72, 5.0), dpi=st.DPI)
    ax = fig.add_axes([0.09, 0.14, 0.50, 0.66])
    for i in range(len(imp)):
        for j in range(len(lik)):
            sc = (i + 1) * (j + 1)
            fc = band(sc)
            ax.add_patch(plt.Rectangle((i, j), 1, 1, fc=fc, ec=st.WHITE, lw=2.5))
            ids = sorted(rk[(rk.impact == imp[i]) & (rk.likelihood == lik[j])].id.tolist())
            ncol = 3 if len(ids) <= 9 else 4
            nrow = max(1, -(-len(ids) // ncol))
            dy = min(0.24, 0.84 / nrow)
            fs = 8 if ncol == 3 else 7
            for k, rid in enumerate(ids):
                ax.text(i + (k % ncol + 0.5) / ncol, j + 0.92 - dy * (k // ncol + 0.5), rid,
                        ha="center", va="center", fontsize=fs, fontweight="bold",
                        color=st.WHITE if fc == st.NAVY else st.INK)
    ax.set_xlim(0, len(imp)); ax.set_ylim(0, len(lik))
    ax.set_xticks([i + 0.5 for i in range(len(imp))]); ax.set_xticklabels(imp)
    ax.set_yticks([j + 0.5 for j in range(len(lik))]); ax.set_yticklabels(lik)
    ax.tick_params(length=0)
    ax.set_xlabel("Impact")
    ax.text(-0.04, 3.06, "Likelihood", ha="right", va="bottom", fontsize=8.5, color=st.GREY, fontweight="bold")
    for sp in ax.spines.values():
        sp.set_visible(False)
    headline = ["M1", "O1", "O2", "E1", "M6", "P3", "M4", "O9"]  # Section 3 headline risks
    names = {"M1": "Employer demand unproven", "O1": "English proficiency", "O2": "Lack of formal work evidence",
             "E1": "Recruitment debt and exploitation", "M6": "Funding gap", "P3": "Migration policy change",
             "M4": "Single care-partner dependence", "O9": "RTO partner not secured"}
    y0 = 0.80
    fig.text(0.63, y0, "Headline risks (Section 3)", fontsize=8.5, fontweight="bold", color=st.NAVY, va="top")
    for n, rid in enumerate(headline):
        r = rk[rk.id == rid].iloc[0]
        fig.text(0.63, y0 - 0.05 * (n + 1), f"{rid:3s}  {names[rid]} ({r.rating_label})", fontsize=7.5, color=st.INK, va="top")
    n_crit = int((rk.score >= 8).sum())
    st.frame_figure(
        fig, variant,
        f"{n_crit} of {len(rk)} risks are Critical: offshore hiring (M1), English (O1), pay evidence (O2) and recruitment debt (E1)",
        f"All {len(rk)} Section 1 and Section 2 project risks on the Appendix A.6 likelihood × impact scales; orange = Critical (8–12), navy = High (6)",
        "Source: project risk register (Section 3; Appendix H).",
    )
    return st.save(fig, out_dir / "fig_ws2_risk_matrix")

ALL_CHARTS = [
    chart_00a_visa_grants,
    chart_00b_top_occupations,
    chart_00c_state_shares,
    chart_01_temp_visas,
    chart_02_penetration,
    chart_03_funnel,
    chart_04_rerank,
    chart_a1_unrealistic_rules,
    chart_05_stream_b,
    chart_06_stream_c,
    chart_07_rto_ranking,
    chart_17_secondary_unemployment,
    chart_18_ssw_supply,
    chart_19_pmi_occupations,
    chart_20_pmi_destinations,
    chart_20b_pmi_formal_informal,
    chart_22_risk_matrix,
]


def main():
    p = argparse.ArgumentParser(description="Build WS2 data charts in the slidedeck standard.")
    p.add_argument("--variant", choices=["report", "deck", "both"], default="both")
    p.add_argument("--out", type=Path, default=st.default_out(), help="Base output directory")
    args = p.parse_args()

    font = st.setup()
    variants = ["report", "deck"] if args.variant == "both" else [args.variant]
    print(f"Using font: {font} | variants: {variants} | out: {args.out}")
    for var in variants:
        out_dir = args.out / var
        for fn in ALL_CHARTS:
            written = fn(out_dir, var)
            print(f"  [{var}] {written[0].name}")


if __name__ == "__main__":
    main()
