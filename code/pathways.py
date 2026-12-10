"""Pathway diagrams 10-15 and 21: from qualification to visa route, by occupation.

Run:     python3 code/pathways.py           (writes PNG and SVG to figures/3_delivery_model/)
Content: the visa, assessment and English rules are cited in docs/SOURCES.md (references 6, 27-30, 33, 56)
         and in reports/RTO_Partner_Model_BSD.qmd §2.1; employer names come from the labour agreement
         register and employer evidence in docs/SOURCES.md §3. Employers are named as text, with no logos.
"""
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures" / "3_delivery_model"
OUT.mkdir(parents=True, exist_ok=True)

GREY, SIDE = "#d9d9d9", "#ececec"
ROUTE = {"standard": "#8fb3e8", "dama": "#95d18c", "labour": "#a99de6", "onhire": "#f0a54a"}
INK = "#1f1f1f"
ROW_H = 1.0          # vertical spacing between rows (data units)
W = 100              # canvas width (data units)


def box(ax, x, y, w, h, text, color=GREY, size=10.5, bold=False, wrap=None):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=1.2",
                                fc=color, ec="#b5b5b5", lw=0.8, mutation_aspect=0.05))
    lines = text.split("\n")
    if wrap:
        lines = [l for line in lines for l in textwrap.wrap(line, wrap)]
    ax.text(x, y, "\n".join(lines), ha="center", va="center", fontsize=size, color=INK,
            fontweight="bold" if bold else "normal", linespacing=1.3)
    return dict(x=x, y=y, w=w, h=h)


def arrow(ax, a, b, label=None):
    """Elbow arrow from the bottom of box a to the top of box b (or to its side if on the same row)."""
    kw = dict(arrowstyle="-|>", color=INK, lw=1.0, mutation_scale=10, shrinkA=0, shrinkB=0)
    if abs(a["y"] - b["y"]) < 1e-6:                       # side note on the same row
        x0, x1 = a["x"] + a["w"] / 2 + 0.8, b["x"] - b["w"] / 2 - 0.8
        ax.annotate("", (x1, b["y"]), (x0, a["y"]), arrowprops=kw)
        return
    y0, y1 = a["y"] - a["h"] / 2 - 0.04, b["y"] + b["h"] / 2 + 0.04
    if abs(a["x"] - b["x"]) < 1e-6:
        ax.annotate("", (b["x"], y1), (a["x"], y0), arrowprops=kw)
    else:
        ym = y1 + 0.18                                     # all elbows turn at the same height above the target
        ax.plot([a["x"], a["x"], b["x"]], [y0, ym, ym], color=INK, lw=1.0, solid_joinstyle="round")
        ax.annotate("", (b["x"], y1), (b["x"], ym), arrowprops=kw)
    if label:
        ax.text(a["x"] + 1, (y0 + y1) / 2, label, fontsize=9, va="center", color=INK)


def diagram(name, title, subtitle, rows, build, source):
    n = len(rows)
    fig = plt.figure(figsize=(11, 1.15 * n + 1.9))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    top = 0.0
    ax.set_ylim(-(n - 0.2) * ROW_H - 0.9, 1.75)
    ax.axis("off")
    ax.text(3, 1.25, title, fontsize=22, fontweight="bold", color=INK, va="center")
    if subtitle:
        ax.text(3, 0.72, subtitle, fontsize=12.5, color="#444", va="center")
    ys = {r: top - i * ROW_H for i, r in enumerate(rows)}
    for r, y in ys.items():
        ax.text(3, y, r, fontsize=11, fontweight="bold", va="center", color=INK)
    build(ax, ys)
    ax.text(3, -(n - 0.2) * ROW_H - 0.55, textwrap.fill(source, 150), fontsize=8, color="#555", va="center")
    for ext in ("png", "svg"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=200, metadata={"Date": None} if ext == "svg" else None)
    plt.close(fig)


def employers(ax, x, y, w, names, h=0.78):
    return box(ax, x, y, w, h, "\n".join(names), color="#f4f4f4", size=10)


