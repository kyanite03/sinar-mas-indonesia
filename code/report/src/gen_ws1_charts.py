"""Generate Workstream 1 report figures in LLV house style (llv_style.py).

Produces:
  - figures/ws1/fig_ws1_industries.png (§1.3: size & projected growth of the four priority industries)
  - figures/ws1/fig_ws1_construction_state_growth.png (Appendix G Figure G.2)
  - figures/ws1/fig_ws1_hospitality_state_vacancies.png (Appendix G Figure G.3)

Run: .venv/bin/python code/report/src/gen_ws1_charts.py
"""
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SRC = Path(__file__).resolve().parent
ROOT = SRC.parents[2]
sys.path.insert(0, str(SRC))
import llv_style as st

OUT = ROOT / "figures" / "ws1"
OUT.mkdir(parents=True, exist_ok=True)


def fig_ws1_industries():
    industries = [
        "Healthcare &\naged care*",
        "Construction",
        "Manufacturing",
        "Hospitality",
    ]
    # Feb 2026 employment (thousands): Healthcare shown as blue-collar scope (639k of 2.2m total)
    emp_k = [639, 1370, 868, 967]
    growth_2030 = [9.9, 6.9, 4.9, 3.5]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.4), dpi=st.DPI, sharey=True)
    y = np.arange(len(industries))
    colors = [st.NAVY, st.BLUE, st.GREY, st.GREY]

    ax1.barh(y, emp_k, color=colors, height=0.58)
    ax1.set_yticks(y)
    ax1.set_yticklabels(industries, fontsize=8.5, color=st.INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 1750)
    ax1.set_title("Employment, Feb 2026 (thousands)", fontsize=8.8, fontweight="bold", color=st.NAVY, loc="left", pad=6)
    for i, v in enumerate(emp_k):
        lbl = f"{v:,}k (blue-collar)" if i == 0 else f"{v:,}k"
        ax1.text(v + 28, i, lbl, va="center", ha="left", fontsize=8, color=st.INK,
                 fontweight="bold" if i == 0 else "normal")
    for sp in ("top", "right", "bottom"):
        ax1.spines[sp].set_visible(False)
    ax1.xaxis.set_visible(False)
    ax1.tick_params(axis="y", length=0)

    ax2.barh(y, growth_2030, color=[st.ORANGE if i == 0 else st.BLUE if i == 1 else st.GREY for i in range(4)], height=0.58)
    ax2.set_xlim(0, 13.0)
    ax2.set_title("Projected growth to May 2030 (%)", fontsize=8.8, fontweight="bold", color=st.NAVY, loc="left", pad=6)
    for i, v in enumerate(growth_2030):
        ax2.text(v + 0.25, i, f"+{v:.1f}%", va="center", ha="left", fontsize=8, color=st.INK,
                 fontweight="bold" if i == 0 else "normal")
    for sp in ("top", "right", "bottom"):
        ax2.spines[sp].set_visible(False)
    ax2.xaxis.set_visible(False)
    ax2.tick_params(axis="y", length=0)

    st.frame_figure(
        fig, "report",
        "Healthcare leads projected growth (+9.9%); construction is the largest employer",
        "Four priority industries: Feb 2026 employment and JSA 5-year projected growth to May 2030",
        "*Healthcare bar shows blue-collar scope (639k of ~2.2m total industry employment). Source: JSA Labour Force Trending (Feb 2026) & Employment Projections (May 2025–May 2030).",
    )
    fig.subplots_adjust(left=0.20, right=0.96, top=0.73, bottom=0.14, wspace=0.18)
    st.save(fig, OUT / "fig_ws1_industries")


