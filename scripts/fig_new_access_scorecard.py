"""Generate Figure: Executive access scorecard across all nine priority occupations.

Outputs:
    figures/fig_new_access_scorecard.png (300 DPI)
"""
from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

# Critical: prevent A$ from being parsed as LaTeX math
plt.rcParams["text.parse_math"] = False

# ---------------------------------------------------------------------------
# Palette & Typography
# ---------------------------------------------------------------------------
NAVY = "#1B365D"
ORANGE = "#E06A2B"
MID_BLUE = "#257DE0"
PALE_BLUE = "#DBEAFE"
ADV_GREEN_TEXT = "#166534"
ADV_GREEN_FILL = "#DCFCE7"
ADV_GREEN_BORDER = "#86EFAC"
WARN_AMBER_TEXT = "#92400E"
WARN_AMBER_FILL = "#FEF3C7"
WARN_AMBER_BORDER = "#FCD34D"
ROUTE_BLUE_TEXT = "#1E40AF"
ROUTE_BLUE_FILL = "#DBEAFE"
ROUTE_BLUE_BORDER = "#93C5FD"
TEAL = "#0F766E"
INK = "#191919"
MUTED_GREY = "#666666"
RULE = "#E6E6E6"
ROW_DIVIDER = "#E2E8F0"
BORDER = "#D9D9D9"
STRIPE = "#F8FAFC"
WHITE = "#FFFFFF"


def resolve_font() -> str:
    installed = {f.name for f in fm.fontManager.ttflist}
    for fam in ("Arial", "Liberation Sans", "DejaVu Sans"):
        if fam in installed:
            return fam
    return "DejaVu Sans"


FONT = resolve_font()
plt.rcParams.update({
    "font.family": FONT,
    "text.color": INK,
    "figure.facecolor": WHITE,
    "savefig.facecolor": WHITE,
    "text.parse_math": False,
})

# ---------------------------------------------------------------------------
# Canonical Scorecard Data (20% Indonesian-factor rank order)
# ---------------------------------------------------------------------------
# Pill tone keys: "green", "amber", "blue", "care", or None (plain text)
HEADERS = [
    "Occupation (Re-Rank Score)",
    "Stream",
    "Visa Route",
    "English Bar\n(482 / PR)",
    "1-Yr Paid\nWork?",
    "482 TRA\nExempt?",
    "Priority 1\nProcessing?",
    "Mapped Sponsors",
]

