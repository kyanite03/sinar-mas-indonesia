"""Generate Figure: Overseas Indonesian corridors split into informal care vs. formal industrial pools.

Outputs:
    figures/executive/fig_overseas_corridors.png (300 DPI)
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mticker  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

# Critical: prevent A$ or % from ever triggering math parsing
plt.rcParams["text.parse_math"] = False

# ---------------------------------------------------------------------------
# Palette & Typography
# ---------------------------------------------------------------------------
NAVY = "#1B365D"
ORANGE = "#E06A2B"
MID_BLUE = "#257DE0"
INK = "#191919"
MUTED_GREY = "#666666"
RULE = "#E6E6E6"
BORDER = "#D9D9D9"
WHITE = "#FFFFFF"

BAND1_BG = "#FFF7ED"
BAND2_BG = "#F8FAFC"
BAND3_BG = "#EFF6FF"


def resolve_font() -> str:
    installed = {f.name for f in fm.fontManager.ttflist}
    for fam in ("Arial", "Liberation Sans", "DejaVu Sans"):
        if fam in installed:
            return fam
    return "DejaVu Sans"


FONT = resolve_font()
plt.rcParams.update({
    "font.family": FONT,
    "font.size": 9,
    "text.color": INK,
    "axes.edgecolor": BORDER,
    "axes.labelcolor": MUTED_GREY,
    "axes.facecolor": WHITE,
    "figure.facecolor": WHITE,
    "savefig.facecolor": WHITE,
    "text.parse_math": False,
})

# ---------------------------------------------------------------------------
# Canonical Corridor Data (ordered top-to-bottom visually)
# ---------------------------------------------------------------------------
CORRIDORS = [
    # Band 1: Informal Household Markets
    {"market": "Hong Kong", "placements": 99773, "formal": 0.3, "formal_lbl": "0.3%", "band": 1, "y": 5.3},
    {"market": "Singapore", "placements": 10819, "formal": 0.5, "formal_lbl": "0.5%", "band": 1, "y": 4.4},
    # Band 2: Mixed Markets
    {"market": "Taiwan", "placements": 84581, "formal": 58.8, "formal_lbl": "58.8%", "band": 2, "y": 3.0},
    {"market": "Malaysia", "placements": 51723, "formal": 76.3, "formal_lbl": "76.3%", "band": 2, "y": 2.1},
    # Band 3: Formal Industrial Pipelines
    {"market": "Japan", "placements": 12720, "formal": 99.96, "formal_lbl": "99.96%", "band": 3, "y": 0.7},
    {"market": "South Korea", "placements": 10750, "formal": 99.8, "formal_lbl": "99.8%", "band": 3, "y": -0.2},
]

BAND_META = {
    1: {
        "color": ORANGE,
        "bg": BAND1_BG,
        "y_min": 3.92,
        "y_max": 5.78,
        "title": "Informal Household Markets",
        "pool": "\u2192 Care Cert III Retraining Pool",
        "note": "99.5\u201399.7% informal domestic care",
    },
    2: {
        "color": MID_BLUE,
        "bg": BAND2_BG,
        "y_min": 1.62,
        "y_max": 3.48,
        "title": "Mixed Markets (Care + Industrial)",
        "pool": "Dual-pool sourcing corridor",
        "note": "Taiwan: 183k caregivers + 109k industry",
    },
    3: {
        "color": NAVY,
        "bg": BAND3_BG,
        "y_min": -0.68,
        "y_max": 1.18,
        "title": "Formal Industrial Pipelines",
        "pool": "\u2192 Experienced Trades Returnee Pool",
        "note": "Japan: 107,242 SSW stock \u00b7 Korea: G-to-G EPS",
    },
}


def style_bar_axis(ax: plt.Axes) -> None:
    for spine in ("top", "right", "left"):
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_visible(True)
    ax.spines["bottom"].set_color(BORDER)
    ax.spines["bottom"].set_linewidth(0.85)
    ax.xaxis.grid(True, color=RULE, linewidth=0.65, zorder=0)
    ax.yaxis.grid(False)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0, pad=7)
    ax.tick_params(axis="x", length=3, color=BORDER, width=0.7, labelsize=8.0, labelcolor=MUTED_GREY)


def build_figure(out_path: Path) -> None:
    fig = plt.figure(figsize=(11.8, 5.4), dpi=300, facecolor=WHITE)

    # Header text & horizontal rule
    left_x = 0.025
    right_x = 0.975
    fig.text(
        left_x,
        0.955,
        "Overseas Indonesian corridors split sharply into informal care vs. formal industrial pools",
        ha="left",
        va="top",
        fontsize=12.6,
        fontweight="bold",
        color=NAVY,
        parse_math=False,
    )
    fig.text(
        left_x,
        0.903,
        "2024 BP2MI registered placements vs. % formal employment across top six destination markets (Australia = 2 registered)",
        ha="left",
        va="top",
        fontsize=9.0,
        color=MUTED_GREY,
        parse_math=False,
    )

    # Top and bottom figure-level divider rules via lightweight overlay axes
    bg_ax = fig.add_axes([0.0, 0.0, 1.0, 1.0], zorder=-1)
    bg_ax.set_xlim(0.0, 1.0)
    bg_ax.set_ylim(0.0, 1.0)
    bg_ax.axis("off")
    bg_ax.plot([left_x, right_x], [0.860, 0.860], color=RULE, linewidth=1.0)
    bg_ax.plot([left_x, right_x], [0.088, 0.088], color=RULE, linewidth=0.9)

    # Three-column layout: Left bar panel | Right bar panel | Strategic Pool annotations
    ax_left = fig.add_axes([0.115, 0.165, 0.285, 0.625])
    ax_right = fig.add_axes([0.440, 0.165, 0.265, 0.625])
    ax_tags = fig.add_axes([0.722, 0.165, 0.253, 0.625])

    y_min_all, y_max_all = -0.82, 5.92
    bar_h = 0.54

    for ax in (ax_left, ax_right, ax_tags):
        ax.set_ylim(y_min_all, y_max_all)

    # Draw subtle band background shading across both bar panels
    for band_id, meta in BAND_META.items():
        for ax in (ax_left, ax_right):
            ax.axhspan(meta["y_min"], meta["y_max"], facecolor=meta["bg"], edgecolor="none", zorder=0.2)

    # --- Left Panel: 2024 BP2MI Placements ---
    style_bar_axis(ax_left)
    ax_left.set_xlim(0, 122000)
    ax_left.xaxis.set_major_locator(mticker.MultipleLocator(40000))
    ax_left.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _pos: f"{x:,.0f}"))
    ax_left.set_title(
        "2024 BP2MI Placements",
        loc="left",
        fontsize=9.5,
        fontweight="bold",
        color=NAVY,
        pad=9,
    )

    y_coords = [c["y"] for c in CORRIDORS]
    labels = [c["market"] for c in CORRIDORS]
    ax_left.set_yticks(y_coords)
    ax_left.set_yticklabels(labels, fontsize=9.0, fontweight="bold", color=INK)

    for c in CORRIDORS:
        color = BAND_META[c["band"]]["color"]
        ax_left.barh(
            c["y"],
            c["placements"],
            height=bar_h,
            color=color,
            edgecolor="none",
            zorder=3,
        )
        ax_left.text(
            c["placements"] + 2100,
            c["y"],
            f"{c['placements']:,.0f}",
            ha="left",
            va="center",
            fontsize=8.3,
            fontweight="bold",
            color=INK,
            parse_math=False,
            zorder=4,
        )

    # --- Right Panel: % Formal Employment ---
    style_bar_axis(ax_right)
    ax_right.set_xlim(0, 126)
    ax_right.set_xticks([0, 25, 50, 75, 100])
    ax_right.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _pos: f"{int(x)}%"))
    ax_right.set_yticks(y_coords)
    ax_right.set_yticklabels([])
    ax_right.set_title(
        "% Formal Employment",
        loc="left",
        fontsize=9.5,
        fontweight="bold",
        color=NAVY,
        pad=9,
    )

    for c in CORRIDORS:
        color = BAND_META[c["band"]]["color"]
        ax_right.barh(
            c["y"],
            c["formal"],
            height=bar_h,
            color=color,
            edgecolor="none",
            zorder=3,
        )
        # Subtle track background up to 100% for visual comparison
        ax_right.barh(
            c["y"],
            100.0,
            height=bar_h,
            color="#E2E8F0",
            alpha=0.32,
            edgecolor="none",
            zorder=1.5,
        )
        ax_right.text(
            c["formal"] + 2.4,
            c["y"],
            c["formal_lbl"],
            ha="left",
            va="center",
            fontsize=8.3,
            fontweight="bold",
            color=INK,
            parse_math=False,
            zorder=4,
        )

    # --- Column 3: Strategic Pool Annotation Cards ---
    ax_tags.set_xlim(0.0, 1.0)
    ax_tags.axis("off")
    ax_tags.set_title(
        "Strategic Talent Pool",
        loc="left",
        fontsize=9.5,
        fontweight="bold",
        color=NAVY,
        pad=9,
    )

    for band_id, meta in BAND_META.items():
        y0 = meta["y_min"]
        y1 = meta["y_max"]
        h = y1 - y0
        yc = (y0 + y1) / 2

        card = FancyBboxPatch(
            (0.0, y0),
            0.99,
            h,
            boxstyle="round,pad=0.0,rounding_size=0.025",
            facecolor=meta["bg"],
            edgecolor="#CBD5E1",
            linewidth=0.75,
            zorder=2,
        )
        ax_tags.add_patch(card)

        # Left accent bar
        accent = plt.Rectangle(
            (0.0, y0 + 0.04),
            0.025,
            h - 0.08,
            facecolor=meta["color"],
            edgecolor="none",
            zorder=3,
        )
        ax_tags.add_patch(accent)

        ax_tags.text(
            0.065,
            yc + 0.44,
            meta["title"],
            ha="left",
            va="center",
            fontsize=8.4,
            fontweight="bold",
            color=meta["color"],
            parse_math=False,
            zorder=4,
        )
        ax_tags.text(
            0.065,
            yc - 0.02,
            meta["pool"],
            ha="left",
            va="center",
            fontsize=8.1,
            fontweight="bold",
            color=INK,
            parse_math=False,
            zorder=4,
        )
        ax_tags.text(
            0.065,
            yc - 0.46,
            meta["note"],
            ha="left",
            va="center",
            fontsize=7.5,
            color=MUTED_GREY,
            parse_math=False,
            zorder=4,
        )

    # --- Source Line ---
    fig.text(
        left_x,
        0.045,
        "Source: Kemnaker Satudata / BP2MI 2024 placements (297,434 total; Australia recorded 2 registered placements\u2014direct 482 hires bypass BP2MI); Taiwan MOL 2025; ISA Japan Jun 2026.",
        ha="left",
        va="center",
        fontsize=7.2,
        color=MUTED_GREY,
        parse_math=False,
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300, facecolor=WHITE)
    plt.close(fig)
    print(f"Saved {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[3]
    build_figure(root / "figures" / "executive", "fig_overseas_corridors.png")