# ---------------------------------------------------------------- 10 care
def care(ax, y):
    occ = box(ax, 58, y["Occupation"], 34, 0.55, "Aged and disabled carers (4231)\nPersonal care workers (4233)", size=11.5, bold=True)
    cert = box(ax, 40, y["Certificate"], 32, 0.55, "Certificate III in Individual Support (CHC33021)")
    exp = box(ax, 80, y["Certificate"], 30, 0.62, "At least 12 months' full-time paid work experience in care (Indonesia or Australia)", wrap=34)
    au = box(ax, 31, y["Completed in"], 14, 0.45, "Australia")
    idn = box(ax, 49, y["Completed in"], 14, 0.45, "Indonesia")
    ass = box(ax, 80, y["Assessment"], 34, 0.7, "Skills assessment (qualification gained overseas):\nCommunity Work Australia (carers)\nANMAC (personal care workers)", size=10)
    eng = box(ax, 58, y["English"], 40, 0.55, "IELTS 5.0 overall (4.5 reading and writing) for the 482;\n5.5 overall for the 186")
    la = box(ax, 40, y["Visa route"], 30, 0.72, "482 under the Aged Care Industry Labour Agreement; 186 PR after 2 years", color=ROUTE["labour"], wrap=30)
    dama = box(ax, 80, y["Visa route"], 26, 0.55, "DAMA (regional areas)", color=ROUTE["dama"])
    e1 = employers(ax, 40, y["Employers"], 30, ["BaptistCare, Estia, Opal", "Calvary, ARRCS, Bupa (Tier 1)"], h=0.85)
    e2 = employers(ax, 80, y["Employers"], 26, ["ARRCS (NT DAMA)", "Estia & Bupa (SA/FNQ/GSC)"])
    for a, b in [(occ, cert), (occ, exp), (cert, au), (cert, idn), (idn, ass), (exp, ass), (au, eng), (ass, eng),
                 (eng, la), (eng, dama), (la, e1), (dama, e2)]:
        arrow(ax, a, b)


# ---------------------------------------------------------------- 11 metal trades
def metal(ax, y):
    occ = box(ax, 60, y["Occupation"], 44, 0.6, "Welder (First Class) 322313, Metal Fabricator 322311, Metal Fitter 323211, Metal Machinist 323214 (all on the Core Skills list)", size=11, wrap=58)
    c1 = box(ax, 38, y["Certificate"], 34, 0.74, "Experienced (Route B): recognition of prior learning and weld test or practical check (MEM31925 welders; MEM30219 fitters)", wrap=44)
    c2 = box(ax, 80, y["Certificate"], 28, 0.62, "Trainee (Route C, welders only): full MEM31925 course, about 94 weeks", wrap=34)
    loc = box(ax, 60, y["Training location"], 44, 0.55, "Mostly completed in Indonesia; White Card in Australia for construction-site work", wrap=58)
    e482 = box(ax, 40, y["Experience"], 26, 0.5, "482: 1 year's formal paid experience", wrap=26)
    epr = box(ax, 82, y["Experience"], 26, 0.5, "PR or 494: 3 years' formal paid experience", wrap=26)
    ass = box(ax, 82, y["Assessment"], 30, 0.5, "TRA Migration Skills Assessment (MSA)", wrap=30)
    eng = box(ax, 60, y["English"], 44, 0.55, "Temporary (482): IELTS 5.0 in each band\nRegional (494) and PR (186): IELTS 6.0 in each band")
    v1 = box(ax, 32, y["Visa route"], 24, 0.72, "Standard sponsorship: 482 Core Skills, then 186 PR", color=ROUTE["standard"], wrap=24)
    v2 = box(ax, 60, y["Visa route"], 24, 0.72, "Regional: 494, then 191 PR, or DAMA concessions", color=ROUTE["dama"], wrap=24)
    v3 = box(ax, 88, y["Visa route"], 20, 0.72, "Labour agreement (on-hire or company-specific)", color=ROUTE["onhire"], wrap=22)
    es = [employers(ax, 32, y["Employers"], 24, ["Civmec (482 considered)", "MinRes (Co. Specific LA)"]),
          employers(ax, 60, y["Employers"], 24, ["WesTrac, Monadelphous,", "Altrad, Hofmann (DAMAs)"]),
          employers(ax, 88, y["Employers"], 20, ["Programmed (on-hire)", "Civmec (company-specific)"])]
    for a, b in [(occ, c1), (occ, c2), (c1, loc), (c2, loc), (loc, e482), (loc, epr), (epr, ass), (ass, eng), (eng, v1), (eng, v2), (eng, v3),
                 (v1, es[0]), (v2, es[1]), (v3, es[2])]:
        arrow(ax, a, b)
    arrow(ax, e482, eng, label="No mandatory TRA\nassessment for\nIndonesians (482)")