ROWS = [
    {
        "occ": "1. Chefs (98.2)",
        "pilot": True,
        "cells": [
            ("Trades & Hosp. (Cert IV)", None),
            ("CSOL 482 \u2192 186", "blue"),
            ("5.0 each / 6.0", "amber"),
            ("Yes (formal)", "amber"),
            ("Yes (A$0 \u00b7 18/039)", "green"),
            ("No (Standard)", "amber"),
            ("5 mapped", None),
        ],
    },
    {
        "occ": "2. Personal Care Workers (91.5)",
        "pilot": True,
        "cells": [
            ("Care Stream", "care"),
            ("ACILA / DAMA", "blue"),
            ("5.0 ov* / 5.5", "green"),
            ("No (Cert III)", "green"),
            ("No (ANMAC A$545)", "amber"),
            ("Yes (Healthcare)", "green"),
            ("6 Tier 1 (11 T1\u20132)", None),
        ],
    },
    {
        "occ": "3. Cooks (90.0)",
        "pilot": True,
        "cells": [
            ("Trades & Hosp. (B / C)", None),
            ("CSOL 482 / DAMA", "blue"),
            ("5.0 each / 6.0", "amber"),
            ("Yes (formal)", "amber"),
            ("Yes (A$0 \u00b7 18/039)", "green"),
            ("No (Standard)", "amber"),
            ("5 mapped", None),
        ],
    },
    {
        "occ": "4. Aged & Disabled Carers (84.3)",
        "pilot": True,
        "cells": [
            ("Care Stream", "care"),
            ("ACILA / DAMA", "blue"),
            ("5.0 ov* / 5.5", "green"),
            ("No (Cert III)", "green"),
            ("No (CWA A$595)", "amber"),
            ("Yes (Healthcare)", "green"),
            ("11 T1\u20132 (13 scored)", None),
        ],
    },
    {
        "occ": "5. Motor Mechanics (79.8)",
        "pilot": False,
        "cells": [
            ("Trades & Hosp. (B / C)", None),
            ("CSOL 482 \u2192 186", "blue"),
            ("5.0 each / 6.0", "amber"),
            ("Yes (formal)", "amber"),
            ("Yes (A$0 \u00b7 18/039)", "green"),
            ("No (Non-Res.)", "amber"),
            ("3+ OEMs (Wave 3)", None),
        ],
    },
    {
        "occ": "6. Metal Fitters & Machinists (74.8)",
        "pilot": False,
        "cells": [
            ("Trades & Hosp. (B only)", None),
            ("CSOL 482 \u2192 186", "blue"),
            ("5.0 each / 6.0", "amber"),
            ("Yes (formal)", "amber"),
            ("Yes (A$0 \u00b7 18/039)", "green"),
            ("Resources Only", "amber"),
            ("8 mapped (Dec '26)", None),
        ],
    },
    {
        "occ": "7. Welders & Fabricators (73.8)",
        "pilot": True,
        "cells": [
            ("Trades & Hosp. (B / C)", None),
            ("CSOL 482 / On-Hire", "blue"),
            ("5.0 each / 6.0", "amber"),
            ("Yes (formal)", "amber"),
            ("Yes (A$0 \u00b7 18/039)", "green"),
            ("Yes (Construction)", "green"),
            ("4 mapped", None),
        ],
    },
    {
        "occ": "8. Carpenters & Joiners (72.8)",
        "pilot": False,
        "cells": [
            ("Trades & Hosp. (B / C)", None),
            ("CSOL 482 / 494", "blue"),
            ("5.0 each / 6.0", "amber"),
            ("Yes (formal)", "amber"),
            ("Yes (A$0 \u00b7 18/039)", "green"),
            ("Yes (Construction)", "green"),
            ("7 mapped", None),
        ],
    },
    {
        "occ": "9. Painting Trades Workers (69.9)",
        "pilot": False,
        "cells": [
            ("Trades & Hosp. (B / C)", None),
            ("CSOL 482 / DAMA", "blue"),
            ("5.0 each / 6.0", "amber"),
            ("Yes (formal)", "amber"),
            ("Yes (A$0 \u00b7 18/039)", "green"),
            ("Yes (Construction)", "green"),
            ("4 (+1 cross-sell)", None),
        ],
    },
]

PILL_STYLES = {
    "green": (ADV_GREEN_FILL, ADV_GREEN_BORDER, ADV_GREEN_TEXT),
    "amber": (WARN_AMBER_FILL, WARN_AMBER_BORDER, WARN_AMBER_TEXT),
    "blue": (ROUTE_BLUE_FILL, ROUTE_BLUE_BORDER, ROUTE_BLUE_TEXT),
    "care": (ADV_GREEN_FILL, ADV_GREEN_BORDER, TEAL),
}


def draw_pill(
    ax: plt.Axes,
    x_center: float,
    y_center: float,
    width: float,
    height: float,
    text: str,
    tone: str,
    fontsize: float = 7.7,
) -> None:
    fill, border, text_color = PILL_STYLES[tone]
    patch = FancyBboxPatch(
        (x_center - width / 2, y_center - height / 2),
        width,
        height,
        boxstyle="round,pad=0.0,rounding_size=0.008",
        facecolor=fill,
        edgecolor=border,
        linewidth=0.85,
        zorder=3,
    )
    ax.add_patch(patch)
    ax.text(
        x_center,
        y_center,
        text,
        ha="center",
        va="center",
        fontsize=fontsize,
        fontweight="bold",
        color=text_color,
        parse_math=False,
        zorder=4,
    )