def fig_ws1_construction_state_growth():
    states = ["VIC", "NSW", "ACT", "QLD", "SA", "TAS", "WA", "NT"]
    growth = [15, 13, 12, 11, 10, 10, 6, 5]
    aus = 12

    fig, ax = plt.subplots(figsize=(6.8, 3.6), dpi=st.DPI)
    y = np.arange(len(states))
    colors = [st.NAVY if s in ("VIC", "NSW", "QLD") else st.BLUE if g >= 10 else st.GREY for s, g in zip(states, growth)]
    ax.barh(y, growth, color=colors, height=0.62)
    ax.axvline(aus, color=st.ORANGE, ls="--", lw=1.3)
    ax.text(aus + 0.25, len(states) - 0.55, f"Australia +{aus}%", fontsize=7.8, fontweight="bold", color=st.ORANGE, va="center")
    ax.set_yticks(y)
    ax.set_yticklabels(states, fontsize=8.5, color=st.INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 18)
    for i, v in enumerate(growth):
        if states[i] == "QLD":
            ax.text(v - 0.35, i, f"+{v}%", va="center", ha="right", fontsize=8.2, fontweight="bold", color=st.WHITE)
        else:
            ax.text(v + 0.3, i, f"+{v}%", va="center", ha="left", fontsize=8.2,
                    fontweight="bold" if states[i] in ("VIC", "NSW", "QLD") else "normal", color=st.INK)
    for sp in ("top", "right", "bottom"):
        ax.spines[sp].set_visible(False)
    ax.xaxis.set_visible(False)
    ax.tick_params(axis="y", length=0)

    st.frame_figure(
        fig, "report",
        "East-coast states lead construction growth to 2035; WA and NT trail",
        "Projected construction employment growth by state and territory, May 2025 to May 2035 (%)",
        "Source: JSA 2025 Employment Projections (Victoria University), Table 2. Dark navy = priority construction states (VIC, NSW, QLD).",
    )
    fig.subplots_adjust(left=0.11, right=0.95, top=0.77, bottom=0.13)
    st.save(fig, OUT / "fig_ws1_construction_state_growth")


def fig_ws1_hospitality_state_vacancies():
    # Ordered by vacancies (Table G.14, June quarter 2026)
    states = ["VIC", "QLD", "NSW", "WA", "SA", "TAS", "ACT", "NT"]
    vac = [9500, 8500, 7600, 4500, 1400, 1200, 800, 500]
    filled = [327300, 280100, 420900, 131200, 81700, 26100, 21500, 11700]
    intensity = [v / f * 100 for v, f in zip(vac, filled)]
    aus_int = 34000 / 1300500 * 100  # 2.61

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.8), dpi=st.DPI, sharey=True)
    y = np.arange(len(states))
    lead = {"VIC", "QLD", "WA"}

    ax1.barh(y, [v / 1000 for v in vac], color=[st.NAVY if s in lead else st.GREY for s in states], height=0.62)
    ax1.set_yticks(y)
    ax1.set_yticklabels(states, fontsize=8.5, color=st.INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 12.2)
    ax1.set_title("Vacancies (thousands)", fontsize=8.8, fontweight="bold", color=st.NAVY, loc="left", pad=6)
    for i, v in enumerate(vac):
        ax1.text(v / 1000 + 0.2, i, f"{v:,}", va="center", ha="left", fontsize=8,
                 fontweight="bold" if states[i] in lead else "normal", color=st.INK)
    for sp in ("top", "right", "bottom"):
        ax1.spines[sp].set_visible(False)
    ax1.xaxis.set_visible(False)
    ax1.tick_params(axis="y", length=0)

    ax2.barh(y, intensity, color=[st.ORANGE if s in ("TAS", "NT") else st.BLUE if s in lead else st.GREY for s in states], height=0.62)
    ax2.axvline(aus_int, color=st.NAVY, ls="--", lw=1.1)
    ax2.text(aus_int + 0.1, 2.0, f"AUS {aus_int:.1f}", fontsize=7.5, fontweight="bold", color=st.NAVY, va="center")
    ax2.set_xlim(0, 5.8)
    ax2.set_title("Vacancies per 100 filled jobs", fontsize=8.8, fontweight="bold", color=st.NAVY, loc="left", pad=6)
    for i, val in enumerate(intensity):
        ax2.text(val + 0.1, i, f"{val:.1f}", va="center", ha="left", fontsize=8, color=st.INK)
    for sp in ("top", "right", "bottom"):
        ax2.spines[sp].set_visible(False)
    ax2.xaxis.set_visible(False)
    ax2.tick_params(axis="y", length=0)

    st.frame_figure(
        fig, "report",
        "VIC, QLD and WA hold 66% of hospitality vacancies; TAS and NT have highest intensity",
        "Hospitality job vacancies and vacancy intensity by state, June quarter 2026 (Table G.14)",
        "Source: ABS Labour Account modelled state estimates, June quarter 2026; team calculation. Navy = priority hospitality states (VIC, QLD, WA).",
    )
    fig.subplots_adjust(left=0.09, right=0.96, top=0.73, bottom=0.13, wspace=0.16)
    st.save(fig, OUT / "fig_ws1_hospitality_state_vacancies")


