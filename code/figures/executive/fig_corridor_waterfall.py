"""Generate figures/executive/fig_corridor_waterfall.png.

Two-panel horizontal bar chart illustrating:
  A. Indonesia's narrowing share down Australia's skilled migration pipeline
  B. Visa conversion funnel showing where candidates drop out (pre-nomination vs. 482 approval)
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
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
        "axes.labelcolor": GREY,
        "axes.labelsize": 8.5,
        "axes.titlesize": 10.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.axisbelow": True,
        "xtick.color": GREY,
        "ytick.color": INK,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.8,
        "grid.color": RULE,
        "grid.linewidth": 0.7,
        "figure.facecolor": WHITE,
        "savefig.facecolor": WHITE,
        "savefig.dpi": DPI,
    })
    return font


def style_hbar_ax(ax) -> None:
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_visible(True)
    ax.spines["bottom"].set_color(BORDER)
    ax.spines["bottom"].set_linewidth(0.8)
    ax.xaxis.grid(True, color=RULE, linewidth=0.7)
    ax.yaxis.grid(False)
    ax.tick_params(axis="y", length=0, pad=7)
    ax.tick_params(axis="x", length=3, color=BORDER, width=0.7, pad=3)


def main() -> None:
    setup_style()

    repo_root = Path(__file__).resolve().parents[3]
    out_path = repo_root / "figures" / "executive", "fig_corridor_waterfall.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fig = plt.figure(figsize=(11.8, 4.9), dpi=DPI, facecolor=WHITE)

    # Header block (figure coordinates)
    left_margin = 0.032
    right_margin = 0.972

    fig.text(
        left_margin,
        0.955,
        "Pre-nomination filters\u2014not visa refusals\u2014constrain the Indonesian corridor",
        ha="left",
        va="top",
        fontsize=13.0,
        fontweight="bold",
        color=NAVY,
        parse_math=False,
    )
    fig.text(
        left_margin,
        0.892,
        "Indonesia's share of Australia's migration pipeline narrows at each step, while nominated 482 visas are almost always approved",
        ha="left",
        va="top",
        fontsize=9.3,
        color=GREY,
        parse_math=False,
    )

    # Thin horizontal separator rule below subtitle
    fig.add_artist(
        plt.Line2D(
            [left_margin, right_margin],
            [0.838, 0.838],
            transform=fig.transFigure,
            color=RULE,
            linewidth=0.9,
        )
    )

    # Create two axes with generous horizontal separation
    ax_left = fig.add_axes([0.190, 0.235, 0.258, 0.520])
    ax_right = fig.add_axes([0.642, 0.235, 0.328, 0.520])

    # ------------------------------------------------------------------
    # Panel A: Indonesia's share narrows down the pipeline
    # ------------------------------------------------------------------
    labels_a = [
        "Temporary visa holders\n(63,620 stock, Sep 2026)",
        "Primary 482 visa holders\n(2,696 stock, Sep 2026)",
        "Employer-Sponsored PRs\n(330 of 44,000, 2024\u201325)",
    ]
    values_a = [2.2, 1.7, 0.75]
    val_labels_a = ["2.2%", "1.7%", "0.75%"]
    colors_a = [BLUE, NAVY, ORANGE]
    y_a = np.arange(len(labels_a))

    bars_a = ax_left.barh(y_a, values_a, height=0.52, color=colors_a, edgecolor="none", zorder=3)
    ax_left.set_yticks(y_a)
    ax_left.set_yticklabels(labels_a, fontsize=8.5, color=INK, linespacing=1.22)
    ax_left.invert_yaxis()
    ax_left.set_xlim(0, 3.0)
    ax_left.set_ylim(2.55, -0.55)
    ax_left.set_xticks([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    ax_left.set_xticklabels(["0%", "0.5%", "1.0%", "1.5%", "2.0%", "2.5%", "3.0%"], fontsize=8.0, color=GREY)
    style_hbar_ax(ax_left)

    ax_left.set_title(
        "A. Indonesia's share narrows down the pipeline",
        loc="left",
        x=-0.58,
        pad=12,
        fontsize=10.2,
        fontweight="bold",
        color=NAVY,
    )

    for i, (val, lbl, col) in enumerate(zip(values_a, val_labels_a, colors_a)):
        txt_col = ORANGE if i == 2 else INK
        ax_left.text(
            val + 0.07,
            i,
            lbl,
            va="center",
            ha="left",
            fontsize=9.3,
            fontweight="bold",
            color=txt_col,
            parse_math=False,
        )

    # Subtle downward step annotation: -66% share drop (2.2% -> 0.75%)
    # Dashed horizontal guides from bar 0 and bar 2 out to x=2.76, plus downward arrow & label
    ax_left.plot([2.58, 2.78], [0.0, 0.0], color=BORDER, linestyle="--", linewidth=0.9, zorder=2)
    ax_left.plot([1.22, 2.78], [2.0, 2.0], color=ORANGE, linestyle="--", linewidth=0.9, alpha=0.75, zorder=2)
    ax_left.annotate(
        "",
        xy=(2.78, 1.94),
        xytext=(2.78, 0.06),
        arrowprops=dict(arrowstyle="-|>,head_width=0.28,head_length=0.45", color=ORANGE, lw=1.3),
        zorder=4,
    )
    ax_left.text(
        2.70,
        1.52,
        "\u221266% share drop\n(2.2% \u2192 0.75%)",
        ha="right",
        va="center",
        fontsize=7.8,
        fontweight="bold",
        color=ORANGE,
        linespacing=1.22,
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#FFF7ED", edgecolor=ORANGE, linewidth=0.75),
        parse_math=False,
        zorder=5,
    )

    # ------------------------------------------------------------------
    # Panel B: Visa conversion funnel: where candidates drop out
    # ------------------------------------------------------------------
    labels_b = [
        "Program selection\n(ARRCS Cohort 2: 25 / 1,100)",
        "Offshore ACILA share\n(583 / 2,649 grants to early 2025)",
        "Offshore 482 approval rate\n(1.1% refusal, Mar 24\u2013Mar 25)",
    ]
    values_b = [2.3, 22.0, 98.9]
    val_labels_b = [
        "~2% (25 / 1,100)",
        "22% (583 / 2,649)",
        "98.9% (once nominated)",
    ]
    colors_b = [ORANGE, BLUE, NAVY]
    y_b = np.arange(len(labels_b))

    ax_right.barh(y_b, values_b, height=0.52, color=colors_b, edgecolor="none", zorder=3)
    ax_right.set_yticks(y_b)
    ax_right.set_yticklabels(labels_b, fontsize=8.5, color=INK, linespacing=1.22)
    ax_right.invert_yaxis()
    ax_right.set_xlim(0, 162)
    ax_right.set_ylim(2.55, -0.55)
    ax_right.set_xticks([0, 25, 50, 75, 100])
    ax_right.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=8.0, color=GREY)
    style_hbar_ax(ax_right)

    ax_right.set_title(
        "B. Visa conversion funnel: where candidates drop out",
        loc="left",
        x=-0.56,
        pad=12,
        fontsize=10.2,
        fontweight="bold",
        color=NAVY,
    )

    for i, (val, lbl) in enumerate(zip(values_b, val_labels_b)):
        txt_col = ORANGE if i == 0 else INK
        ax_right.text(
            val + 2.8,
            i,
            lbl,
            va="center",
            ha="left",
            fontsize=8.4,
            fontweight="bold",
            color=txt_col,
            parse_math=False,
        )

    # Subtle callout note wrapped cleanly below Panel B within right_margin
    fig.text(
        0.642,
        0.122,
        "Note: 80% of selected ARRCS trainees hired (16/20 Cohort 1);\nbottleneck sits pre-nomination.",
        ha="left",
        va="center",
        fontsize=7.6,
        style="italic",
        color=GREY,
        linespacing=1.25,
        bbox=dict(boxstyle="round,pad=0.30", facecolor=STRIPE, edgecolor=BORDER, linewidth=0.6),
        parse_math=False,
    )

    # Bottom separator rule and source line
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
        0.032,
        "Source: Dept of Home Affairs (Permanent Migration Program 2024\u201325; BP0019 Sep 2026; ACILA data; FOI 482 refusal release Mar 2024\u2013Mar 2025); Talent Connect / ARRCS.",
        ha="left",
        va="bottom",
        fontsize=7.3,
        color=GREY,
        parse_math=False,
    )

    fig.savefig(out_path, dpi=DPI, facecolor=WHITE)
    plt.close(fig)
    print(f"Wrote {out_path} ({out_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
