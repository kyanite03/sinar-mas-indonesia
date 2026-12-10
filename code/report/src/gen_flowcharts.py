#!/usr/bin/env python3
"""Reusable layout engine for the nine WS2 pathway flowcharts.

Driven entirely by code/report/src/flowcharts.yaml and styled with code/report/src/llv_style.py.
Every flowchart shares identical geometry (170 mm width, 300 dpi PNG + SVG,
10-stage left rail, grey steps, blue visa route, navy-outlined outcome,
ONE orange LLV advantage box, text-only employers).

Usage:
    python3 code/report/src/gen_flowcharts.py --variant report
    python3 code/report/src/gen_flowcharts.py --variant deck
    python3 code/report/src/gen_flowcharts.py --variant both   # default
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys
import textwrap

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import llv_style as st  # noqa: E402

# ----------------------------------------------------------------------------- geometry (in mm)
W_MM = st.TEXT_WIDTH_MM          # 170.0 mm
MARGIN_L = 2.0
LABEL_W = 30.0
BOX_X = MARGIN_L + LABEL_W + 3.0 # 35.0 mm
BOX_W = W_MM - BOX_X - 2.0       # 133.0 mm
CX = BOX_X + BOX_W / 2           # 101.5 mm
SPLIT_GAP = 4.0
HALF_W = (BOX_W - SPLIT_GAP) / 2 # 64.5 mm
LEFT_X = BOX_X
RIGHT_X = BOX_X + HALF_W + SPLIT_GAP

PT = st.PT_TO_MM
TITLE_FS = 9.0
SUB_FS = 7.2
SPLIT_TITLE_FS = 8.2
SPLIT_SUB_FS = 6.8
LABEL_FS = 6.8
OCC_FS = 9.5

BLUE_SUB = "#DCEBFA"
ORANGE_SUB = "#FFE4D6"
ARROW_COL = "#8C939A"


def wrap_lines(text: str, width: int) -> list[str]:
    return textwrap.wrap(text, width) if text else []


def measure_box(tl: list[str], sl: list[str], t_fs: float, s_fs: float, pad_v: float = 2.4) -> float:
    t_lh = t_fs * 1.28 * PT
    s_lh = s_fs * 1.28 * PT
    h = pad_v * 2 + len(tl) * t_lh
    if sl:
        h += 1.0 + len(sl) * s_lh
    return h


def resolve_row(row: dict, defaults: dict) -> dict:
    if "use" in row:
        d = defaults[row["use"]]
        return {**row, "style": "grey", "title": d["title"], "sub": d.get("sub", "")}
    return row


def render_flowchart(cfg: dict, defaults: dict, out_dir: Path, variant: str) -> list[Path]:
    rows = [resolve_row(r, defaults) for r in cfg["rows"]]

    # ---- measure every element in mm ----
    occ_lines = wrap_lines(cfg["occupation"], 56)
    occ_h = measure_box(occ_lines, [], OCC_FS, 0, pad_v=2.8)

    laid = []
    for r in rows:
        if r.get("kind") == "split":
            l_tl = wrap_lines(r["left"]["title"], 28)
            l_sl = wrap_lines(r["left"].get("sub", ""), 35)
            r_tl = wrap_lines(r["right"]["title"], 28)
            r_sl = wrap_lines(r["right"].get("sub", ""), 35)
            h = max(measure_box(l_tl, l_sl, SPLIT_TITLE_FS, SPLIT_SUB_FS),
                    measure_box(r_tl, r_sl, SPLIT_TITLE_FS, SPLIT_SUB_FS))
            laid.append((r["label"], "split", (l_tl, l_sl, r_tl, r_sl), h))
        else:
            tl = wrap_lines(r["title"], 56)
            sl = wrap_lines(r.get("sub", ""), 72)
            h = measure_box(tl, sl, TITLE_FS, SUB_FS)
            laid.append((r["label"], r.get("style", "grey"), (tl, sl), h))

    emp_lines = wrap_lines(cfg["employers"], 70)
    emp_h = max(8.0, len(emp_lines) * (SUB_FS * 1.35 * PT) + 4.0)

    # Header (report only) & footer (report only)
    header_h = 0.0
    title_lines = wrap_lines(cfg["title"], 70) if variant == "report" else []
    sub_lines = wrap_lines(cfg.get("subtitle", ""), 95) if variant == "report" else []
    if variant == "report":
        header_h = 3.0 + len(title_lines) * (11 * 1.3 * PT) + len(sub_lines) * (8 * 1.3 * PT) + 3.5

    src_lines = wrap_lines(cfg.get("source", ""), 105) if variant == "report" else []
    footer_h = (len(src_lines) * (6.5 * 1.3 * PT) + 5.0) if variant == "report" else 2.0

    gap = 4.2
    body_h = occ_h + sum(r[3] for r in laid) + gap * len(laid) + 3.5 + emp_h
    H_MM = header_h + body_h + footer_h + 2.0

    fig = plt.figure(figsize=(W_MM * st.MM, H_MM * st.MM), dpi=st.DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W_MM)
    ax.set_ylim(0, H_MM)
    ax.axis("off")

    def Y(ytop: float) -> float:
        return H_MM - ytop

    def draw_box(x: float, ytop: float, w: float, h: float, style: str):
        styles = {
            "navy": (st.NAVY, "none", 0.0),
            "grey": (st.FILL, st.BORDER, 0.4),
            "blue": (st.BLUE, "none", 0.0),
            "orange": (st.ORANGE, "none", 0.0),
            "outline": (st.FILL, st.NAVY, 1.3),
        }
        fc, ec, lw = styles[style]
        ax.add_patch(FancyBboxPatch(
            (x, Y(ytop + h)), w, h,
            boxstyle="round,pad=0,rounding_size=1.4",
            linewidth=lw, edgecolor=ec, facecolor=fc, zorder=2,
        ))

    def draw_label(txt: str, ytop: float, h: float):
        ax.text(MARGIN_L, Y(ytop + h / 2), txt, fontsize=LABEL_FS, fontweight="bold",
                color=st.NAVY, ha="left", va="center", linespacing=1.2, parse_math=False)

    def draw_text(x: float, w: float, ytop: float, h: float, tl: list[str], sl: list[str],
                  t_fs: float, s_fs: float, tc: str, sc: str):
        t_lh = t_fs * 1.28 * PT
        s_lh = s_fs * 1.28 * PT
        block = len(tl) * t_lh + (1.0 + len(sl) * s_lh if sl else 0.0)
        y = ytop + (h - block) / 2
        for ln in tl:
            ax.text(x + w / 2, Y(y + t_lh / 2), ln, fontsize=t_fs, fontweight="bold",
                    color=tc, ha="center", va="center", parse_math=False, zorder=3)
            y += t_lh
        if sl:
            y += 1.0
            for ln in sl:
                ax.text(x + w / 2, Y(y + s_lh / 2), ln, fontsize=s_fs, color=sc,
                        ha="center", va="center", parse_math=False, zorder=3)
                y += s_lh

    def arrow_down(x: float, y1: float, y2: float):
        ax.annotate("", xy=(x, Y(y2)), xytext=(x, Y(y1)),
                    arrowprops=dict(arrowstyle="-|>", color=ARROW_COL, lw=0.9,
                                    mutation_scale=7.5, shrinkA=0, shrinkB=0),
                    zorder=1)

    def split_elbows(x_from: float, y_from: float, xs_to: list[float], y_to: float):
        mid = (y_from + y_to) / 2
        ax.plot([x_from, x_from], [Y(y_from), Y(mid)], color=ARROW_COL, lw=0.9, zorder=1)
        ax.plot([min(xs_to), max(xs_to)], [Y(mid), Y(mid)], color=ARROW_COL, lw=0.9, zorder=1)
        for xt in xs_to:
            arrow_down(xt, mid, y_to)

    def merge_elbows(xs_from: list[float], y_from: float, x_to: float, y_to: float):
        mid = (y_from + y_to) / 2
        for xf in xs_from:
            ax.plot([xf, xf], [Y(y_from), Y(mid)], color=ARROW_COL, lw=0.9, zorder=1)
        ax.plot([min(xs_from), max(xs_from)], [Y(mid), Y(mid)], color=ARROW_COL, lw=0.9, zorder=1)
        arrow_down(x_to, mid, y_to)

    # ---- header (report only) ----
    y = 2.0
    if variant == "report":
        for ln in title_lines:
            ax.text(MARGIN_L, Y(y), ln, fontsize=11, fontweight="bold", color=st.NAVY,
                    ha="left", va="top", parse_math=False)
            y += 11 * 1.3 * PT
        for ln in sub_lines:
            ax.text(MARGIN_L, Y(y), ln, fontsize=8, color=st.GREY,
                    ha="left", va="top", parse_math=False)
            y += 8 * 1.3 * PT
        y += 2.5

    # ---- occupation bar ----
    draw_box(BOX_X, y, BOX_W, occ_h, "navy")
    draw_text(BOX_X, BOX_W, y, occ_h, occ_lines, [], OCC_FS, 0, st.WHITE, st.WHITE)
    draw_label("OCCUPATION", y, occ_h)
    prev_bottom = y + occ_h
    prev_xs = [CX]
    y = prev_bottom

    # ---- rows ----
    for label_txt, kind, payload, h in laid:
        y += gap
        if kind == "split":
            l_tl, l_sl, r_tl, r_sl = payload
            xs = [LEFT_X + HALF_W / 2, RIGHT_X + HALF_W / 2]
            split_elbows(prev_xs[0], prev_bottom, xs, y)
            for x0, tl, sl in ((LEFT_X, l_tl, l_sl), (RIGHT_X, r_tl, r_sl)):
                draw_box(x0, y, HALF_W, h, "grey")
                draw_text(x0, HALF_W, y, h, tl, sl, SPLIT_TITLE_FS, SPLIT_SUB_FS, st.INK, st.GREY)
            prev_xs = xs
        else:
            tl, sl = payload
            if len(prev_xs) > 1:
                merge_elbows(prev_xs, prev_bottom, CX, y)
            else:
                arrow_down(CX, prev_bottom, y)
            draw_box(BOX_X, y, BOX_W, h, kind)
            tc, sc = {
                "grey": (st.INK, st.GREY),
                "blue": (st.WHITE, BLUE_SUB),
                "orange": (st.WHITE, ORANGE_SUB),
                "outline": (st.INK, st.GREY),
            }[kind]
            draw_text(BOX_X, BOX_W, y, h, tl, sl, TITLE_FS, SUB_FS, tc, sc)
            prev_xs = [CX]
        draw_label(label_txt, y, h)
        prev_bottom = y + h
        y = prev_bottom

    # ---- employers ----
    ey = y + 3.5
    ax.plot([BOX_X, W_MM - 2.0], [Y(ey), Y(ey)], color=st.RULE, lw=0.7)
    draw_label(cfg.get("employers_label", "EXAMPLE\nEMPLOYERS"), ey + 1.0, emp_h)
    e_lh = SUB_FS * 1.35 * PT
    ty = ey + 1.0 + (emp_h - len(emp_lines) * e_lh) / 2
    for ln in emp_lines:
        ax.text(CX, Y(ty + e_lh / 2), ln, fontsize=SUB_FS, color=st.INK,
                ha="center", va="center", parse_math=False)
        ty += e_lh

    # ---- footer (report only) ----
    if variant == "report" and src_lines:
        fy = ey + emp_h + 1.5
        ax.plot([MARGIN_L, W_MM - 2.0], [Y(fy), Y(fy)], color=st.RULE, lw=0.6)
        fy += 1.5
        for ln in src_lines:
            ax.text(MARGIN_L, Y(fy), ln, fontsize=6.5, color=st.GREY,
                    ha="left", va="top", parse_math=False)
            fy += 6.5 * 1.3 * PT

    return st.save(fig, out_dir / f"fig_flow_{cfg['key']}")


def main():
    p = argparse.ArgumentParser(description="Build all nine WS2 pathway flowcharts.")
    p.add_argument("--variant", choices=["report", "deck", "both"], default="both")
    p.add_argument("--config", type=Path, default=Path(__file__).with_name("flowcharts.yaml"))
    p.add_argument("--out", type=Path, default=st.default_out())
    args = p.parse_args()

    font = st.setup()
    data = yaml.safe_load(args.config.read_text(encoding="utf-8"))
    variants = ["report", "deck"] if args.variant == "both" else [args.variant]
    print(f"Using font: {font} | variants: {variants} | out: {args.out}")
    for var in variants:
        out_dir = args.out / var
        for cfg in data["charts"]:
            written = render_flowchart(cfg, data["defaults"], out_dir, var)
            print(f"  [{var}] {written[0].name}")


if __name__ == "__main__":
    main()
