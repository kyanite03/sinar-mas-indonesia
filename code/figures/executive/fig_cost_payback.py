"""Generate figures/executive/fig_cost_payback.png: Published-fee AU cost + Indonesian delivery layer."""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.patches as mpatches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

# Critical: prevent A$...A$ from being parsed as LaTeX math
plt.rcParams["text.parse_math"] = False

# Palette
NAVY = "#1B365D"
ORANGE = "#E06A2B"
LIGHT_ORANGE = "#FDBA74"
BLUE = "#257DE0"
PALE_BLUE = "#DBEAFE"
TEAL = "#0F766E"
INK = "#191919"
GREY = "#666666"
RULE = "#E6E6E6"
BORDER = "#D9D9D9"
STRIPE = "#F8FAFC"
WHITE = "#FFFFFF"


def resolve_font() -> str:
    installed = {f.name for f in fm.fontManager.ttflist}
    for fam in ["Arial", "Liberation Sans", "Arimo", "Helvetica", "DejaVu Sans"]:
        if fam in installed:
            return fam
    return "DejaVu Sans"


FONT = resolve_font()


def setup_rc() -> None:
    plt.rcdefaults()
    plt.rcParams.update({
        "text.parse_math": False,
        "font.family": FONT,
        "font.size": 9,
        "text.color": INK,
        "axes.facecolor": WHITE,
        "figure.facecolor": WHITE,
        "savefig.facecolor": WHITE,
        "savefig.dpi": 300,
    })