def build_figure(out_path: Path) -> None:
    fig = plt.figure(figsize=(13.2, 6.8), dpi=300, facecolor=WHITE)

    # Full-canvas borderless axes for crisp coordinate control
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    left_margin = 0.025
    right_margin = 0.975
    table_w = right_margin - left_margin

    # --- Header Block (Headline, Subtitle, Thin Rule) ---
    fig.text(
        left_margin,
        0.962,
        "Care clears every fast-track gate; trades unlock TRA exemption but require 1-year paid work",
        ha="left",
        va="top",
        fontsize=12.8,
        fontweight="bold",
        color=NAVY,
        parse_math=False,
    )
    fig.text(
        left_margin,
        0.922,
        "Executive access scorecard across all nine priority occupations (canonical 20% Indonesian-factor rank order)",
        ha="left",
        va="top",
        fontsize=9.2,
        color=MUTED_GREY,
        parse_math=False,
    )
    ax.plot(
        [left_margin, right_margin],
        [0.888, 0.888],
        color=RULE,
        linewidth=1.0,
        zorder=2,
    )

    # --- Column Geometry ---
    # 8 columns summing to 1.000 of table_w
    col_fracs = [0.222, 0.130, 0.120, 0.098, 0.092, 0.118, 0.114, 0.106]
    col_widths = [f * table_w for f in col_fracs]
    col_lefts = [left_margin]
    for w in col_widths[:-1]:
        col_lefts.append(col_lefts[-1] + w)
    col_centers = [l + w / 2 for l, w in zip(col_lefts, col_widths)]

    # --- Table Vertical Geometry ---
    header_top = 0.870
    header_h = 0.068
    header_bot = header_top - header_h
    row_h = 0.072
    n_rows = len(ROWS)
    table_bot = header_bot - n_rows * row_h

    # Navy Header Bar
    header_box = FancyBboxPatch(
        (left_margin, header_bot),
        table_w,
        header_h,
        boxstyle="round,pad=0.0,rounding_size=0.005",
        facecolor=NAVY,
        edgecolor=NAVY,
        linewidth=0.0,
        zorder=2,
    )
    ax.add_patch(header_box)

    for idx, hdr in enumerate(HEADERS):
        if idx == 0:
            ax.text(
                col_lefts[idx] + 0.010,
                header_bot + header_h / 2,
                hdr,
                ha="left",
                va="center",
                fontsize=8.3,
                fontweight="bold",
                color=WHITE,
                parse_math=False,
                zorder=3,
            )
        else:
            ax.text(
                col_centers[idx],
                header_bot + header_h / 2,
                hdr,
                ha="center",
                va="center",
                fontsize=8.2,
                fontweight="bold",
                color=WHITE,
                linespacing=1.18,
                parse_math=False,
                zorder=3,
            )

    # Subtle outer frame for rows
    outer_rows = FancyBboxPatch(
        (left_margin, table_bot),
        table_w,
        n_rows * row_h,
        boxstyle="square,pad=0.0",
        facecolor=WHITE,
        edgecolor=BORDER,
        linewidth=0.7,
        zorder=1,
    )
    ax.add_patch(outer_rows)

    pill_h = 0.044

    # --- Render 9 Rows ---
    for r_idx, row in enumerate(ROWS):
        y_top = header_bot - r_idx * row_h
        y_bot = y_top - row_h
        y_mid = (y_top + y_bot) / 2

        bg_color = WHITE if r_idx % 2 == 0 else STRIPE
        row_rect = plt.Rectangle(
            (left_margin, y_bot),
            table_w,
            row_h,
            facecolor=bg_color,
            edgecolor="none",
            zorder=1.5,
        )
        ax.add_patch(row_rect)

        # Horizontal row divider
        if r_idx < n_rows - 1:
            ax.plot(
                [left_margin, right_margin],
                [y_bot, y_bot],
                color=ROW_DIVIDER,
                linewidth=0.8,
                zorder=2,
            )

        # Col 0: Occupation label + optional orange Pilot star
        occ_x = col_lefts[0] + 0.010
        occ_text = row["occ"]
        if row["pilot"]:
            # Draw text and append orange star cleanly immediately after
            txt_obj = ax.text(
                occ_x,
                y_mid,
                occ_text,
                ha="left",
                va="center",
                fontsize=8.3,
                fontweight="bold",
                color=NAVY,
                parse_math=False,
                zorder=3,
            )
            # Draw figure to compute exact width of occupation string
            fig.canvas.draw()
            renderer = fig.canvas.get_renderer()
            bbox = txt_obj.get_window_extent(renderer=renderer)
            inv = ax.transData.inverted()
            data_bbox = inv.transform([[bbox.x0, bbox.y0], [bbox.x1, bbox.y1]])
            star_x = data_bbox[1][0] + 0.004
            ax.text(
                star_x,
                y_mid + 0.001,
                "\u2605",
                ha="left",
                va="center",
                fontsize=9.4,
                fontweight="bold",
                color=ORANGE,
                parse_math=False,
                zorder=3,
            )
        else:
            ax.text(
                occ_x,
                y_mid,
                occ_text,
                ha="left",
                va="center",
                fontsize=8.3,
                fontweight="bold",
                color=INK,
                parse_math=False,
                zorder=3,
            )

        # Cols 1..7
        for c_offset, (val, tone) in enumerate(row["cells"]):
            c_idx = c_offset + 1
            cx = col_centers[c_idx]
            cw = col_widths[c_idx]
            if tone is not None:
                pill_w = cw * 0.90
                draw_pill(ax, cx, y_mid, pill_w, pill_h, val, tone, fontsize=7.55)
            else:
                color = INK if c_idx == 7 else "#334155"
                weight = "bold" if c_idx == 7 else "normal"
                ax.text(
                    cx,
                    y_mid,
                    val,
                    ha="center",
                    va="center",
                    fontsize=7.9,
                    fontweight=weight,
                    color=color,
                    parse_math=False,
                    zorder=3,
                )

    # Crisp bottom border on table
    ax.plot(
        [left_margin, right_margin],
        [table_bot, table_bot],
        color=BORDER,
        linewidth=0.9,
        zorder=2.5,
    )

    # --- Compact Bottom Badge Legend ---
    leg_y = 0.108
    leg_h = 0.034
    x_cursor = left_margin

    ax.text(
        x_cursor,
        leg_y,
        "Legend:",
        ha="left",
        va="center",
        fontsize=8.0,
        fontweight="bold",
        color=NAVY,
        parse_math=False,
    )
    x_cursor += 0.052

    # Green = Advantage
    draw_pill(ax, x_cursor + 0.038, leg_y, 0.076, leg_h, "Advantage", "green", fontsize=7.4)
    ax.text(
        x_cursor + 0.082,
        leg_y,
        "= Fast-track / exemption",
        ha="left",
        va="center",
        fontsize=7.8,
        color=INK,
        parse_math=False,
    )
    x_cursor += 0.225

    # Amber = Constraint/Condition
    draw_pill(ax, x_cursor + 0.044, leg_y, 0.088, leg_h, "Constraint", "amber", fontsize=7.4)
    ax.text(
        x_cursor + 0.094,
        leg_y,
        "= Condition / fee / standard queue",
        ha="left",
        va="center",
        fontsize=7.8,
        color=INK,
        parse_math=False,
    )
    x_cursor += 0.295

    # Blue = Visa Route
    draw_pill(ax, x_cursor + 0.042, leg_y, 0.084, leg_h, "Visa Route", "blue", fontsize=7.4)
    ax.text(
        x_cursor + 0.090,
        leg_y,
        "= Sponsored pathway",
        ha="left",
        va="center",
        fontsize=7.8,
        color=INK,
        parse_math=False,
    )
    x_cursor += 0.220

    # Orange Star = 2027 Pilot stream
    ax.text(
        x_cursor,
        leg_y + 0.001,
        "\u2605",
        ha="left",
        va="center",
        fontsize=10.0,
        fontweight="bold",
        color=ORANGE,
        parse_math=False,
    )
    ax.text(
        x_cursor + 0.015,
        leg_y,
        "= 2027 Pilot stream",
        ha="left",
        va="center",
        fontsize=7.8,
        fontweight="bold",
        color=ORANGE,
        parse_math=False,
    )

    # --- Footnote & Source Line ---
    ax.plot(
        [left_margin, right_margin],
        [0.074, 0.074],
        color=RULE,
        linewidth=0.8,
        zorder=2,
    )
    fig.text(
        left_margin,
        0.056,
        "*Care IELTS 5.0 overall (4.5 R/W); Pilot = 2027 Pilot stream (Care, Hospitality, Welding).",
        ha="left",
        va="center",
        fontsize=7.3,
        color=MUTED_GREY,
        parse_math=False,
    )
    fig.text(
        left_margin,
        0.028,
        "Source: Dept of Home Affairs (CSOL, ACILA, IMMI 18/039, MD 121/122); ANMAC & CWA fee schedules; LLV Employer Mapping (\u00a72.2, \u00a72.3, \u00a72.5). Re-rank scores use 20% Indonesian factor.",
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
    root = Path(__file__).resolve().parents[1]
    build_figure(root / "figures" / "fig_new_access_scorecard.png")
