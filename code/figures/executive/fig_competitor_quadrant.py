"""Generate figures/executive/fig_competitor_quadrant.png.

2x2 positioning bubble scatter comparing Indonesia against key aged-care / skilled
competitor corridors (India, Nepal, Philippines) on EF EPI 2026 English score vs.
primary temporary skilled grants (2024-25), with bubble area proportional to
Employer-Sponsored PRs (2024-25).
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

# Critical: prevent A$ or other $ tokens from being parsed as LaTeX math
plt.rcParams["text.parse_math"] = False

# Shared Executive Visual Standard palette
NAVY = "#1B365D"
ORANGE = "#E06A2B"
BLUE = "#257DE0"
PALE_BLUE = "#DBEAFE"
PALE_BLUE_ALT = "#BBD5F5"
INK = "#191919"
GREY = "#666666"
RULE = "#E6E6E6"
BORDER = "#D9D9D9"
STRIPE = "#F8FAFC"
WHITE = "#FFFFFF"

DPI = 300


def resolve_font() -> str:
    installed = {f.name for f in fm.fontManager.ttflist}
    for fam in ("Arial", "Liberation Sans", "DejaVu Sans"):
        if fam in installed:
            return fam
    return "DejaVu Sans"


def setup_style() -> str:
    font = resolve_font()
    plt.rcdefaults()
    plt.rcParams.update({
        "text.parse_math": False,
        "font.family": font,
        "font.size": 9,
        "text.color": INK,
        "axes.facecolor": WHITE,
        "axes.edgecolor": BORDER,
        "axes.labelcolor": INK,
        "axes.labelsize": 9.0,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
        "xtick.color": GREY,
        "ytick.color": GREY,
        "xtick.labelsize": 8.3,
        "ytick.labelsize": 8.3,
        "grid.color": RULE,
        "grid.linewidth": 0.65,
        "figure.facecolor": WHITE,
        "savefig.facecolor": WHITE,
        "savefig.dpi": DPI,
    })
    return font


def main() -> None:
    setup_style()

    repo_root = Path(__file__).resolve().parents[3]
    out_path = repo_root / "figures" / "executive", "fig_competitor_quadrant.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fig = plt.figure(figsize=(10.5, 5.9), dpi=DPI, facecolor=WHITE)

    left_margin = 0.042
    right_margin = 0.968

    # Header block
    fig.text(
        left_margin,
        0.958,
        "Indonesia trails rivals on English and volume\u2014but holds a unique TRA-exempt edge",
        ha="left",
        va="top",
        fontsize=12.8,
        fontweight="bold",
        color=NAVY,
        parse_math=False,
    )
    fig.text(
        left_margin,
        0.903,
        "EF EPI 2026 English score vs. primary temporary skilled grants (2024\u201325); bubble area = Employer-Sponsored PRs (2024\u201325)",
        ha="left",
        va="top",
        fontsize=9.1,
        color=GREY,
        parse_math=False,
    )

    # Thin horizontal separator rule below header
    fig.add_artist(
        plt.Line2D(
            [left_margin, right_margin],
            [0.858, 0.858],
            transform=fig.transFigure,
            color=RULE,
            linewidth=0.9,
        )
    )

    ax = fig.add_axes([0.105, 0.178, 0.855, 0.648])

    # Spine & grid styling
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(BORDER)
    ax.spines["left"].set_linewidth(0.8)
    ax.spines["bottom"].set_color(BORDER)
    ax.spines["bottom"].set_linewidth(0.8)
    ax.grid(True, color=RULE, linewidth=0.6)
    ax.tick_params(axis="both", length=3, color=BORDER, width=0.7, pad=4)

    # Axes ranges and formatting
    ax.set_xlim(445, 595)
    ax.set_ylim(-800, 15800)
    ax.set_xticks([450, 475, 500, 525, 550, 575])
    ax.set_yticks([0, 3000, 6000, 9000, 12000, 15000])
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _pos: f"{v:,.0f}"))

    ax.set_xlabel("EF EPI 2026 Score (out of 117 countries)", labelpad=7, fontsize=9.0, fontweight="bold", color=NAVY)
    ax.set_ylabel("Primary Temporary Skilled Grants, 2024\u201325", labelpad=8, fontsize=9.0, fontweight="bold", color=NAVY)

    # Subtle quadrant shading for top-right & bottom-left context (very light)
    ax.axvspan(500, 595, ymin=0, ymax=1, color=STRIPE, alpha=0.55, zorder=0)

    # Quadrant dividers
    ax.axvline(500, color="#94A3B8", linestyle="--", linewidth=1.1, zorder=1)
    ax.axhline(6000, color="#94A3B8", linestyle="--", linewidth=1.1, zorder=1)

    ax.text(
        502.2,
        15350,
        'EF "Moderate" threshold (500)',
        ha="left",
        va="top",
        fontsize=7.6,
        color=GREY,
        style="italic",
        parse_math=False,
    )

    # Subtle light-grey italic quadrant labels in the 4 outer corners
    corner_style = dict(fontsize=8.0, color="#9CA3AF", style="italic", parse_math=False, zorder=2)
    ax.text(448, 15350, "High volume / Lower English", ha="left", va="top", **corner_style)
    ax.text(592, 15350, "High volume / Higher English", ha="right", va="top", **corner_style)
    ax.text(448, -480, "Lower volume / Lower English", ha="left", va="bottom", **corner_style)
    ax.text(592, -480, "Lower volume / Higher English", ha="right", va="bottom", **corner_style)

    # Data points
    countries = [
        {
            "name": "Indonesia",
            "x": 469,
            "y": 1180,
            "prs": 330,
            "color": ORANGE,
            "alpha": 0.96,
            "edge": INK,
            "lw": 1.4,
            "zorder": 6,
        },
        {
            "name": "India",
            "x": 479,
            "y": 12360,
            "prs": 12762,
            "color": NAVY,
            "alpha": 0.80,
            "edge": WHITE,
            "lw": 1.2,
            "zorder": 4,
        },
        {
            "name": "Nepal",
            "x": 518,
            "y": 3660,
            "prs": 1412,
            "color": BLUE,
            "alpha": 0.80,
            "edge": WHITE,
            "lw": 1.2,
            "zorder": 5,
        },
        {
            "name": "Philippines",
            "x": 565,
            "y": 10140,
            "prs": 3834,
            "color": "#3B82F6",
            "alpha": 0.80,
            "edge": WHITE,
            "lw": 1.2,
            "zorder": 5,
        },
    ]

    # Strict proportional bubble scaling: area s = PRs * 0.22
    SCALE = 0.22
    for c in countries:
        ax.scatter(
            c["x"],
            c["y"],
            s=c["prs"] * SCALE,
            color=c["color"],
            alpha=c["alpha"],
            edgecolors=c["edge"],
            linewidths=c["lw"],
            zorder=c["zorder"],
        )

    # Direct non-overlapping labels for all 4 countries
    # India: centered below India's bubble (top-left quadrant, clear of bubble and y=6,000)
    ax.text(
        476.5,
        9950,
        f"India\nEF 479 | {12360:,.0f} grants | {12762:,.0f} PRs",
        ha="center",
        va="top",
        fontsize=8.3,
        fontweight="bold",
        color=NAVY,
        linespacing=1.25,
        parse_math=False,
        zorder=7,
    )

    # Philippines: to the left of its bubble (top-right quadrant, well clear of x=500)
    ax.text(
        556.5,
        10140,
        f"Philippines\nEF 565 | {10140:,.0f} grants | {3834:,.0f} PRs",
        ha="right",
        va="center",
        fontsize=8.3,
        fontweight="bold",
        color=NAVY,
        linespacing=1.25,
        parse_math=False,
        zorder=7,
    )

    # Nepal: centered cleanly between x=500 and legend box (box_x0=540.5)
    ax.text(
        520.5,
        4480,
        f"Nepal\nEF 518 | {3660:,.0f} grants | {1412:,.0f} PRs",
        ha="center",
        va="bottom",
        fontsize=8.3,
        fontweight="bold",
        color=NAVY,
        linespacing=1.25,
        parse_math=False,
        zorder=7,
    )

    # Indonesia: shifted slightly right so curved left-side arrow has wide clearance
    ax.text(
        479.5,
        1680,
        f"Indonesia\nEF 469 | {1180:,.0f} grants | {330:,.0f} PRs",
        ha="center",
        va="bottom",
        fontsize=8.4,
        fontweight="bold",
        color=ORANGE,
        linespacing=1.25,
        parse_math=False,
        zorder=7,
    )

    # Prominent orange callout badge on Indonesia (box + separate bottom-left curved arrow)
    ax.text(
        472.5,
        4750,
        "IMMI 18/039 TRA-Exempt (482)\nA$0 mandatory trade skills assessment",
        ha="center",
        va="center",
        fontsize=8.2,
        fontweight="bold",
        color=NAVY,
        linespacing=1.32,
        bbox=dict(
            boxstyle="round,pad=0.45",
            facecolor="#FFF7ED",
            edgecolor=ORANGE,
            linewidth=1.3,
        ),
        parse_math=False,
        zorder=8,
    )
    ax.annotate(
        "",
        xy=(466.5, 1180),
        xytext=(453.0, 4030),
        arrowprops=dict(
            arrowstyle="-|>,head_width=0.30,head_length=0.50",
            color=ORANGE,
            linewidth=1.45,
            connectionstyle="arc3,rad=0.28",
        ),
        zorder=8,
    )

    # Visual bubble-size legend in open right side of bottom-right quadrant
    from matplotlib.patches import Rectangle

    box_x0, box_y0, box_w, box_h = 540.5, 150, 52.5, 5400
    patch = Rectangle(
        (box_x0, box_y0),
        box_w,
        box_h,
        facecolor=WHITE,
        edgecolor=BORDER,
        linewidth=0.85,
        alpha=0.97,
        zorder=6,
    )
    ax.add_patch(patch)
    ax.text(
        box_x0 + box_w / 2,
        box_y0 + box_h - 210,
        "Employer-Sponsored PRs (2024\u201325)",
        ha="center",
        va="top",
        fontsize=7.4,
        fontweight="bold",
        color=GREY,
        parse_math=False,
        zorder=7,
    )

    leg_items = [(330, 547.5), (3834, 560.5), (12762, 579.5)]
    for prs_val, lx in leg_items:
        ax.scatter(
            lx,
            2980,
            s=prs_val * SCALE,
            color="#E2E8F0",
            edgecolors=GREY,
            linewidths=0.9,
            zorder=7,
        )
        ax.text(
            lx,
            430,
            f"{prs_val:,.0f}",
            ha="center",
            va="bottom",
            fontsize=7.5,
            color=GREY,
            fontweight="bold",
            parse_math=False,
            zorder=7,
        )

    # Bottom separator rule and source line (wrapped cleanly within margins)
    fig.add_artist(
        plt.Line2D(
            [left_margin, right_margin],
            [0.078, 0.078],
            transform=fig.transFigure,
            color=RULE,
            linewidth=0.8,
        )
    )
    fig.text(
        left_margin,
        0.062,
        "Source: EF Education First, English Proficiency Index 2026 (#73 Indonesia, #69 India, #47 Nepal, #25 Philippines);\nDept of Home Affairs (2024\u201325 Temporary Skilled & Permanent Migration Program); IMMI 18/039.",
        ha="left",
        va="top",
        fontsize=7.2,
        color=GREY,
        linespacing=1.28,
        parse_math=False,
    )

    fig.savefig(out_path, dpi=DPI, facecolor=WHITE)
    plt.close(fig)
    print(f"Wrote {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