# ---------------------------------------------------------------- 12 construction
def construction(ax, y):
    occ = box(ax, 60, y["Occupation"], 40, 0.55, "Carpenters and joiners (3312)\nPainters (3322)", size=11.5, bold=True)
    cert = box(ax, 60, y["Certificate"], 50, 0.8, "Certificate III in the trade (CPC30326 Carpentry, CPC30620 Painting): RPL for experienced workers (Route B) or the full course, 2–2.8 years with paid work (Route C); experience cannot replace it", wrap=60)
    loc = box(ax, 60, y["Training location"], 40, 0.5, "Mostly completed in Indonesia\nWhite Card gained in Australia")
    e482 = box(ax, 40, y["Experience"], 26, 0.5, "482: 1 year's paid experience", wrap=26)
    epr = box(ax, 82, y["Experience"], 26, 0.5, "PR or 494: 3 years' paid experience", wrap=26)
    ass = box(ax, 82, y["Assessment"], 30, 0.5, "TRA Migration Skills Assessment (MSA)", wrap=30)
    eng = box(ax, 60, y["English"], 40, 0.5, "Temporary: IELTS 5.0 in each band\nPR: IELTS 6.0 in each band")
    v1 = box(ax, 40, y["Visa route"], 30, 0.72, "Standard sponsorship: 482 Core Skills, then 186 PR; or regional 494", color=ROUTE["standard"], wrap=32)
    v2 = box(ax, 80, y["Visa route"], 26, 0.55, "DAMA (regional areas)", color=ROUTE["dama"])
    es = [employers(ax, 40, y["Employers"], 30, ["Drouin West Timber (CS LA)", "WTD, Dahlsens (Carpenters)"]),
          employers(ax, 80, y["Employers"], 30, ["BMD Group (NT DAMA: Carpenters)", "Higgins Coatings (Townsville DAMA)", "+ WA/SA DAMA Painters"])]
    for a, b in [(occ, cert), (cert, loc), (loc, e482), (loc, epr), (epr, ass), (e482, eng), (ass, eng), (eng, v1), (eng, v2),
                 (v1, es[0]), (v2, es[1])]:
        arrow(ax, a, b)


# ---------------------------------------------------------------- 13 chef
def chef(ax, y):
    occ = box(ax, 58, y["Occupation"], 32, 0.5, "Chef (351311) and Cook (351411)", size=11.5, bold=True)
    c1 = box(ax, 38, y["Certificate"], 28, 0.62, "Cook: Cert III Commercial Cookery (SIT30821); trainees (Route C) or experienced (Route B)", wrap=34)
    c2 = box(ax, 80, y["Certificate"], 26, 0.62, "Chef: Cert IV Kitchen Management (SIT40521); experienced workers only (Route B)", wrap=32)
    loc = box(ax, 58, y["Training location"], 44, 0.5, "Can be completed in Indonesia with an operating commercial kitchen (48 service periods)", wrap=58)
    e482 = box(ax, 38, y["Experience"], 24, 0.5, "482: 1 year's paid experience", wrap=24)
    epr = box(ax, 80, y["Experience"], 24, 0.5, "PR: 3 years' paid experience", wrap=24)
    ass = box(ax, 80, y["Assessment"], 30, 0.55, "TRA skills assessment (MSA, or OSAP by choice)", wrap=30)
    eng = box(ax, 58, y["English"], 36, 0.5, "Temporary: IELTS 5.0 in each band\nPR: IELTS 6.0 in each band")
    v1 = box(ax, 38, y["Visa route"], 28, 0.55, "Sponsorship (482) for eligible workers", color=ROUTE["standard"], wrap=28)
    v2 = box(ax, 80, y["Visa route"], 26, 0.55, "DAMA", color=ROUTE["dama"])
    e1 = employers(ax, 38, y["Employers"], 28, ["Accor", "Australian Venue Co.", "Sodexo"])
    e2 = employers(ax, 80, y["Employers"], 26, ["Accor", "Voyages", "Minor Hotels", "Australian Venue Co."], h=0.85)
    for a, b in [(occ, c1), (occ, c2), (c1, loc), (c2, loc), (loc, e482), (loc, epr), (epr, ass), (e482, eng), (ass, eng), (eng, v1), (eng, v2), (v1, e1), (v2, e2)]:
        arrow(ax, a, b)


