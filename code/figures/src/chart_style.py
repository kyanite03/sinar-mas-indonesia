"""Report house style: palette, typography, axis styling, titles, source lines and saving.

Every chart (gen_charts.py) and pathway flowchart (gen_flowcharts.py) imports this module, so a
colour or font change made here reaches every figure.

Rules carried by this module
  * Palette: exact hex codes below. ORANGE marks at most ONE item per figure.
  * Font: Arial. On Linux without Arial the first available metric-compatible fallback is used
    (Liberation Sans, Arimo, Helvetica), then DejaVu Sans. DejaVu is wider than Arial, so layouts
    that fit in DejaVu also fit in Arial on Windows / Positron.
  * Output: 300 dpi PNG (+ optional SVG, with deterministic ids), white background.
  * Variants: "report" = title, subtitle and source line drawn in the image;
              "deck"   = no title or source (the slide page carries them).
"""
from __future__ import annotations

import os
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

# ----------------------------------------------------------------------------- palette
NAVY = "#0E3D7E"        # titles, headers, primary structural accents
BLUE = "#257DE0"        # standard bars, visa-route boxes
ORANGE = "#F47230"      # the ONE highlight per figure
AQUA = "#00B894"        # third category only when needed
YELLOW = "#F2A600"      # fourth category only when needed
INK = "#191919"         # body text
GREY = "#666666"        # secondary text, axis labels, source lines
PALE = "#B3B3B3"        # pale axis / border
BORDER = "#D9D9D9"      # bottom spine, box borders
RULE = "#E6E6E6"        # gridlines and rules
FILL = "#F2F2F2"        # neutral box fill
PALE_BLUE = "#BBD5F5"   # pale blue fill / secondary series
WHITE = "#FFFFFF"

# RTO partner tiers (report 2.3.4), house colours only: Figs 2.9-2.11 and docs/RTO_offshore_footprint.html.
# Checked with the dataviz palette validator: colour-blind and normal-vision separation pass for every pair
# on white and on the map sea. AQUA and YELLOW are too pale for text, so tier labels use TIER_TEXT.
TIER = {1: NAVY, 2: BLUE, 3: AQUA, 4: GREY, 5: YELLOW}
TIER_TEXT = {1: NAVY, 2: BLUE, 3: GREY, 4: GREY, 5: GREY}

PALETTE = dict(NAVY=NAVY, BLUE=BLUE, ORANGE=ORANGE, AQUA=AQUA, YELLOW=YELLOW, INK=INK, GREY=GREY,
               PALE=PALE, BORDER=BORDER, RULE=RULE, FILL=FILL, PALE_BLUE=PALE_BLUE, WHITE=WHITE)

# ----------------------------------------------------------------------------- geometry
MM = 1 / 25.4                    # inches per millimetre
TEXT_WIDTH_MM = 170.0            # A4 report text width
DPI = 300
PT_TO_MM = 25.4 / 72             # 1 pt in mm

FONT_PREFERENCE = ["Arial", "Liberation Sans", "Arimo", "Helvetica", "Nimbus Sans", "DejaVu Sans"]


def resolve_font() -> str:
    """Return the first installed family in FONT_PREFERENCE (Arial on Windows)."""
    installed = {f.name for f in fm.fontManager.ttflist}
    for fam in FONT_PREFERENCE:
        if fam in installed:
            return fam
    return "DejaVu Sans"


FONT = resolve_font()


def setup() -> str:
    """Apply the house rcParams. Returns the font family actually used."""
    plt.rcdefaults()
    plt.rcParams.update({
        "font.family": FONT,
        "font.size": 9,
        "text.color": INK,
        "axes.edgecolor": BORDER,
        "axes.labelcolor": GREY,
        "axes.labelsize": 8.5,
        "axes.titlesize": 11,
        "axes.facecolor": WHITE,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.axisbelow": True,
        "xtick.color": GREY,
        "ytick.color": INK,
        "xtick.labelsize": 8,
        "ytick.labelsize": 8.5,
        "grid.color": RULE,
        "grid.linewidth": 0.6,
        "figure.facecolor": WHITE,
        "savefig.facecolor": WHITE,
        "savefig.dpi": DPI,
        "svg.hashsalt": "report-fig",      # deterministic SVG ids
        "svg.fonttype": "none",         # keep SVG text editable
        "legend.frameon": False,
        "legend.fontsize": 8,
    })
    return FONT