def fig_ws1_indonesian_factor():
    # Exact ABS Census 2021 TableBuilder (6-digit OCCP x 4-digit BPLP) aggregated across all 55 blue-collar
    # unit groups (skill levels 2-5) in the 4 WS1 priority sectors (1.84M employed workers).
    # Baselines (all employed = 11,822,934):
    #   Indonesia = 52,465 (0.44%); SE & South Asia ex-Indonesia (17 nations) = 1,268,700 (10.73%);
    #   ANZ (Australia + New Zealand) = 8,277,702 (70.01%).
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
    y = np.arange(len(sectors))
    h = 0.25

    ax.barh(y - h, idn_factor, height=h, color=st.ORANGE, label="Indonesia-born")
    ax.barh(y, sesa_factor, height=h, color=st.NAVY, label="SE & South Asia ex-Indonesia (17 nations)")
    ax.barh(y + h, anz_factor, height=h, color="#7A94A8", label="ANZ (Australia & New Zealand)")
    ax.axvline(1.0, color=st.GREY, ls="--", lw=1.1, zorder=1)
    ax.text(1.0, -0.52, "All-Australia average = 1.0", fontsize=7.5, color=st.GREY, ha="center", va="bottom")

    lbl_bbox = dict(facecolor="white", edgecolor="none", pad=0.6, alpha=0.85)
    for i, (v_idn, v_s, v_a) in enumerate(zip(idn_factor, sesa_factor, anz_factor)):
        ax.text(v_idn + 0.06, i - h, f"{v_idn:.2f}×", va="center", ha="left", fontsize=7.8, fontweight="bold", color=st.ORANGE, bbox=lbl_bbox, zorder=3)
        ax.text(v_s + 0.06, i, f"{v_s:.2f}×", va="center", ha="left", fontsize=7.8, color=st.NAVY, bbox=lbl_bbox, zorder=3)
        ax.text(v_a + 0.06, i + h, f"{v_a:.2f}×", va="center", ha="left", fontsize=7.8, color="#4A6578", bbox=lbl_bbox, zorder=3)

    ax.set_yticks(y)
    ax.set_yticklabels(sectors, fontsize=8.4, color=st.INK)
    ax.set_ylim(len(sectors) - 0.45, -0.68)
    ax.set_xlim(0, 4.0)
    ax.set_xlabel("Representation factor (sector share ÷ all-employed share; 1.0 = national average)", fontsize=8.1, color=st.INK, labelpad=4)
    ax.legend(frameon=False, loc="lower right", fontsize=7.8)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.tick_params(axis="y", length=0)

    st.frame_figure(
        fig, "report",
        "Indonesians over-index in hospitality (3.4×) but trail regional peers in care and trades",
        "Workforce representation factor across all blue-collar occupations in the 4 priority sectors (1.0 = national average)",
        "Source: ABS Census 2021 TableBuilder (6-digit OCCP × 4-digit BPLP; 55 blue-collar unit groups across the 4 priority sectors, 1.84M workers; latest complete census).",
    )
    fig.subplots_adjust(left=0.22, right=0.95, top=0.74, bottom=0.21)
    st.save(fig, OUT / "fig_ws1_indonesian_factor")


if __name__ == "__main__":
    fig_ws1_industries()
    fig_ws1_construction_state_growth()
    fig_ws1_hospitality_state_vacancies()
    fig_ws1_indonesian_factor()
    print("Generated 4 WS1 figures in", OUT)
