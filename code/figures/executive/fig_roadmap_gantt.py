"""Generate figures/executive/fig_roadmap_gantt.png: 2026-2029 roadmap & staged checks."""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.patches as mpatches  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

# Critical: prevent any $...$ tokens from being parsed as LaTeX math
plt.rcParams["text.parse_math"] = False

# Palette
NAVY = "#1B365D"
ORANGE = "#E06A2B"
BLUE = "#257DE0"
LIGHT_BLUE = "#60A5FA"
PALE_BLUE = "#DBEAFE"
TEAL = "#0F766E"
AMBER = "#D97706"
SLATE = "#475569"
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
        "font.size": 8.8,
        "text.color": INK,
        "axes.facecolor": WHITE,
        "figure.facecolor": WHITE,
        "savefig.facecolor": WHITE,
        "savefig.dpi": 300,
    })


def main() -> None:
    setup_rc()
    root = Path(__file__).resolve().parents[3]
    out_path = root / "figures" / "executive", "fig_roadmap_gantt.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fig = plt.figure(figsize=(12.6, 6.2), dpi=300)
    # Axes positioned for crisp y-labels on left, top year bands, bottom quarters & source
    ax = fig.add_axes([0.155, 0.125, 0.820, 0.720])

    # Header
    fig.text(
        0.022, 0.962,
        "Roadmap: three staged checks before 2027 pilot enrolment and 2029 scale-up",
        fontsize=12.6, fontweight="bold", color=NAVY, ha="left", va="top", parse_math=False,
    )
    fig.text(
        0.022, 0.916,
        "Phased 2027–2029 execution timeline from Wave 1 employer outreach to indicative 80–304/yr (Base 155) 2029 scale",
        fontsize=9.1, color=GREY, ha="left", va="top", parse_math=False,
    )
    fig.add_artist(plt.Line2D([0.022, 0.978], [0.884, 0.884], transform=fig.transFigure, color=RULE, lw=0.9))

    # Timeline coordinate system: 0 = Dec 2026 start, 37 = Dec 2029 end
    ax.set_xlim(0, 37)
    # Swimlanes (bottom=0 to top=6.35; top [6.0, 6.38] holds year bands)
    # Lane y-ranges (height = 1.0 each except slightly tuned spacing)
    lanes = [
        ("Wave 1–3 Employer\nOutreach", 5.0, 6.0),
        ("RTO / P3MI /\nBank Signing", 4.0, 5.0),
        ("Three Staged\nChecks (2027)", 3.0, 4.0),
        ("2027 Cohort 1 Enrolment\n(50 places)", 2.0, 3.0),
        ("2028 Trainee-Pathway\nTrack (Optional)", 1.0, 2.0),
        ("First Arrivals →\n2029 Scale-Up", 0.0, 1.0),
    ]
    ax.set_ylim(0.0, 6.46)

    # Alternating lane shading & horizontal dividers
    for idx, (label, y0, y1) in enumerate(lanes):
        bg = STRIPE if idx % 2 == 0 else WHITE
        ax.axhspan(y0, y1, color=bg, zorder=0)
        ax.plot([0, 37], [y0, y0], color=RULE, lw=0.8, zorder=1)
    ax.plot([0, 37], [6.0, 6.0], color=BORDER, lw=0.9, zorder=2)

    # Top year bands (y = 6.06 to 6.42)
    year_bands = [
        (0, 1, "'26", PALE_BLUE, NAVY),
        (1, 13, "2027", NAVY, WHITE),
        (13, 25, "2028", "#2B4C7E", WHITE),
        (25, 37, "2029", NAVY, WHITE),
    ]
    for x0, x1, ytxt, fcol, tcol in year_bands:
        rect = mpatches.Rectangle((x0, 6.06), x1 - x0, 0.36, facecolor=fcol, edgecolor=WHITE, linewidth=1.0, zorder=3)
        ax.add_patch(rect)
        ax.text((x0 + x1) / 2, 6.24, ytxt, color=tcol, fontsize=8.8, fontweight="bold",
                ha="center", va="center", zorder=4, parse_math=False)

    # Quarterly vertical gridlines (Q1 '27 .. Q4 '29)
    q_starts = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37]
    for qx in q_starts:
        is_year = qx in (1, 13, 25, 37)
        ax.plot([qx, qx], [0.0, 6.0], color=BORDER if is_year else RULE,
                lw=0.9 if is_year else 0.65, ls="-" if is_year else ":", zorder=1)

    # Vertical Check 3 line at Aug '27 (x = 8.5) — behind bars (zorder=4) and labels (zorder=6)
    ax.plot([8.5, 8.5], [0.0, 6.0], color=ORANGE, lw=1.4, ls="--", zorder=2)

    def draw_bar(x0: float, x1: float, y: float, h: float, color: str,
                 label: str = "", label_pos: str = "right", text_color: str = INK,
                 lane_bg: str = WHITE, edge: str = WHITE, lw: float = 0.6, fontsize: float = 7.9,
                 label_x: float | None = None) -> None:
        rect = mpatches.FancyBboxPatch(
            (x0, y - h / 2), x1 - x0, h,
            boxstyle="round,pad=0.0,rounding_size=0.05",
            facecolor=color, edgecolor=edge, linewidth=lw, zorder=4,
        )
        ax.add_patch(rect)
        if not label:
            return
        if label_pos == "inside":
            ax.text((x0 + x1) / 2, y, label, color=text_color, fontsize=fontsize, fontweight="bold",
                    ha="center", va="center", linespacing=1.12, zorder=6, parse_math=False)
        elif label_pos == "right":
            lx = label_x if label_x is not None else (x1 + 0.35)
            ax.text(lx, y, label, color=text_color, fontsize=fontsize, fontweight="bold",
                    ha="left", va="center", linespacing=1.12,
                    bbox=dict(boxstyle="round,pad=0.14", facecolor=lane_bg, edgecolor="none", alpha=1.0),
                    zorder=6, parse_math=False)

    # Lane 1 (y: 5.0..6.0, bg=STRIPE): Wave 1-3 Employer Outreach (3 sub-rows)
    draw_bar(2, 5, 5.76, 0.20, ORANGE, "Wave 1 (6 anchors, Feb–Apr '27)",
             label_pos="right", text_color=INK, lane_bg=STRIPE, fontsize=7.7)
    draw_bar(5, 9, 5.49, 0.20, BLUE, "Wave 2 (Care, Kitchen, Trades, May–Aug '27)",
             label_pos="right", text_color=INK, lane_bg=STRIPE, fontsize=7.7)
    draw_bar(9, 20, 5.21, 0.20, LIGHT_BLUE, "Wave 3 (OEM Mechanics & DAMAs, Sep '27–Jul '28)",
             label_pos="right", text_color=INK, lane_bg=STRIPE, fontsize=7.7)

    # Lane 2 (y: 4.0..5.0, bg=WHITE): RTO / P3MI / Bank Signing (2 sub-rows; labels start cleanly right of x=8.5 Check 3 line)
    draw_bar(1, 7.5, 4.68, 0.26, NAVY, "RTO Commercial & D-HUB Legal (Jan–Jul '27)",
             label_pos="right", text_color=INK, lane_bg=WHITE, fontsize=7.9, label_x=8.85)
    draw_bar(2, 7.5, 4.32, 0.26, SLATE, "P3MI 6-Pt DD & Bank Setup (Feb–Jul '27)",
             label_pos="right", text_color=INK, lane_bg=WHITE, fontsize=7.9, label_x=8.85)

    # Lane 3 (y: 3.0..4.0, bg=STRIPE): three staged checks
    ax.plot([0.5, 36.5], [3.50, 3.50], color=BORDER, lw=1.0, ls="--", zorder=2)
    ax.plot([0.5, 8.5], [3.50, 3.50], color=ORANGE, lw=1.3, ls="--", zorder=3)

    checks = [
        (4.5, 3.50, 95),
        (7.5, 3.50, 95),
        (8.5, 3.50, 120),
    ]
    for cx, cy, cs in checks:
        ax.scatter([cx], [cy], marker="D", s=cs, facecolor=ORANGE, edgecolor=WHITE, linewidth=1.4, zorder=6)

    # Staggered check callouts: Check 1 & 2 stay well left of the x=8.5 vertical dashed line;
    # single Check 3 callout sits cleanly to the right of x=8.5.
    ax.annotate(
        "Check 1 (Apr '27):\nEmployer commitment",
        xy=(4.5, 3.57), xytext=(0.25, 3.76),
        ha="left", va="center", fontsize=7.4, fontweight="bold", color=NAVY, linespacing=1.10,
        bbox=dict(boxstyle="round,pad=0.18", facecolor=WHITE, edgecolor=ORANGE, linewidth=0.8),
        arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.9, connectionstyle="arc3,rad=-0.10"),
        zorder=7,
    )
    ax.annotate(
        "Check 2 (Jul '27):\nDelivery partners",
        xy=(7.5, 3.43), xytext=(2.60, 3.24),
        ha="left", va="center", fontsize=7.4, fontweight="bold", color=NAVY, linespacing=1.10,
        bbox=dict(boxstyle="round,pad=0.18", facecolor=WHITE, edgecolor=ORANGE, linewidth=0.8),
        arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.9, connectionstyle="arc3,rad=0.10"),
        zorder=7,
    )
    ax.annotate(
        "Check 3 (Aug '27): Pilot funding confirmation",
        xy=(8.75, 3.50), xytext=(9.40, 3.50),
        ha="left", va="center", fontsize=7.9, fontweight="bold", color=ORANGE,
        bbox=dict(boxstyle="round,pad=0.24", facecolor="#FFF7ED", edgecolor=ORANGE, linewidth=1.0),
        arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.1),
        zorder=7,
    )

    # Lane 4 (y: 2.0..3.0, bg=WHITE): 2027 Cohort 1 Enrolment (50 places)
    draw_bar(9.0, 15.0, 2.68, 0.26, TEAL, "Care (20): CHC33021 + 120h + IELTS (Sep '27–Feb '28)",
             label_pos="right", text_color=INK, lane_bg=WHITE, fontsize=7.7)
    draw_bar(9.0, 18.0, 2.32, 0.26, BLUE, "Kitchen (15) & Welding (15, Experienced): Cert III / RPL + IELTS (Sep '27–May '28)",
             label_pos="right", text_color=INK, lane_bg=WHITE, fontsize=7.5)

    # Lane 5 (y: 1.0..2.0, bg=STRIPE): 2028 Trainee-Pathway Track (Optional)
    draw_bar(13.0, 25.0, 1.50, 0.40, AMBER, "Partner Local Sites (12-mo payroll + BPJS)\nJan–Dec '28; feeds 2029+ arrivals",
             label_pos="inside", text_color=WHITE, lane_bg=STRIPE, fontsize=7.5)

    # Lane 6 (y: 0.0..1.0, bg=WHITE): First Arrivals (Q2–Q4 '28 after ~3-mo assessment & visa) -> 2029 Scale-Up
    draw_bar(17.5, 25.0, 0.70, 0.28, NAVY, "First Arrivals (Q2–Q4 '28)",
             label_pos="inside", text_color=WHITE, lane_bg=WHITE, fontsize=7.5)
    ax.text(25.35, 0.70, "Care May/Jun '28; Exp. Kitchen & Welding Q3–Q4 '28",
            color=INK, fontsize=7.4, fontweight="bold", ha="left", va="center",
            bbox=dict(boxstyle="round,pad=0.14", facecolor=WHITE, edgecolor="none", alpha=1.0),
            zorder=6, parse_math=False)
    draw_bar(25.0, 37.0, 0.28, 0.30, ORANGE, "2029 Scale-Up: 80–304/yr (Base 155)",
             label_pos="inside", text_color=WHITE, lane_bg=WHITE, fontsize=8.0)

    # Y-axis lane labels
    y_centers = [(y0 + y1) / 2 for _, y0, y1 in lanes]
    y_labels = [lbl for lbl, _, _ in lanes]
    ax.set_yticks(y_centers)
    ax.set_yticklabels(y_labels, fontsize=8.7, fontweight="bold", color=INK)
    ax.tick_params(axis="y", length=0, pad=8)

    # X-axis quarterly ticks centered in each quarter + Dec '26
    q_centers = [0.5, 2.5, 5.5, 8.5, 11.5, 14.5, 17.5, 20.5, 23.5, 26.5, 29.5, 32.5, 35.5]
    q_labels = [
        "Dec\n'26", "Q1\n'27", "Q2\n'27", "Q3\n'27", "Q4\n'27",
        "Q1\n'28", "Q2\n'28", "Q3\n'28", "Q4\n'28",
        "Q1\n'29", "Q2\n'29", "Q3\n'29", "Q4\n'29",
    ]
    ax.set_xticks(q_centers)
    ax.set_xticklabels(q_labels, fontsize=7.6, color=GREY, linespacing=1.1)
    ax.tick_params(axis="x", length=0, pad=5)

    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(BORDER)
    ax.spines["bottom"].set_linewidth(0.9)

    # Bottom rule & source line
    fig.add_artist(plt.Line2D([0.022, 0.978], [0.052, 0.052], transform=fig.transFigure, color=RULE, lw=0.7))
    fig.text(
        0.022, 0.022,
        "Source: BSD City Talent Hub Feasibility Study Roadmap (§4.1–§4.6; Executive Summary). "
        "2029 scale-up ranges are indicative.",
        fontsize=7.3, color=GREY, ha="left", va="bottom", parse_math=False,
    )

    fig.savefig(out_path, dpi=300, metadata={"Software": None})
    plt.close(fig)
    print(f"Wrote {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
