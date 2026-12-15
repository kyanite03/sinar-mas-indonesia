"""Generate Figure 2.9: Executive access scorecard across priority occupations.

Reads structured stream-grouped data from:
    zz_ignore/1_llv_submission/report/scripts/fig2_9_scorecard_data.json
And optionally auto-appends Row #10 (Bakers and Pastrycooks) from:
    zz_ignore/agent working/claude/v2/bakers_spec.json
if that file exists.

Outputs:
    figures/fig_new_access_scorecard.png (300 DPI, 170mm A4 print width)
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

# Critical: prevent A$ from being parsed as LaTeX math
plt.rcParams["text.parse_math"] = False

# ---------------------------------------------------------------------------
# Palette & Typography (Navy House Style)
# ---------------------------------------------------------------------------
NAVY = "#1B365D"
ORANGE = "#E06A2B"
MID_BLUE = "#257DE0"
STREAM_BG = "#EEF3F9"
STREAM_BORDER = "#CBD5E1"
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
MUTED_GREY = "#555555"
RULE = "#CBD5E1"
ROW_DIVIDER = "#E2E8F0"
BORDER = "#CBD5E1"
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

PILL_STYLES = {
    "green": (ADV_GREEN_FILL, ADV_GREEN_BORDER, ADV_GREEN_TEXT),
    "amber": (WARN_AMBER_FILL, WARN_AMBER_BORDER, WARN_AMBER_TEXT),
    "blue": (ROUTE_BLUE_FILL, ROUTE_BLUE_BORDER, ROUTE_BLUE_TEXT),
    "care": (ADV_GREEN_FILL, ADV_GREEN_BORDER, TEAL),
}


def _normalize_row(raw: dict[str, Any]) -> dict[str, Any]:
    """Normalize a row dict from JSON (or bakers_spec.json) into internal format."""
    if "cells" in raw and isinstance(raw["cells"], list):
        cells = []
        for c in raw["cells"]:
            if isinstance(c, dict):
                cells.append((str(c.get("text", "")), c.get("tone")))
            elif isinstance(c, (list, tuple)) and len(c) >= 2:
                cells.append((str(c[0]), c[1]))
        return {
            "occ": str(raw.get("occ", raw.get("occupation", ""))),
            "pilot": bool(raw.get("pilot", False)),
            "cells": cells,
        }

    # Fallback normalization if bakers_spec.json uses flat keys
    occ_name = raw.get("occ") or raw.get("occupation") or "10. Bakers &\n    Pastrycooks"
    if "score" in raw and "(" not in str(occ_name):
        occ_name = f"{occ_name} ({raw['score']})"

    def _cell(key: str, default_text: str, default_tone: str | None) -> tuple[str, str | None]:
        val = raw.get(key)
        if isinstance(val, dict):
            return (str(val.get("text", default_text)), val.get("tone", default_tone))
        if isinstance(val, (list, tuple)) and len(val) >= 2:
            return (str(val[0]), val[1])
        if val is not None:
            return (str(val), default_tone)
        return (default_text, default_tone)

    return {
        "occ": str(occ_name),
        "pilot": bool(raw.get("pilot", False)),
        "cells": [
            _cell("stream_label", "Exp. / Trainee", None),
            _cell("visa_route", "CSOL 482\n/ DAMA", "blue"),
            _cell("english_bar", "5.0 each\n/ 6.0", "amber"),
            _cell("one_yr_work", "Yes\n(formal)", "amber"),
            _cell("tra_exempt", "Yes (A$0\n\u00b7 18/039)", "green"),
            _cell("priority_1", "No\n(Std.)", "amber"),
            _cell("mapped_sponsors", "2 LA + 10\nDAMA", None),
        ],
    }


def load_scorecard_data(root: Path) -> dict[str, Any]:
    """Load canonical scorecard JSON and optionally append Row #10 from bakers_spec.json."""
    data_path = root / "zz_ignore" / "1_llv_submission" / "report" / "scripts" / "fig2_9_scorecard_data.json"
    with data_path.open("r", encoding="utf-8") as fh:
        data = json.load(fh)

    bakers_path = root / "zz_ignore" / "agent working" / "claude" / "v2" / "bakers_spec.json"
    if bakers_path.exists():
        with bakers_path.open("r", encoding="utf-8") as fh:
            bakers_raw = json.load(fh)

        if isinstance(bakers_raw, dict) and "scorecard_fig_2_9" in bakers_raw:
            sf = bakers_raw["scorecard_fig_2_9"]
            m = sf.get("metrics", {})
            score = m.get("visa_x_demand_score", 76.5)
            bakers_items = [{
                "stream": "Kitchen",
                "occ": f"10. Bakers &\n    Pastrycooks ({score})",
                "pilot": False,
                "stream_label": "Exp. /\nTrainee",
                "visa_route": "CSOL 482\n/ DAMA",
                "english_bar": "5.0 each\n/ 6.0",
                "one_yr_work": "Yes\n(formal)",
                "tra_exempt": "Yes (A$0\n\u00b7 18/039)",
                "priority_1": "No\n(Std.)",
                "mapped_sponsors": "2 LA + 10\nDAMA",
            }]
        elif isinstance(bakers_raw, dict) and "scorecard_row" in bakers_raw:
            bakers_items = [bakers_raw["scorecard_row"]]
        elif isinstance(bakers_raw, list):
            bakers_items = bakers_raw
        else:
            bakers_items = [bakers_raw]

        for item in bakers_items:
            target_stream = str(item.get("stream", "Kitchen"))
            norm_row = _normalize_row(item)
            placed = False
            for strm in data["streams"]:
                if strm["name"].lower() == target_stream.lower():
                    strm["rows"].append(norm_row)
                    placed = True
                    break
            if not placed and data["streams"]:
                data["streams"][1]["rows"].append(norm_row)

    return data