# ---------------------------------------------------------------- 21 motor mechanics
def mechanic(ax, y):
    occ = box(ax, 60, y["Occupation"], 44, 0.55, "Motor Mechanic (General) 321211, Diesel Motor Mechanic 321212 (both on the Core Skills list)", size=11, wrap=56)
    c1 = box(ax, 40, y["Certificate"], 30, 0.6, "Trainee (Route C): Cert III Light Vehicle Mechanical Technology (AUR30620), about 2 years with placement", wrap=36)
    c2 = box(ax, 80, y["Certificate"], 28, 0.6, "Experienced (Route B): recognition of prior learning and a practical check", wrap=32)
    loc = box(ax, 60, y["Training location"], 44, 0.55, "Mostly in Indonesia, with a working service centre (to confirm with the RTO); EV units such as AURETH101 can be added", wrap=58)
    e482 = box(ax, 40, y["Experience"], 26, 0.5, "482: 1 year's formal paid experience", wrap=26)
    epr = box(ax, 82, y["Experience"], 26, 0.5, "PR or 494: 3 years' formal paid experience", wrap=26)
    ass = box(ax, 82, y["Assessment"], 30, 0.5, "TRA Migration Skills Assessment (MSA)", wrap=30)
    eng = box(ax, 60, y["English"], 44, 0.55, "Temporary (482): IELTS 5.0 in each band\nRegional (494) and PR (186): IELTS 6.0 in each band")
    v1 = box(ax, 60, y["Visa route"], 44, 0.5, "Standard sponsorship: 482 Core Skills, then 186 PR (not first priority for processing)", color=ROUTE["standard"], wrap=56)
    emp = employers(ax, 60, y["Employers"], 44, ["Hino Australia dealer network; Scania Australia;", "Komatsu Australia (plant mechanics, WA)"])
    for a, b in [(occ, c1), (occ, c2), (c1, loc), (c2, loc), (loc, e482), (loc, epr), (epr, ass), (ass, eng), (eng, v1), (v1, emp)]:
        arrow(ax, a, b)
    arrow(ax, e482, eng, label="No mandatory TRA\nassessment for\nIndonesians (482)")


# ---------------------------------------------------------------- 14 ARRCS case
def arrcs(ax, y):
    occ = box(ax, 60, y["Occupation"], 36, 0.45, "Personal care workers", size=12, bold=True)
    cert = box(ax, 60, y["Training"], 50, 0.6, "Certificate III in Individual Support, online, up to 5 months (UNE)\n120 hours of practical placement in Indonesia")
    rec = box(ax, 60, y["Recruitment"], 50, 0.5, "Nursing graduates (Binawan University, Jakarta)\nARRCS interviews and selects in Jakarta")
    ass = box(ax, 60, y["Assessment and English"], 50, 0.6, "ANMAC skills assessment\nIELTS 5.0 overall (5.0 speaking and listening, 4.5 reading and writing)\nfor the 482; 5.5 overall for the 186")
    visa = box(ax, 60, y["Visa route"], 50, 0.55, "482 under the Aged Care Industry Labour Agreement\n186 (permanent) after 2 years of full-time work", color=ROUTE["labour"])
    emp = employers(ax, 60, y["Employer"], 50, ["ARRCS (Darwin): 16 hired from the first cohort"], h=0.45)
    for a, b in [(occ, cert), (cert, rec), (rec, ass), (ass, visa), (visa, emp)]:
        arrow(ax, a, b)