def style_axes(ax, value_axis: str = "x") -> None:
    """Report axis style: no top/right/left spines, pale bottom spine, gridlines on the value axis only,
    no tick marks on the category axis."""
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_visible(True)
    ax.spines["bottom"].set_color(BORDER)
    ax.spines["bottom"].set_linewidth(0.8)
    if value_axis == "x":           # horizontal bars: categories on y
        ax.xaxis.grid(True)
        ax.yaxis.grid(False)
        ax.tick_params(axis="y", length=0, pad=4)
        ax.tick_params(axis="x", length=3, color=BORDER, width=0.6)
    else:                            # vertical bars / lines: categories on x
        ax.yaxis.grid(True)
        ax.xaxis.grid(False)
        ax.tick_params(axis="x", length=0, pad=4)
        ax.tick_params(axis="y", length=0)


def thousands(x, _pos=None) -> str:
    return f"{x:,.0f}"


def wrap(text: str, width: int) -> str:
    return "\n".join(textwrap.wrap(text, width)) if text else ""


# ----------------------------------------------------------------------------- titles / footers
TITLE_PT, SUB_PT, SOURCE_PT = 11, 8, 6.5


def frame_figure(fig, variant: str, title: str = "", subtitle: str = "", source: str = "",
                 left_in: float = 0.08) -> tuple[float, float]:
    """Draw the report title block and bottom source line (report variant only).

    Returns (bottom, top) figure fractions available for the plot area, to pass to tight_layout(rect=...).
    """
    h = fig.get_figheight()
    w = fig.get_figwidth()
    if variant != "report":
        return 0.0, 1.0
    top_in = 0.06
    y = 1 - top_in / h
    if title:
        ttl = wrap(title, int(w * 10.5))
        fig.text(left_in / w, y, ttl, ha="left", va="top", fontsize=TITLE_PT, fontweight="bold",
                 color=NAVY, linespacing=1.25, parse_math=False)
        y -= (TITLE_PT * 1.3 * (ttl.count("\n") + 1) / 72) / h
    if subtitle:
        sub = wrap(subtitle, int(w * 15.5))
        fig.text(left_in / w, y, sub, ha="left", va="top", fontsize=SUB_PT, color=GREY,
                 linespacing=1.3, parse_math=False)
        y -= (SUB_PT * 1.3 * (sub.count("\n") + 1) / 72) / h
    top = y - 0.08 / h
    bottom = 0.0
    if source:
        src = wrap(source, int(w * 21))
        n = src.count("\n") + 1
        src_h = (SOURCE_PT * 1.3 * n / 72 + 0.10) / h
        fig.add_artist(plt.Line2D([left_in / w, 1 - 0.05 / w], [src_h + 0.03 / h] * 2,
                                  transform=fig.transFigure, color=RULE, lw=0.6))
        fig.text(left_in / w, 0.05 / h, src, ha="left", va="bottom", fontsize=SOURCE_PT, color=GREY,
                 linespacing=1.3, parse_math=False)
        bottom = src_h + 0.07 / h
    return bottom, top


def save(fig, out_base: Path, svg: bool = True) -> list[Path]:
    """Save <out_base>.png at 300 dpi (and .svg). Returns the files written."""
    out_base = Path(out_base)
    out_base.parent.mkdir(parents=True, exist_ok=True)
    written = []
    png = out_base.with_suffix(".png")
    fig.savefig(png, dpi=DPI, metadata={"Software": None})
    written.append(png)
    if svg:
        s = out_base.with_suffix(".svg")
        fig.savefig(s, metadata={"Date": None, "Creator": None})
        written.append(s)
    plt.close(fig)
    return written


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def default_out() -> Path:
    return Path(os.environ.get("REPORT_FIG_OUT", repo_root() / "figures" / "corridor"))