def draw_pill(
    ax: plt.Axes,
    x_center: float,
    y_center: float,
    width: float,
    height: float,
    text: str,
    tone: str,
    fontsize: float = 13.0,
) -> None:
    fill, border, text_color = PILL_STYLES[tone]
    patch = FancyBboxPatch(
        (x_center - width / 2, y_center - height / 2),
        width,
        height,
        boxstyle="round,pad=0.0,rounding_size=0.005",
        facecolor=fill,
        edgecolor=border,
        linewidth=0.9,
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
        linespacing=1.12,
        parse_math=False,
        zorder=4,
    )


def build_figure(root: Path, out_path: Path) -> None:
    data = load_scorecard_data(root)
    headers: list[str] = data["headers"]
    streams: list[dict[str, Any]] = data["streams"]

    n_streams = len(streams)
    n_rows = sum(len(s["rows"]) for s in streams)

    # Fixed physical width W = 10.0 in (prints at 170mm = 6.69in => 0.669x scale).
    # At 0.669x scale, 13.0pt matplotlib font = 8.70pt in print (>= 8.5pt).
    fig_w = 10.0
    top_block_in = 1.48
    header_in = 0.68
    stream_in = 0.38
    row_in = 0.70
    bot_block_in = 1.42
    fig_h = top_block_in + header_in + n_streams * stream_in + n_rows * row_in + bot_block_in

    def yn(inches_from_bottom: float) -> float:
        return inches_from_bottom / fig_h

    def dh(inches: float) -> float:
        return inches / fig_h

    fig = plt.figure(figsize=(fig_w, fig_h), dpi=300, facecolor=WHITE)
    ax = fig.add_axes([0.0, 0.0, 1.0, 1.0])
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(0.0, 1.0)
    ax.axis("off")

    left_margin = 0.015
    right_margin = 0.985
    table_w = right_margin - left_margin

    # --- Title & Subtitle ---
    fig.text(
        left_margin,
        yn(fig_h - 0.14),
        data["title"],
        ha="left",
        va="top",
        fontsize=15.0,
        fontweight="bold",
        color=NAVY,
        linespacing=1.18,
        parse_math=False,
    )
    fig.text(
        left_margin,
        yn(fig_h - 0.78),
        data["subtitle"],
        ha="left",
        va="top",
        fontsize=13.0,
        color=MUTED_GREY,
        linespacing=1.18,
        parse_math=False,
    )
    rule_y = yn(fig_h - 1.34)
    ax.plot([left_margin, right_margin], [rule_y, rule_y], color=RULE, linewidth=1.0, zorder=2)

    # --- Column Geometry (8 columns summing to 1.000 of table_w) ---
    col_fracs = [0.258, 0.112, 0.108, 0.090, 0.090, 0.118, 0.112, 0.112]
    col_widths = [f * table_w for f in col_fracs]
    col_lefts = [left_margin]
    for w in col_widths[:-1]:
        col_lefts.append(col_lefts[-1] + w)
    col_centers = [l + w / 2 for l, w in zip(col_lefts, col_widths)]

    # --- Table Header Bar ---
    cursor_in = fig_h - top_block_in
    header_h = dh(header_in)
    header_top = yn(cursor_in)
    header_bot = header_top - header_h

    header_box = FancyBboxPatch(
        (left_margin, header_bot),
        table_w,
        header_h,
        boxstyle="round,pad=0.0,rounding_size=0.004",
        facecolor=NAVY,
        edgecolor=NAVY,
        linewidth=0.0,
        zorder=2,
    )
    ax.add_patch(header_box)

    for idx, hdr in enumerate(headers):
        if idx == 0:
            ax.text(
                col_lefts[idx] + 0.008,
                header_bot + header_h / 2,
                hdr,
                ha="left",
                va="center",
                fontsize=13.0,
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
                fontsize=12.8,
                fontweight="bold",
                color=WHITE,
                linespacing=1.15,
                parse_math=False,
                zorder=3,
            )

    cursor_in -= header_in
    table_top_body = header_bot
    pill_h = dh(row_in * 0.74)

    # --- Stream Groups & Rows ---
    for s_idx, strm in enumerate(streams):
        # Stream band header
        s_h = dh(stream_in)
        s_top = yn(cursor_in)
        s_bot = s_top - s_h

        ax.add_patch(
            Rectangle(
                (left_margin, s_bot),
                table_w,
                s_h,
                facecolor=STREAM_BG,
                edgecolor=STREAM_BORDER,
                linewidth=0.7,
                zorder=2,
            )
        )
        # Left navy accent bar on stream header
        ax.add_patch(
            Rectangle(
                (left_margin, s_bot),
                0.005,
                s_h,
                facecolor=NAVY,
                edgecolor="none",
                zorder=2.5,
            )
        )
        ax.text(
            left_margin + 0.012,
            (s_top + s_bot) / 2,
            strm["label"],
            ha="left",
            va="center",
            fontsize=13.0,
            fontweight="bold",
            color=NAVY,
            parse_math=False,
            zorder=3,
        )
        cursor_in -= stream_in

        for r_idx, raw_row in enumerate(strm["rows"]):
            row = _normalize_row(raw_row)
            r_h = dh(row_in)
            y_top = yn(cursor_in)
            y_bot = y_top - r_h
            y_mid = (y_top + y_bot) / 2

            bg_color = WHITE if r_idx % 2 == 0 else STRIPE
            ax.add_patch(
                Rectangle(
                    (left_margin, y_bot),
                    table_w,
                    r_h,
                    facecolor=bg_color,
                    edgecolor="none",
                    zorder=1.5,
                )
            )
            ax.plot(
                [left_margin, right_margin],
                [y_bot, y_bot],
                color=ROW_DIVIDER,
                linewidth=0.75,
                zorder=2,
            )

            # Col 0: Occupation label + optional orange Pilot star
            occ_x = col_lefts[0] + 0.008
            occ_text = row["occ"]
            txt_obj = ax.text(
                occ_x,
                y_mid,
                occ_text,
                ha="left",
                va="center",
                fontsize=13.0,
                fontweight="bold",
                color=NAVY if row["pilot"] else INK,
                linespacing=1.15,
                parse_math=False,
                zorder=3,
            )
            if row["pilot"]:
                fig.canvas.draw()
                renderer = fig.canvas.get_renderer()
                bbox = txt_obj.get_window_extent(renderer=renderer)
                inv = ax.transData.inverted()
                data_bbox = inv.transform([[bbox.x0, bbox.y0], [bbox.x1, bbox.y1]])
                star_x = min(data_bbox[1][0] + 0.004, col_lefts[1] - 0.018)
                ax.text(
                    star_x,
                    y_mid,
                    "\u2605",
                    ha="left",
                    va="center",
                    fontsize=14.0,
                    fontweight="bold",
                    color=ORANGE,
                    parse_math=False,
                    zorder=3,
                )

            # Cols 1..7
            for c_offset, (val, tone) in enumerate(row["cells"]):
                c_idx = c_offset + 1
                cx = col_centers[c_idx]
                cw = col_widths[c_idx]
                if tone is not None:
                    pill_w = cw * 0.92
                    draw_pill(ax, cx, y_mid, pill_w, pill_h, val, tone, fontsize=13.0)
                else:
                    color = INK if c_idx == 7 else "#334155"
                    weight = "bold" if c_idx == 7 else "normal"
                    ax.text(
                        cx,
                        y_mid,
                        val,
                        ha="center",
                        va="center",
                        fontsize=13.0,
                        fontweight=weight,
                        color=color,
                        linespacing=1.12,
                        parse_math=False,
                        zorder=3,
                    )

            cursor_in -= row_in

    table_bot = yn(cursor_in)
    # Outer border around table body
    ax.add_patch(
        Rectangle(
            (left_margin, table_bot),
            table_w,
            table_top_body - table_bot,
            facecolor="none",
            edgecolor=BORDER,
            linewidth=0.9,
            zorder=2.5,
        )
    )

    # --- Compact Bottom Badge Legend ---
    leg_y = yn(1.06)
    leg_h = dh(0.34)
    x_cursor = left_margin

    ax.text(
        x_cursor,
        leg_y,
        "Legend:",
        ha="left",
        va="center",
        fontsize=13.0,
        fontweight="bold",
        color=NAVY,
        parse_math=False,
    )
    x_cursor += 0.092

    draw_pill(ax, x_cursor + 0.054, leg_y, 0.108, leg_h, "Advantage", "green", fontsize=12.8)
    ax.text(
        x_cursor + 0.116,
        leg_y,
        "Fast-track",
        ha="left",
        va="center",
        fontsize=12.8,
        color=INK,
        parse_math=False,
    )
    x_cursor += 0.222

    draw_pill(ax, x_cursor + 0.056, leg_y, 0.112, leg_h, "Constraint", "amber", fontsize=12.8)
    ax.text(
        x_cursor + 0.120,
        leg_y,
        "Fee / cond.",
        ha="left",
        va="center",
        fontsize=12.8,
        color=INK,
        parse_math=False,
    )
    x_cursor += 0.236

    draw_pill(ax, x_cursor + 0.056, leg_y, 0.112, leg_h, "Visa Route", "blue", fontsize=12.8)
    ax.text(
        x_cursor + 0.120,
        leg_y,
        "Pathway",
        ha="left",
        va="center",
        fontsize=12.8,
        color=INK,
        parse_math=False,
    )
    x_cursor += 0.218

    ax.text(
        x_cursor,
        leg_y,
        "\u2605",
        ha="left",
        va="center",
        fontsize=14.0,
        fontweight="bold",
        color=ORANGE,
        parse_math=False,
    )
    ax.text(
        x_cursor + 0.025,
        leg_y,
        "2027 Pilot",
        ha="left",
        va="center",
        fontsize=12.8,
        fontweight="bold",
        color=ORANGE,
        parse_math=False,
    )

    # --- Footnote & Source Line ---
    ax.plot([left_margin, right_margin], [yn(0.78), yn(0.78)], color=RULE, linewidth=0.8, zorder=2)
    fig.text(
        left_margin,
        yn(0.60),
        data["footnote"],
        ha="left",
        va="center",
        fontsize=12.8,
        color=MUTED_GREY,
        parse_math=False,
    )
    fig.text(
        left_margin,
        yn(0.28),
        data["source"],
        ha="left",
        va="center",
        fontsize=12.8,
        color=MUTED_GREY,
        linespacing=1.18,
        parse_math=False,
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=300, facecolor=WHITE)
    plt.close(fig)
    print(f"Saved {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    build_figure(root, root / "figures" / "fig_new_access_scorecard.png")
