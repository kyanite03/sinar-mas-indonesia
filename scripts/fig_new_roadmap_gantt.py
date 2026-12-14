"""Generate figures/fig_new_roadmap_gantt.png: Conditional-Go 2026-2029 roadmap & gates."""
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
    root = Path(__file__).resolve().parents[1]
    out_path = root / "figures" / "fig_new_roadmap_gantt.png"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    fig = plt.figure(figsize=(12.6, 6.2), dpi=300)
    # Axes positioned for crisp y-labels on left, top year bands, bottom quarters & source
    ax = fig.add_axes([0.155, 0.125, 0.820, 0.720])

    # Header
    fig.text(
        0.022, 0.962,
        "Conditional-Go roadmap: three pre-capital gates before 2027 pilot enrolment and 2029 scale-up",
        fontsize=12.6, fontweight="bold", color=NAVY, ha="left", va="top", parse_math=False,
    )
    fig.text(
        0.022, 0.916,
        "Phased 2026–2029 execution timeline from Wave 1 employer LOIs to 145–280/yr Pilot-3 scale (plus Wave 2/3 trade upside)",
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
        ("3 Pre-Capital Gates\n(Go / No-Go)", 3.0, 4.0),
        ("2027 Cohort 1 Enrolment\n(50 trainees)", 2.0, 3.0),
        ("12-Mo Formal Payroll\nTrack (Trades)", 1.0, 2.0),
        ("First Arrivals →\n2029 Scale-Up", 0.0, 1.0),
    ]
    ax.set_ylim(0.0, 6.72)

    # Alternating lane shading & horizontal dividers
    for idx, (label, y0, y1) in enumerate(lanes):
        bg = STRIPE if idx % 2 == 0 else WHITE
        ax.axhspan(y0, y1, color=bg, zorder=0)
        ax.plot([0, 37], [y0, y0], color=RULE, lw=0.8, zorder=1)
    ax.plot([0, 37], [6.0, 6.0], color=BORDER, lw=0.9, zorder=2)

    # Top year bands (y = 6.32 to 6.68), leaving [6.00, 6.30] as a clean header strip for Gate callout
    year_bands = [
        (0, 1, "'26", PALE_BLUE, NAVY),
        (1, 13, "2027", NAVY, WHITE),
        (13, 25, "2028", "#2B4C7E", WHITE),
        (25, 37, "2029", NAVY, WHITE),
    ]
    for x0, x1, ytxt, fcol, tcol in year_bands:
        rect = mpatches.Rectangle((x0, 6.32), x1 - x0, 0.36, facecolor=fcol, edgecolor=WHITE, linewidth=1.0, zorder=3)
        ax.add_patch(rect)
        ax.text((x0 + x1) / 2, 6.50, ytxt, color=tcol, fontsize=8.8, fontweight="bold",
                ha="center", va="center", zorder=4, parse_math=False)

    # Quarterly vertical gridlines (Q1 '27 .. Q4 '29)
    q_starts = [1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31, 34, 37]
    for qx in q_starts:
        is_year = qx in (1, 13, 25, 37)
        ax.plot([qx, qx], [0.0, 6.0], color=BORDER if is_year else RULE,
                lw=0.9 if is_year else 0.65, ls="-" if is_year else ":", zorder=1)

    # Vertical Pre-Capital Gate line at Jun '27 (x = 7.0) — behind bars (zorder=4) and labels (zorder=6)
    ax.plot([7.0, 7.0], [0.0, 6.15], color=ORANGE, lw=1.4, ls="--", zorder=2)
    ax.text(7.0, 6.16, "Pre-Capital Gate (Jun '27)", color=ORANGE, fontsize=7.6, fontweight="bold",
            ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFF7ED", edgecolor=ORANGE, linewidth=0.8),
            zorder=7, parse_math=False)

    def draw_bar(x0: float, x1: float, y: float, h: float, color: str,
                 label: str = "", label_pos: str = "right", text_color: str = INK,
                 lane_bg: str = WHITE, edge: str = WHITE, lw: float = 0.6, fontsize: float = 7.9) -> None:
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
            ax.text(x1 + 0.35, y, label, color=text_color, fontsize=fontsize, fontweight="bold",
                    ha="left", va="center", linespacing=1.12,
                    bbox=dict(boxstyle="round,pad=0.14", facecolor=lane_bg, edgecolor="none", alpha=1.0),
                    zorder=6, parse_math=False)

    # Lane 1 (y: 5.0..6.0, bg=STRIPE): Wave 1-3 Employer Outreach (3 sub-rows)
    draw_bar(0, 3, 5.76, 0.20, ORANGE, "Wave 1 (6 anchors, Dec '26–Feb '27)",
             label_pos="right", text_color=INK, lane_bg=STRIPE, fontsize=7.7)
    draw_bar(3, 7, 5.49, 0.20, BLUE, "Wave 2 (Care, Hosp., Dec '26 Trades, Mar–Jun '27)",
             label_pos="right", text_color=INK, lane_bg=STRIPE, fontsize=7.7)
    draw_bar(7, 19, 5.21, 0.20, LIGHT_BLUE, "Wave 3 (OEM Mechanics & DAMAs, Jul '27–Jun '28)",
             label_pos="right", text_color=INK, lane_bg=STRIPE, fontsize=7.7)

    # Lane 2 (y: 4.0..5.0, bg=WHITE): RTO / P3MI / Bank Signing (2 sub-rows)
    draw_bar(0, 4, 4.68, 0.26, NAVY, "RTO Commercial & D-HUB Legal (Dec '26–Mar '27)",
             label_pos="right", text_color=INK, lane_bg=WHITE, fontsize=7.9)
    draw_bar(1, 7, 4.32, 0.26, SLATE, "P3MI 6-Pt DD & Bank Sinarmas Setup (Jan–Jun '27)",
             label_pos="right", text_color=INK, lane_bg=WHITE, fontsize=7.9)

    # Lane 3 (y: 3.0..4.0, bg=STRIPE): 3 Pre-Capital Gates (Go / No-Go)
    ax.plot([0.5, 36.5], [3.50, 3.50], color=BORDER, lw=1.0, ls="--", zorder=2)
    ax.plot([0.5, 7.0], [3.50, 3.50], color=ORANGE, lw=1.3, ls="--", zorder=3)

    gates = [
        (2.8, 3.50, 95),
        (5.5, 3.50, 95),
        (7.0, 3.50, 120),
    ]
    for gx, gy, gs in gates:
        ax.scatter([gx], [gy], marker="D", s=gs, facecolor=ORANGE, edgecolor=WHITE, linewidth=1.4, zorder=6)

    # Staggered gate callouts with zero overlap
    # G1 above-left
    ax.annotate(
        "G1 (Feb '27): 6 Wave-1 LOIs & WTP",
        xy=(2.8, 3.57), xytext=(0.35, 3.80),
        ha="left", va="center", fontsize=7.7, fontweight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.20", facecolor=WHITE, edgecolor=ORANGE, linewidth=0.8),
        arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.9, connectionstyle="arc3,rad=-0.12"),
        zorder=7,
    )
    # G2 below-left
    ax.annotate(
        "G2 (May '27): Signed RTO, P3MI & SM Payroll",
        xy=(5.5, 3.43), xytext=(0.35, 3.20),
        ha="left", va="center", fontsize=7.7, fontweight="bold", color=NAVY,
        bbox=dict(boxstyle="round,pad=0.20", facecolor=WHITE, edgecolor=ORANGE, linewidth=0.8),
        arrowprops=dict(arrowstyle="-", color=ORANGE, lw=0.9, connectionstyle="arc3,rad=0.12"),
        zorder=7,
    )
    # G3 cleanly to the right of x=7.0
    ax.annotate(
        "G3 (Jun '27): Phase 2 Financial Gate",
        xy=(7.22, 3.50), xytext=(8.0, 3.50),
        ha="left", va="center", fontsize=8.0, fontweight="bold", color=ORANGE,
        bbox=dict(boxstyle="round,pad=0.24", facecolor=WHITE, edgecolor=ORANGE, linewidth=1.0),
        arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.1),
        zorder=7,
    )

    # Lane 4 (y: 2.0..3.0, bg=WHITE): 2027 Cohort 1 Enrolment (50 trainees)
    draw_bar(7, 13, 2.68, 0.26, TEAL, "Care (20): CHC33021 + 120h + IELTS (Jul–Dec '27)",
             label_pos="right", text_color=INK, lane_bg=WHITE, fontsize=7.9)
    draw_bar(7, 16, 2.32, 0.26, BLUE, "Hosp. (15) & Welding (15): Cert III / RPL + IELTS (Jul '27–Mar '28)",
             label_pos="right", text_color=INK, lane_bg=WHITE, fontsize=7.9)

    # Lane 5 (y: 1.0..2.0, bg=STRIPE): 12-Mo Formal Payroll Track (Trades)
    draw_bar(10, 22, 1.50, 0.38, AMBER, "Sinar Mas / Hotel Sites\n(12-mo payroll + BPJS, Oct '27–Oct '28)",
             label_pos="inside", text_color=WHITE, lane_bg=STRIPE, fontsize=7.8)

    # Lane 6 (y: 0.0..1.0, bg=WHITE): First Arrivals -> 2029 Scale-Up
    draw_bar(11, 25, 0.70, 0.28, NAVY, "First Arrivals (Care late '27; Trades/Hosp '28)",
             label_pos="inside", text_color=WHITE, lane_bg=WHITE, fontsize=7.8)
    draw_bar(25, 37, 0.28, 0.30, ORANGE, "2029 Scale-Up: 145–280/yr (Pilot 3)",
             label_pos="inside", text_color=WHITE, lane_bg=WHITE, fontsize=8.0)
    # Clean upside note pointing into the 2029 Scale-Up bar
    ax.annotate(
        "+45–95/yr Wave 2/3 upside → 190–375/yr",
        xy=(24.85, 0.28), xytext=(24.1, 0.28),
        ha="right", va="center", fontsize=7.7, fontweight="bold", color=ORANGE,
        bbox=dict(boxstyle="round,pad=0.18", facecolor="#FFF7ED", edgecolor=ORANGE, linewidth=0.75),
        arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.0),
        zorder=7,
    )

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
        "Source: LLV Feasibility Study Go-to-Market Roadmap (§4.1–§4.7; Executive Summary Conditional-Go Gates). "
        "2029 scale-up ranges reflect indicative employer capacity.",
        fontsize=7.3, color=GREY, ha="left", va="bottom", parse_math=False,
    )

    fig.savefig(out_path, dpi=300, metadata={"Software": None})
    plt.close(fig)
    print(f"Wrote {out_path} ({out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