# ---------------------------------------------------------------- 15 Programmed case
def programmed(ax, y):
    occ = box(ax, 56, y["Occupation"], 36, 0.45, "Welders and metal fabricators", size=12, bold=True)
    c1 = box(ax, 38, y["Certificate"], 30, 0.5, "Certificate III in Engineering – Fabrication Trade", wrap=32)
    c2 = box(ax, 76, y["Certificate"], 30, 0.5, "Experienced welder: prior learning and weld test", wrap=32)
    ax.text(57, y["Certificate"], "or", ha="center", va="center", fontsize=12, fontweight="bold")
    tr = box(ax, 56, y["Training period"], 36, 0.5, "Experienced welders, no retraining\nAbout 2 years of partner building")
    src = box(ax, 56, y["Sourcing"], 36, 0.5, "Philippine partners source candidates\n(licensed recruitment channel)")
    r1 = box(ax, 38, y["Requirements"], 30, 0.5, "English: about IELTS 5.0 (labour agreement)", wrap=32)
    r2 = box(ax, 76, y["Requirements"], 30, 0.5, "1 year of verifiable paid trade work", wrap=32)
    ass = box(ax, 56, y["Assessment"], 30, 0.5, "Weld test and skills assessment", wrap=32)
    note = box(ax, 88, y["Assessment"], 20, 0.62, "Indonesian passport holders are exempt from this 482 assessment (IMMI 18/039)", color=SIDE, size=9, wrap=24)
    visa = box(ax, 56, y["Visa route"], 30, 0.5, "482 under an on-hire labour agreement", color=ROUTE["onhire"], wrap=30)
    vnote = box(ax, 88, y["Visa route"], 20, 0.6, "Agreement valid\nJun 2025 – Jun 2030\nVisas took 6–8 months", color=SIDE, size=9)
    emp = employers(ax, 56, y["Employer"], 30, ["Programmed"], h=0.45)
    enote = box(ax, 88, y["Employer"], 20, 0.55, "10 workers placed:\n2 in Sep 2025, 8 in early 2026", color=SIDE, size=9)
    for a, b in [(occ, c1), (occ, c2), (c1, tr), (c2, tr), (tr, src), (src, r1), (src, r2), (r1, ass), (r2, ass), (ass, visa),
                 (visa, emp), (ass, note), (visa, vnote), (emp, enote)]:
        arrow(ax, a, b)


if __name__ == "__main__":
    plt.rcParams["font.family"] = "DejaVu Sans"
    plt.rcParams["svg.hashsalt"] = "bsd"  # deterministic SVG clip-path ids
    rules = "Rules as at November 2026. Sources: docs/SOURCES.md (visa, assessment and English rules: refs 6, 27–30, 33, 56; employers: §3)."
    diagram("10_pathway_care", "Care pathway", "Care stream: a Certificate III or 12 months' care experience is enough",
            ["Occupation", "Certificate", "Completed in", "Assessment", "English", "Visa route", "Employers"], care, rules)
    diagram("11_pathway_metal_trades", "Metal trades pathway", "Trades & hospitality stream: welders, fabricators, fitters and machinists",
            ["Occupation", "Certificate", "Training location", "Experience", "Assessment", "English", "Visa route", "Employers"], metal, rules)
    diagram("12_pathway_construction", "Construction trades pathway", "Trades & hospitality stream: carpenters and painters",
            ["Occupation", "Certificate", "Training location", "Experience", "Assessment", "English", "Visa route", "Employers"], construction, rules)
    diagram("13_pathway_chef", "Hospitality pathway", "Trades & hospitality stream: chefs and cooks",
            ["Occupation", "Certificate", "Training location", "Experience", "Assessment", "English", "Visa route", "Employers"], chef, rules)
    diagram("14_pathway_case_arrcs", "Case study: ARRCS", "Indonesian care workforce, with Talent Connect and UNE",
            ["Occupation", "Training", "Recruitment", "Assessment and English", "Visa route", "Employer"], arrcs,
            "Sources: docs/SOURCES.md §3 C (refs 27–29); reports/RTO_Partner_Model_BSD.qmd [R34].")
    diagram("15_pathway_case_programmed", "Case study: Programmed", "Filipino welders through an on-hire labour agreement",
            ["Occupation", "Certificate", "Training period", "Sourcing", "Requirements", "Assessment", "Visa route", "Employer"], programmed,
            "Sources: docs/SOURCES.md §3 (Programmed refs; labour agreement A6); IMMI 18/039 (ref 6).")
    diagram("21_pathway_motor_mechanics", "Motor mechanics pathway", "Trades & hospitality stream: light vehicle and heavy diesel",
            ["Occupation", "Certificate", "Training location", "Experience", "Assessment", "English", "Visa route", "Employers"], mechanic,
            "Rules as at November 2026. Sources: docs/SOURCES.md (IMMI 18/039: ref 6; AUR30620, AURETH101 and employers: §3 G).")
    print("wrote 7 pathway diagrams to", OUT)