def main() -> None:
    setup_rc()
    root = Path(__file__).resolve().parents[3]
    out_path = root / "figures" / "executive", "fig_cost_payback.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    # Data in A$ thousands (rows ordered top to bottom in plot: Care, Welder, Cook)
    rows = [
        "Care\n(CHC33021)",
        "Welder (RPL)\n(MEM31925)",
        "Cook\n(SIT30821)",
    ]
    # Reverse for matplotlib y=0 (bottom) to y=2 (top)
    y_pos = np.array([2.0, 1.0, 0.0])

    gov_charges = np.array([10.345, 10.345, 10.345])  # midpoint of A$9.145k - A$11.545k
    skills_ielts = np.array([0.920, 0.350, 0.350])     # Care A$895-945; Welder/Cook A$350
    cert_rpl = np.array([6.300, 14.800, 21.232])       # TAFE QLD, CQU 31u RPL, SM TAFE
    indo_layer = np.array([3.689, 3.689, 3.689])       # Fuji Academy Rp 45M @ 12,200

    skills_notes = [
        "A$895–945 (ANMAC/CWA + IELTS)",
        "A$350 (IELTS; A$0 TRA)",
        "A$350 (IELTS; A$0 TRA)",
    ]
    cert_labels = [
        "A$6.3k\n(TAFE QLD)",
        "A$14.8k (CQU 31-unit RPL)",
        "A$21.2k (SM TAFE tuition + res.)",
    ]
    badges = [
        ("Published-Fee Cost: A$16.3k–18.8k", "~A$4.1k–4.7k/yr over 4-yr 482 (Award ~A$71.8k)"),
        ("Published-Fee Cost: A$24.2k–26.7k", "~A$6.1k–6.7k/yr over 4-yr 482 (CSIT A$79.4k)"),
        ("Published-Fee Cost: A$30.7k–33.1k", "~A$7.7k–8.3k/yr over 4-yr 482 (CSIT A$79.4k)"),
    ]

    fig = plt.figure(figsize=(12.4, 5.5), dpi=300)
    # Main axes positioned precisely in figure coords to leave room for header, legend, note box, source
    ax = fig.add_axes([0.115, 0.245, 0.858, 0.535])

    # Header
    fig.text(
        0.025, 0.960,
        "Published-fee cost runs A$16.3k–33.1k per hire—before Indonesian delivery costs",
        fontsize=12.8, fontweight="bold", color=NAVY, ha="left", va="top", parse_math=False,
    )
    fig.text(
        0.025, 0.908,
        "Per-worker documented cost layers (4-year Subclass 482 incl. visa charge) plus benchmarked Indonesian delivery layer",
        fontsize=9.2, color=GREY, ha="left", va="top", parse_math=False,
    )
    # Top horizontal separator rule
    fig.add_artist(plt.Line2D([0.025, 0.975], [0.872, 0.872], transform=fig.transFigure, color=RULE, lw=0.9))

    # Top Legend (centered/left-aligned cleanly above axes)
    legend_handles = [
        mpatches.Patch(facecolor=NAVY, edgecolor="none", label="AU 4-yr 482 Gov Charges (A$9.1k–11.5k)"),
        mpatches.Patch(facecolor=TEAL, edgecolor="none", label="Skills Assessment + IELTS"),
        mpatches.Patch(facecolor=BLUE, edgecolor="none", label="Published Cert III / RPL Benchmark"),
        mpatches.Patch(facecolor=LIGHT_ORANGE, edgecolor=ORANGE, hatch="///", linewidth=1.0,
                       label="Benchmarked Indonesian Delivery Layer (~A$3.7k)"),
    ]
    fig.legend(
        handles=legend_handles,
        loc="upper left",
        bbox_to_anchor=(0.025, 0.862),
        ncol=4,
        frameon=False,
        fontsize=8.2,
        handlelength=1.5,
        handleheight=1.0,
        columnspacing=1.5,
    )

    bar_h = 0.44
    ax.set_xlim(0, 62.5)
    ax.set_ylim(-0.55, 2.68)

    # Subtle row stripes
    for idx, y in enumerate(y_pos):
        if idx % 2 == 0:
            ax.axhspan(y - 0.45, y + 0.45, xmin=0, xmax=1, color=STRIPE, zorder=0)

    # Vertical gridlines only across the bar chart range (0..40)
    for gx in [0, 10, 20, 30, 40]:
        ax.plot([gx, gx], [-0.48, 2.52], color=RULE, lw=0.7, zorder=1)

    # Stacked horizontal bars
    left1 = np.zeros(3)
    left2 = left1 + gov_charges
    left3 = left2 + skills_ielts
    left4 = left3 + cert_rpl

    ax.barh(y_pos, gov_charges, height=bar_h, left=left1, color=NAVY, edgecolor=WHITE, linewidth=0.6, zorder=3)
    ax.barh(y_pos, skills_ielts, height=bar_h, left=left2, color=TEAL, edgecolor=WHITE, linewidth=0.5, zorder=3)
    ax.barh(y_pos, cert_rpl, height=bar_h, left=left3, color=BLUE, edgecolor=WHITE, linewidth=0.6, zorder=3)
    ax.barh(y_pos, indo_layer, height=bar_h, left=left4, color=LIGHT_ORANGE, edgecolor=ORANGE,
            hatch="///", linewidth=1.1, zorder=3)

    # Dashed vertical marker at the end of AU Floor (left4) to separate AU floor from Indonesian delivery layer
    for idx, y in enumerate(y_pos):
        ax.plot([left4[idx], left4[idx]], [y - bar_h / 2 - 0.04, y + bar_h / 2 + 0.04],
                color=INK, lw=1.0, ls="-", zorder=4)

    # Bar labels
    for idx, y in enumerate(y_pos):
        # 1. Gov charges inside Navy bar
        ax.text(gov_charges[idx] / 2, y, "A$9.1k–11.5k", color=WHITE, fontsize=8.3,
                fontweight="bold", ha="center", va="center", zorder=5, parse_math=False)

        # 2. Skills + IELTS mini-callout above sliver with pointer
        sliver_mid = left2[idx] + skills_ielts[idx] / 2
        tick_top = y + bar_h / 2 + 0.14
        ax.plot([sliver_mid, sliver_mid], [y + bar_h / 2 + 0.01, tick_top],
                color=TEAL, lw=1.0, zorder=5)
        ax.scatter([sliver_mid], [y + bar_h / 2 + 0.01], s=10, color=TEAL, zorder=6)
        ax.text(sliver_mid, tick_top + 0.03, skills_notes[idx],
                color=TEAL, fontsize=7.8, fontweight="bold", ha="center", va="bottom",
                bbox=dict(boxstyle="round,pad=0.18", facecolor=WHITE, edgecolor=TEAL, linewidth=0.6),
                zorder=6, parse_math=False)

        # 3. Cert III / RPL inside Mid Blue bar
        ax.text(left3[idx] + cert_rpl[idx] / 2, y, cert_labels[idx],
                color=WHITE, fontsize=8.0, fontweight="bold", ha="center", va="center",
                linespacing=1.15, zorder=5, parse_math=False)

        # 4. Indonesian Delivery Layer label cleanly to the right of hatched bar
        bar_end = left4[idx] + indo_layer[idx]
        ax.text(bar_end + 0.55, y, "~A$3.7k\n(Fuji Rp 45M)",
                color=ORANGE, fontsize=7.8, fontweight="bold", ha="left", va="center",
                linespacing=1.15, zorder=5, parse_math=False)

        # 5. Right-hand AU Floor callout badge (x = 42.5 .. 62.0)
        badge_x = 42.8
        badge_w = 19.3
        badge_h = 0.56
        badge_box = mpatches.FancyBboxPatch(
            (badge_x, y - badge_h / 2), badge_w, badge_h,
            boxstyle="round,pad=0.04,rounding_size=0.08",
            facecolor=PALE_BLUE, edgecolor=NAVY, linewidth=0.85, zorder=4,
        )
        ax.add_patch(badge_box)
        title_txt, sub_txt = badges[idx]
        ax.text(badge_x + 0.65, y + 0.095, title_txt,
                color=NAVY, fontsize=8.7, fontweight="bold", ha="left", va="center",
                zorder=5, parse_math=False)
        ax.text(badge_x + 0.65, y - 0.115, sub_txt,
                color=INK, fontsize=7.4, ha="left", va="center",
                zorder=5, parse_math=False)

    # Column header for right-hand callout badges
    ax.text(42.8, 2.52, "PUBLISHED-FEE COST & 4-YR AMORTISATION",
            color=NAVY, fontsize=7.6, fontweight="bold", ha="left", va="bottom", parse_math=False)

    # Axes styling
    ax.set_yticks(y_pos)
    ax.set_yticklabels(rows, fontsize=9.0, fontweight="bold", color=INK)
    ax.tick_params(axis="y", length=0, pad=8)

    ax.set_xticks([0, 10, 20, 30, 40])
    ax.set_xticklabels([f"A${x:,.0f}k" if x > 0 else "A$0" for x in [0, 10, 20, 30, 40]],
                       fontsize=8.2, color=GREY)
    ax.tick_params(axis="x", length=3, color=BORDER, width=0.7, pad=3)

    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
    # Draw crisp bottom axis line only from 0 to 40
    ax.plot([0, 40], [-0.48, -0.48], color=BORDER, lw=0.9, zorder=2)
    ax.text(20, -0.84, "Cumulative documented cost per worker (A$ thousands)",
            color=GREY, fontsize=8.3, ha="center", va="top", parse_math=False)

    # Bottom indicative employer payback note box
    note_rect = mpatches.FancyBboxPatch(
        (0.025, 0.072), 0.950, 0.068,
        boxstyle="round,pad=0.004,rounding_size=0.006",
        transform=fig.transFigure,
        facecolor=STRIPE, edgecolor=BORDER, linewidth=0.75,
    )
    fig.add_artist(note_rect)
    fig.text(
        0.035, 0.106,
        "Indicative employer payback note: Base-case payback ~13–15 mo gross / ~16–19 mo retained on all-in landed cost (A$19.8k–49.2k, before any hub fee;\n"
        "within 48-mo 482 / 24-mo 186 TRT). Published-fee cost amortises to ~A$4.1k–8.3k/yr over 4 yrs; zero cost recovery from workers.",
        fontsize=7.7, color=INK, ha="left", va="center", linespacing=1.32, parse_math=False,
    )

    # Bottom rule & source line
    fig.add_artist(plt.Line2D([0.025, 0.975], [0.056, 0.056], transform=fig.transFigure, color=RULE, lw=0.7))
    fig.text(
        0.025, 0.025,
        "Source: Published RTO fees (TAFE QLD, CQU, SM TAFE); Home Affairs 4-yr 482 charges (from 1 Jul 2026; excl. one-off A$420 SBS); "
        "ANMAC/CWA/IELTS; Fuji Academy (Rp 45M @ Rp 12,200/A$1).",
        fontsize=7.3, color=GREY, ha="left", va="bottom", parse_math=False,
    )

    fig.savefig(out_path, dpi=300, metadata={"Software": None})
    plt.close(fig)
    print(f"Wrote {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
