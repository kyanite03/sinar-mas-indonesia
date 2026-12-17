"""Every chart and map in figures/, built from the CSVs in data/ (no hard-coded figures).

Run from anywhere: python3 code/report/figures.py        (the map also needs geopandas)

figures/1_opportunity/        00a-00c visa grants, top occupations, state shares (Home Affairs country profile)
                              01 temporary visa holders (BP0019)        02 penetration index (Census 2021)
figures/2_occupation_access/  03 funnel  04 re-rank  A1 unrealistic rules (steps 1-7, code/pipeline/analysis/05_jobs_visa_funnel.py)
figures/3_delivery_model/     05 Route B  06 Route C  07 RTO ranking (code/pipeline/analysis/06_rto_and_streams.py)
figures/4_worker_supply/      16 unemployment map  17 senior-secondary unemployment  18 Japan SSW
                              19 placements by occupation  20 placements by destination
figures/5_risks/              22 risk matrix (code/pipeline/analysis/07_risk_register.py)
Not built here: 08-09 are exports of web-apps/RTO_offshore_footprint.html and 10-15, 21 are pathway diagrams.
docs/DATA_MAP.md lists the data file behind each figure.
"""
import os, matplotlib; matplotlib.use("Agg")
import matplotlib.ticker
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
D, FIG = ROOT / "data", ROOT / "figures"
J = lambda *p: os.path.join(D, *p)
INK, MUTE, GRID = "#191919", "#595959", "#e6e6e6"   # MUTE meets 7:1 contrast on white
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#c4501a", "#00b894", "#f2a600"   # ORANGE darker than BLUE in greyscale
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
plt.rcParams["svg.hashsalt"] = "bsd"  # deterministic SVG clip-path ids
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "axes.edgecolor": GRID,
    "axes.labelcolor": MUTE, "xtick.color": MUTE, "ytick.color": INK, "axes.spines.top": False,
    "axes.spines.right": False, "axes.spines.left": False, "figure.dpi": 160})

def hbar(ax, labels, vals, colors, fmt="{:,.0f}", xlabel=""):
    y = range(len(labels))[::-1]
    ax.barh(list(y), vals, color=colors, height=0.62, edgecolor="white", linewidth=2)
    ax.set_yticks(list(y)); ax.set_yticklabels(labels)
    ax.tick_params(axis="y", length=0)
    ax.set_xticks([]); ax.spines["bottom"].set_visible(False)   # bars carry value labels: no value axis, gridlines or ticks
    m = max(vals)
    for yi, v in zip(y, vals): ax.text(v + m*0.01, yi, fmt.format(v), va="center", color=INK, fontsize=9)
    ax.set_xlim(0, m*1.15); ax.set_xlabel(xlabel)

def save(fig, name, title, sub=None):
    t = title + ("\n" if sub else "")
    fig.suptitle(t, x=0.01, ha="left", va="top", fontsize=13, fontweight="bold", color=INK, y=0.995)
    fig.tight_layout(rect=(0, 0, 1, 0.86 if sub else 0.92))
    if sub:
        top = fig.subplotpars.top
        fig.text(0.01, 0.995 - 0.075*(4/fig.get_figheight()), sub, ha="left", va="top", color=MUTE, fontsize=9.5)
    (FIG / name).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / name, facecolor="white"); plt.close(fig)

def build_legacy_charts():
    # 00a-00c Home Affairs country profile, Indonesia (Tables 2-4; page last updated 12 Oct 2026)
    cp = pd.read_csv(J("australia", "home-affairs", "country_profile_indonesia.csv"))
    t2 = cp[cp.table == "2 temporary visa grants"]
    years = list(dict.fromkeys(t2.period))
    SER = [("Working Holiday Maker", "Working Holiday Maker", SEQ[5]), ("Student", "Student", SEQ[2]),
           ("Temporary Resident (Skilled Employment)", "Temporary skilled (incl. family)", ORANGE)]
    fig, ax = plt.subplots(figsize=(8, 3.8))
    for row, lab, c in SER:
        v = [int(x) for x in t2[t2.row == row].set_index("period").value.reindex(years)]
        ax.plot(years, v, color=c, lw=2, marker="o", ms=7, mec="white", mew=1.5, label=lab)
        ax.text(len(years) - 1 + 0.08, v[-1], f"{v[-1]:,}", va="center", fontsize=9, color=INK)
    ax.yaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True); ax.set_xlim(-0.2, len(years) - 0.5); ax.set_ylim(0)
    ax.tick_params(axis="x", length=0); ax.set_ylabel("Visa grants to Indonesian nationals")
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda x, _: f"{x:,.0f}")); ax.legend(frameon=False, loc="lower right", bbox_to_anchor=(0.97, 0.16))
    sk = t2[t2.row == SER[2][0]].set_index("period").value
    save(fig, "1_opportunity/00a_visa_grants.png", f"Skilled visa grants to Indonesians rose {sk[years[-1]] / sk[years[0]] - 1:.0%} in three years",
         f"Temporary visa grants by category, {years[0]} to {years[-1]} (Home Affairs, Indonesia country profile)")

    FINAL9 = {"Chefs", "Cooks", "Metal fitters and machinists", "Motor mechanics"}
    t3 = cp[(cp.table == "3 top occupations") & (cp.period == years[-1]) & cp.column.str.startswith("temporary skilled")]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    hbar(ax, t3.row.str.replace("Mechanical engineering draftspersons and technicians", "Mech. engineering draftspersons/technicians").tolist(),
         t3.value.tolist(), [ORANGE if o in FINAL9 else SEQ[3] for o in t3.row], xlabel=f"Temporary skilled visa grants to Indonesians, {years[-1]}")
    save(fig, "1_opportunity/00b_top_occupations.png", "Chef is by far the largest occupation for Indonesian skilled visas",
         f"Top 10 occupations, {years[-1]}; highlighted bars are in our final nine (Home Affairs, Indonesia country profile)")

    t4 = cp[(cp.table == "4 state shares (%)") & (cp.row == "Temporary Resident (Skilled Employment) visa (primary) grants")]
    t4 = t4[t4.value > 0].sort_values("value", ascending=False, kind="stable")
    fig, ax = plt.subplots(figsize=(8, 3.4))
    hbar(ax, t4.column.tolist(), t4.value.tolist(), [SEQ[5] if st in ("NSW", "WA") else SEQ[2] for st in t4.column],
         fmt="{:.0f}%", xlabel=f"Share of temporary skilled (primary) visa grants to Indonesians, {years[-1]}")
    save(fig, "1_opportunity/00c_state_shares.png", "NSW and WA take two-thirds of Indonesian skilled visa grants",
         f"By state or territory of grant, {years[-1]}; ACT 0% (Home Affairs, Indonesia country profile)")

    # 1 funnel
    f35 = pd.read_csv(J("outputs", "ranking", "step3_5_visa_x_demand_categorised.csv"))
    n_occ = len(pd.read_csv(J("outputs", "screen", "academy_occupation_scores.csv")))
    n_ug = len(pd.read_csv(J("outputs", "ranking", "step1_demand_all_unit_groups.csv")))
    n_path = int(f35.has_pathway.sum()); n_real = int(f35.final_group.isin(["Trades & hospitality", "Care", "Skilled", "Unskilled"]).sum())
    n_fin = len(pd.read_csv(J("outputs", "ranking", "occupation_rerank_penetration.csv")))
    st = [f"{n_occ} occupations, skill levels 2–5\n(Step 0: 6-digit ANZSCO)", f"{n_ug} unit groups\n(Step 0 grouping; Step 1 ranks by demand)",
          f"{n_path} with a visa pathway\n(Step 2; Step 3 scores Visa × Demand)", f"{n_real} realistic groups\n(Step 4 sorts; Step 5 rules remove {n_path - n_real})",
          f"{n_fin} priority groups re-ranked\n(Visa × Demand ≥ 80; Step 6 supply; Step 7 penetration)"]
    v = [n_occ, n_ug, n_path, n_real, n_fin]
    fig, ax = plt.subplots(figsize=(8, 3.8)); hbar(ax, st, v, [SEQ[2], SEQ[3], SEQ[4], SEQ[5], SEQ[6]])
    ax.set_xticks([])
    save(fig, "2_occupation_access/03_funnel.png", f"{n_real} of {n_ug} unit groups clear the rules; {n_fin} meet every threshold",
         "BP0014 complete 482 grants (Jul–Dec 2025). Secondary groups (#10–18, led by Bakers and Bricklayers) sit below the ≥80 priority cut")

    # 2 rules
    RULE = {"U4": "U4 fewer than 500 job openings", "U3": "U3 fewer than 5,000 employed", "U8": "U8 fewer than 50 grants (6 mo)",
            "U7": "U7 diploma/degree or no ID route", "U2": "U2 DAMA-only, gate failed", "U1": "U1 licence + onshore assessment",
            "U6": "U6 high employer trust", "U5": "U5 child safety"}
    first = f35.unrealistic_reason.dropna().str.extract(r"(U\d)")[0].value_counts()
    r = [(RULE[k], int(n)) for k, n in first.sort_values(ascending=False, kind="stable").items()]
    n_unreal = int(first.sum())
    fig, ax = plt.subplots(figsize=(8, 3.6)); hbar(ax, [a for a, _ in r], [b for _, b in r], BLUE, xlabel="Unit groups removed (first rule failed)")
    save(fig, "2_occupation_access/A1_unrealistic_rules.png", f"{n_unreal} of the {n_path} pathway groups are unrealistic", "Counted by the first rule each group fails, in the order U1→U8 is tested")

    # 3 slope
    SHORT = {4233: "Personal Care Workers", 3514: "Cooks", 4231: "Aged and Disabled Carers", 3212: "Motor Mechanics",
             3232: "Metal Fitters", 3223: "Welders and Fabricators", 3312: "Carpenters", 3322: "Painters", 3513: "Chefs"}
    rr = pd.read_csv(J("outputs", "ranking", "occupation_rerank_penetration.csv")).sort_values("new_rank")
    rr["old_pos"] = rr.old_rank_visa_x_demand.rank(method="min").astype(int)   # position among the final groups (ties share rank)
    occ = [SHORT[u] for u in rr.unit_group]; old = rr.old_pos.tolist(); new = rr.new_rank.tolist(); n_fin = len(rr)
    fig, ax = plt.subplots(figsize=(7.5, 4.9))
    for o, a, b in zip(occ, old, new):
        c = BLUE if b < a else (ORANGE if b > a else "#9c9c9c")
        ax.plot([0, 1], [a, b], color=c, lw=2, marker="o", ms=7, mec="white", mew=1.5)
        ax.text(-0.04, a, f"{a}. {o}", ha="right", va="center", fontsize=9, color=INK)
        mk = f"  ▲{a - b}" if b < a else (f"  ▼{b - a}" if b > a else "")
        ax.text(1.04, b, f"{b}. {o}{mk}", ha="left", va="center", fontsize=9, color=INK, fontweight="bold" if mk else "normal")
    ax.set_ylim(n_fin + 0.6, 0.4); ax.set_xlim(-0.9, 1.9); ax.axis("off")
    ax.text(0, 0.0, "Visa × Demand", ha="center", color=MUTE); ax.text(1, 0.0, "With penetration (20%)", ha="center", color=MUTE)
    save(fig, "2_occupation_access/04_rerank.png", "Factoring in Indonesian penetration moves Cooks up, Carpenters down", "▲ moved up, ▼ moved down (places); left: Visa × Demand rank, right: rank with a 20% weight on demonstrated Indonesian sponsorship (BP0014 482 grants, FY2025–26)")

    # 4 penetration
    PSHORT = {"Nursing Support and Personal Care Workers": "Personal Care Workers", "Aged and Disabled Carers": "Aged Carers",
              "Painting Trades Workers": "Painters", "Structural Steel and Welding Trades Workers": "Welders",
              "Metal Fitters and Machinists": "Metal Fitters", "Carpenters and Joiners": "Carpenters"}
    pi = pd.read_csv(J("outputs", "ranking", "indonesian_penetration_index_9occ.csv")).sort_values("indonesia_pi", ascending=False)
    po = [PSHORT.get(o, o) for o in pi.occupation]; ind = pi.indonesia_pi.tolist(); phl = pi.philippines_pi.tolist()
    fig, ax = plt.subplots(figsize=(8, 4.4)); y = list(range(len(po)))[::-1]
    for i, a, b in zip(y, ind, phl):
        ax.plot([min(a, b), max(a, b)], [i, i], color=GRID, lw=3, zorder=1)
    ax.scatter(phl, y, s=60, facecolor="white", edgecolor=ORANGE, lw=2, zorder=2)
    ax.scatter(ind, y, s=60, color=SEQ[6], zorder=3)
    for i, a in zip(y, ind): ax.text(a, i + 0.32, f"{a:.1f}", ha="center", fontsize=8.5, color=SEQ[6], fontweight="bold")
    top = y[0]
    ax.text(ind[0] + 0.15, top, "Indonesia-born", va="center", fontsize=9, color=SEQ[6], fontweight="bold")
    ax.text(phl[0] - 0.15, top, "Philippines-born", va="center", ha="right", fontsize=9, color=ORANGE)
    ax.axvline(1, color=INK, lw=1, ls="--"); ax.text(1.03, -0.75, "1.0 = same share as all workers", fontsize=8.5, color=MUTE)
    ax.set_yticks(y); ax.set_yticklabels(po); ax.tick_params(axis="y", length=0); ax.set_ylim(-1, len(po) - 0.4)
    ax.tick_params(axis="x", length=0); ax.set_xlabel("Penetration index (share of occupation ÷ share of all employed)")
    save(fig, "1_opportunity/02_penetration_index.png", "Indonesians cluster in kitchens; Filipinos also fill care and trades", "Filled dots: Indonesia-born; open dots: Philippines-born (ABS Census 2021, employed persons by birthplace)")

    # 5 BP0019
    bp = pd.read_csv(J("australia", "home-affairs", "bp0019_indonesia_and_peers.csv"))
    bp = bp[bp["Snapshot Date"].str.startswith("2026-09-30") & (bp["Citizenship Country"] == "Indonesia")]
    by = bp.groupby("Visa Subclass")["Visa Holders"].sum()
    VB = [("500 Student", "Student (500)"), ("Bridging Visas", "Bridging"), ("462 Work and Holiday", "Work and Holiday (462)"),
          ("600 Visitor", "Visitor (600)"), ("485 Temporary Graduate", "Temporary Graduate (485)"), ("482 Skills In Demand", "Skills in Demand (482)")]
    vb = [(lab, int(by[k])) for k, lab in VB]
    bp_total = int(by.sum()); vb.append(("Other", bp_total - sum(b for _, b in vb)))
    n482 = int(by["482 Skills In Demand"])
    fig, ax = plt.subplots(figsize=(8, 3.6))
    hbar(ax, [a for a, _ in vb], [b for _, b in vb], [ORANGE if "482" in a else SEQ[3] for a, _ in vb], xlabel="Indonesian citizens holding the visa, 30 Sep 2026")
    save(fig, "1_opportunity/01_temp_visas.png", f"Only {n482:,} of {bp_total:,} Indonesian temporary visa holders are sponsored", "Home Affairs BP0019; 482 highlighted")

    # 6 SSW (upgraded to ISA June 2026 official primary release: 107,242 Indonesian SSW(i) holders)
    SWL = {"Caregiving": "Caregiving → care workers", "Food and beverage manufacturing": "Food & beverage mfg → (bakers, butchers; removed)",
           "Agriculture": "Agriculture → (farm work; no route)", "Industrial product manufacturing": "Industrial manufacturing → fitters, welders",
           "Construction": "Construction → carpenters, painters", "Food service": "Food service → cooks",
           "Shipbuilding and ship machinery": "Shipbuilding → welders, fabricators", "Automotive repair and maintenance": "Automobile maintenance → mechanics"}
    ssw = pd.read_csv(J("international", "japan_ssw_indonesians_jun2026.csv"))
    ssw_total = int(ssw.loc[ssw.field_en == "TOTAL", "indonesia_ssw1_jun2026"].item())
    ssw = ssw[ssw.field_en.isin(SWL.keys())].sort_values("indonesia_ssw1_jun2026", ascending=False)
    sw = [(SWL[f], int(n)) for f, n in zip(ssw.field_en, ssw.indonesia_ssw1_jun2026)]
    fig, ax = plt.subplots(figsize=(8.5, 4))
    hbar(ax, [a for a, _ in sw], [b for _, b in sw], [SEQ[2] if "removed" in a or "no route" in a else BLUE for a, _ in sw], xlabel="Indonesian Specified Skilled Workers in Japan, June 2026")
    save(fig, "4_worker_supply/18_ssw_supply.png", f"{ssw_total:,} Indonesians work in Japan's tested skilled-worker scheme", "Proxy for experienced, tested workers in their 20s (ISA Jun 2026); pale bars are fields outside our final list")

    # 7 RTO
    RS = {"Holmesglen Institute": "Holmesglen", "University of New England (UNE)": "UNE", "The Gordon Institute of TAFE": "The Gordon",
          "South Metropolitan TAFE": "South Metro TAFE", "Box Hill Institute": "Box Hill", "William Angliss Institute": "William Angliss",
          "North Metropolitan TAFE": "North Metro TAFE", "Kangan Institute": "Kangan", "South Regional TAFE": "South Regional",
          "Central Regional TAFE": "Central Regional", "North Regional TAFE": "North Regional"}
    rk = pd.read_csv(J("outputs", "rto", "rto_partner_ranking.csv"))
    rk = rk[rk["rank"] != "–"]
    rto = [(f"{r}. {RS.get(p, p)}", float(c), int(t)) for r, p, c, t in zip(rk["rank"], rk.provider, rk.coverage_score, rk.tier)]
    TC = {1: SEQ[6], 2: SEQ[4], 3: SEQ[3], 4: SEQ[1], 5: "#d9d9d9"}   # darker = more presence in Indonesia
    tiers = [t for _, _, t in rto]
    fig, ax = plt.subplots(figsize=(8, 5.2)); hbar(ax, [a for a, _, _ in rto], [b for _, b, _ in rto], [TC[t] for t in tiers], fmt="{:.1f}", xlabel="Weighted occupation coverage score (of 45)")
    y_rto = list(range(len(rto)))[::-1]
    tier_labels = {1: "Tier 1: ongoing in ID", 2: "Tier 2: ID projects", 3: "Tier 3: Asia-Pacific", 4: "Tier 4: elsewhere", 5: "Tier 5: no offshore"}
    for k in range(1, len(tiers)):
        if tiers[k] != tiers[k - 1]:
            ax.axhline(y_rto[k] + 0.5, color="#cbd5e1", lw=0.8, ls="--", zorder=1)
    for t in sorted(set(tiers)):
        ys = [yy for yy, tt in zip(y_rto, tiers) if tt == t]
        if t % 2 == 1:
            ax.axhspan(min(ys) - 0.5, max(ys) + 0.5, facecolor="#f1f5f9", zorder=0)
        ax.text(91, (max(ys) + min(ys)) / 2, tier_labels[t], ha="right", va="center", fontsize=8, color=MUTE, fontweight="bold")
    ax.set_xlim(0, 92)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=TC[1], label="Tier 1: ongoing in Indonesia"), Patch(color=TC[2], label="Tier 2: Indonesian projects"),
        Patch(color=TC[3], label="Tier 3: Pacific / SE Asia only"), Patch(color=TC[4], label="Tier 4: elsewhere"), Patch(color=TC[5], label="Tier 5: no offshore delivery found")], frameon=False, loc="upper center", bbox_to_anchor=(0.45, -0.17), ncol=3, fontsize=8)
    save(fig, "3_delivery_model/07_rto_ranking.png", "The four RTOs already teaching in Indonesia rank first as partners", "Ranked by tier (presence in Indonesia) first, then coverage; bar length is coverage, so a long bar can still rank lower")

    # 8 stream B
    BS = {"Metal Fitters and Machinists": "Metal Fitters", "Structural Steel and Welding Trades Workers": "Welders and Fabricators",
          "Carpenters and Joiners": "Carpenters", "Painting Trades Workers": "Painters"}
    sbd = pd.read_csv(J("outputs", "rto", "stream_b_suitability.csv")).sort_values("rank")
    sb = [(BS.get(o, o), float(v)) for o, v in zip(sbd.occupation, sbd.suitability)]
    fig, ax = plt.subplots(figsize=(8, 3.2)); hbar(ax, [a for a, _ in sb], [b for _, b in sb], BLUE, fmt="{:.1f}", xlabel="Route B suitability score (0–100)")
    save(fig, "3_delivery_model/05_streamB.png", "Trades & hospitality stream, Route B (experienced): Mechanics and Metal Fitters fit best", "50% final occupation score + 25% Indonesian supply evidence + 25% RTO evidence; the three are z-standardised across the six so the weights match their influence")

    # 9 stream C
    scd = pd.read_csv(J("outputs", "rto", "stream_c_time_to_visa.csv"))
    scd = scd[scd.suited_to_stream_c]
    sc = [("Care stream benchmark" if o.startswith("Care") else o, int(a), int(b)) for o, a, b in zip(scd.occupation, scd.course_weeks, scd.paid_work_after_weeks)]
    fig, ax = plt.subplots(figsize=(8, 3.9)); y = list(range(len(sc)))[::-1]
    cols = ["#9c9c9c" if o.startswith("Care") else BLUE for o, _, _ in sc]
    ax.barh(y, [a for _, a, _ in sc], color=cols, height=0.6, edgecolor="white", lw=2, label="Certificate III course, incl. placement")
    ax.barh(y, [b for _, _, b in sc], left=[a for _, a, _ in sc], color=SEQ[1], height=0.6, edgecolor="white", lw=2, label="Paid work needed for the 482 (1 year)")
    for yi, (_, a, b) in zip(y, sc): ax.text(a+b+2.5, yi, f"{a+b} weeks ({(a+b)/52:.1f} yrs)", va="center", fontsize=9)
    ax.set_yticks(y); ax.set_yticklabels([a for a, _, _ in sc]); ax.tick_params(axis="y", length=0)
    ax.set_xticks([]); ax.spines["bottom"].set_visible(False); ax.set_xlim(0, 200)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=BLUE, label="Certificate III course, incl. placement"), Patch(color=SEQ[1], label="Paid work needed for the 482 (1 year)")], frameon=False, loc="upper center", bbox_to_anchor=(0.5,-0.22), ncol=2, fontsize=8.5)
    save(fig, "3_delivery_model/06_streamC.png", "Trades & hospitality stream, Route C (trainees): Cooks and Mechanics fastest, at 2 years", "Grey bar: Care stream benchmark, for comparison. Metal Fitters and Chef excluded (apprenticeship-only; Cert IV)")

    # 19 migrant worker placements by occupation (BP2MI, Laporan Publikasi Data PMI Januari s.d. Desember 2024, occupation table)
    po = pd.read_csv(J("indonesia", "placements_by_occupation_2024.csv"))
    po_total = int(po.loc[po.occupation_en.str.startswith("TOTAL"), "value"].item())
    assert pd.to_numeric(po.value, errors="coerce")[~po.occupation_en.str.startswith("TOTAL")].sum() == po_total   # rows (incl. Other) sum to the published total
    po = po[pd.to_numeric(po.value, errors="coerce").notna() & ~po.occupation_en.str.startswith(("TOTAL", "Lainnya"))]
    po["value"] = po.value.astype(int)
    care_total = int(po.loc[po.care_related == "yes", "value"].sum())
    pb = po.sort_values("value", ascending=False).head(10)
    care_rank = pb.occupation_en.tolist().index("Caregiver") + 1
    fig, ax = plt.subplots(figsize=(8, 4))
    hbar(ax, pb.occupation_en.tolist(), pb.value.tolist(), [ORANGE if c == "yes" else BLUE for c in pb.care_related], xlabel="Indonesian migrant worker placements, 2024")
    save(fig, "4_worker_supply/19_pmi_occupations.png", f"Caregiver is the {['', 'largest', 'second-largest', 'third-largest'][care_rank]} job Indonesians are placed abroad in",
         f"Top 10 of {po_total:,} placements, 2024. Highlighted: care jobs ({care_total:,} incl. babysitting). Source: BP2MI")

    # 20 migrant worker destinations (Kemnaker/BP2MI 2024; file 13 rows halved for formal+informal+total duplication)
    pm = pd.read_csv(J("indonesia", "13_migrant_worker_placements_2024.csv"))
    pm = pm[(pm.dimension == "destination_country") & (pm.sex == "total")]
    dest = pm.groupby("category").value.sum() / 2      # each destination appears as formal + informal + total rows
    EN = {"HONG KONG": "Hong Kong", "TAIWAN": "Taiwan", "MALAYSIA": "Malaysia", "JEPANG": "Japan", "SINGAPURA": "Singapore",
          "KOREA SELATAN": "South Korea", "ARAB SAUDI": "Saudi Arabia", "AUSTRALIA": "Australia"}
    pmi_total = int(dest["Total"])
    md = [(EN[k], int(dest[k])) for k in ["HONG KONG", "TAIWAN", "MALAYSIA", "JEPANG", "SINGAPURA", "KOREA SELATAN", "ARAB SAUDI"]]
    n_aus = int(dest["AUSTRALIA"])
    fig, ax = plt.subplots(figsize=(8, 3.6))
    hbar(ax, [a for a, _ in md], [b for _, b in md], BLUE, xlabel="Indonesian migrant workers placed, 2024")
    save(fig, "4_worker_supply/20_pmi_destinations.png", f"{pmi_total:,} registered placements abroad in 2024, led by East Asia", f"BP2MI placements by destination (Kemnaker Satudata). Australia ({n_aus}) not shown: sources conflict")

    # 22 risk matrix (key risks, code/pipeline/analysis/07_risk_register.py)
    rk_all = pd.read_csv(J("outputs", "risk", "risk_register.csv"))
    rk = rk_all[rk_all.key_risk == True].copy() if "key_risk" in rk_all.columns else rk_all.copy()
    LIK, IMP = ["Low", "Medium", "High"], ["Low", "Low–medium", "Medium", "High"]
    fig = plt.figure(figsize=(11.5, 6.4)); ax = fig.add_axes([0.09, 0.12, 0.45, 0.72])
    for i in range(len(IMP)):
        for j in range(len(LIK)):
            sc = (i + 1) * (j + 1)
            ax.add_patch(plt.Rectangle((i, j), 1, 1, fc=SEQ[min(6, sc // 2)], ec="white", lw=3))
            ids = rk[(rk.impact == IMP[i]) & (rk.likelihood == LIK[j])].id.tolist()
            dark = sc // 2 >= 4
            for k, rid in enumerate(ids):
                ax.text(i + 0.18 + (k % 3) * 0.32, j + 0.78 - (k // 3) * 0.24, rid, ha="center", va="center", fontsize=8.8,
                        fontweight="bold", color="white" if dark else INK)
    ax.set_xlim(0, len(IMP)); ax.set_ylim(0, len(LIK))
    ax.set_xticks([i + 0.5 for i in range(len(IMP))]); ax.set_xticklabels(IMP)
    ax.set_yticks([j + 0.5 for j in range(len(LIK))]); ax.set_yticklabels(LIK)
    ax.tick_params(length=0); ax.set_xlabel("Impact"); ax.set_ylabel("Likelihood")
    for sp in ax.spines.values(): sp.set_visible(False)
    key = rk.sort_values(["score", "id"], ascending=[False, True])
    y0 = 0.85
    fig.text(0.57, y0, f"Key risks ({len(rk)} shown; {len(rk_all) - len(rk)} secondary + WS1 in Appendix H)", fontsize=9.5, fontweight="bold", color=INK, va="top")
    for n, (_, r) in enumerate(key.iterrows()):
        fig.text(0.57, y0 - 0.036 * (n + 1), f"{r.id:3s}  {r.label}", fontsize=8.3, color=INK, va="top")
    save(fig, "5_risks/22_risk_matrix.png", f"Key risk matrix: {int(((rk.likelihood == 'High') & (rk.impact == 'High')).sum())} critical high-likelihood, high-impact risks",
         "20 key WS2 risks plotted against Appendix A.6 scales; 8 secondary WS2 risks and 16 WS1 demand/data risks are in Appendix H")


def build_unemployment_map():
    # 16 provincial unemployment map, February 2026 (needs geopandas). Full-width A4 layout (170 mm):
    # main panel = choropleth zoomed on Sumatra and Java with an all-Indonesia locator inset;
    # side panel = top-10 provinces by rate (Banten, Jawa Barat, DKI Jakarta highlighted) + one callout.
    # All text >= 9.6 pt at 170 mm, i.e. >= 9 pt when printed at 16 cm (asserted below).
    # Data:       data/indonesia/04_activity_by_province_2008-2026.csv  (BPS Sakernas, period 2026-02)
    # Boundaries: 34-province GeoJSON (BIG / Dukcapil)
    # Papua's six current provinces are summed into the two pre-2022 provinces to match the boundary file.
    import geopandas as gpd
    from matplotlib.colors import BoundaryNorm, ListedColormap
    from matplotlib.patches import Rectangle
    from matplotlib.text import Text
    import sys as _sys
    _sys.path.insert(0, str(ROOT / "code" / "report" / "src"))
    import llv_style as st
    st.setup()
    plt.rcParams["svg.hashsalt"] = "bsd"
    GEO = J("indonesia", "indonesia-prov.geojson")
    out = str(FIG / "4_worker_supply" / "16_unemployment_map")
    g = gpd.read_file(GEO)
    p = pd.read_csv(J("indonesia", "04_activity_by_province_2008-2026.csv"))
    p = p[(p.period == "2026-02") & (p.province != "Indonesia")].pivot_table(index="province", columns="measure", values="value")
    merge = {"Papua Selatan": "Papua", "Papua Tengah": "Papua", "Papua Pegunungan": "Papua", "Papua Barat Daya": "Papua Barat"}
    p = p.rename(index=lambda x: merge.get(x, x)).groupby(level=0).sum()
    p["rate"] = p.unemployed / p.labour_force * 100
    name = {"NUSATENGGARA BARAT": "Nusa Tenggara Barat", "DAERAH ISTIMEWA YOGYAKARTA": "DI Yogyakarta", "BANGKA BELITUNG": "Kepulauan Bangka Belitung", "DI. ACEH": "Aceh", "DKI JAKARTA": "DKI Jakarta"}
    g["province"] = g.Propinsi.map(lambda s: name.get(s, s.title()))
    g = g.merge(p, left_on="province", right_index=True, how="left")
    assert g.rate.notna().all(), g[g.rate.isna()].province.tolist()
    assert abs(g.unemployed.sum() - 7243605) < 5
    g = g.to_crs(4326)

    # Callout figure, computed and checked
    HI = ["Banten", "Jawa Barat", "DKI Jakarta"]
    hi_n, nat_n = p.loc[HI, "unemployed"].sum(), p.unemployed.sum()
    assert round(hi_n / 1e6, 2) == 2.53 and round(hi_n / nat_n * 100) == 35, (hi_n, hi_n / nat_n)
    callout = f"{hi_n/1e6:.2f}m unemployed in Banten,\nJawa Barat and DKI Jakarta\n({hi_n/nat_n:.0%} of the national total)"

    bins = [0, 3, 4, 5, 6, 8]; cols = ["#cce3fd", "#9dc8f7", "#519ced", "#2370cd", "#0f4a96"]
    cmap = ListedColormap(cols); norm = BoundaryNorm(bins, cmap.N)
    assert g.rate.max() < bins[-1]
    PT = 9.6                                       # minimum text size at 170 mm (= 9.0 pt at 160 mm)

    # Geometry in inches; figure height follows the map frame
    LON0, LON1, LAT0, LAT1 = 95.0, 115.5, -10.5, 6.0
    W = st.TEXT_WIDTH_MM * st.MM
    L, R = 0.08, 0.05
    map_w = 3.95; gap = 0.30
    bar_x = L + map_w + gap; bar_w = W - R - bar_x
    map_h = map_w * (LAT1 - LAT0) / (LON1 - LON0)
    src_h, head_h, panel_t = 0.80, 1.00, 0.30
    H = src_h + map_h + panel_t + head_h
    fig = plt.figure(figsize=(W, H), dpi=300)
    fig.patch.set_facecolor("white")
    fx, fy = (lambda x: x / W), (lambda y: y / H)

    # Title, subtitle, rate legend
    fig.text(fx(L), 1 - fy(0.06), "Unemployment is highest around BSD City and in Kepulauan Riau",
             fontsize=12.5, fontweight="bold", color=st.NAVY, va="top")
    fig.text(fx(L), 1 - fy(0.36), "Open unemployment rate by province, February 2026 (34 provinces)",
             fontsize=PT, color=st.GREY, va="top")
    h = [plt.Rectangle((0, 0), 1, 1, fc=c, ec="none") for c in cols]
    fig.legend(h, ["< 3%", "3–4%", "4–5%", "5–6%", "6%+"], title="Unemployment rate (map shading)",
               loc="upper left", bbox_to_anchor=(fx(L - 0.06), 1 - fy(0.56)), fontsize=PT, title_fontsize=PT,
               frameon=False, ncol=5, handlelength=1.3, columnspacing=1.0, handletextpad=0.4,
               alignment="left", borderaxespad=0)

    # Main panel: Sumatra and Java
    ax = fig.add_axes([fx(L), fy(src_h), fx(map_w), fy(map_h)])
    ax.set_facecolor("#F2F6FA")
    g.plot(column="rate", cmap=cmap, norm=norm, ax=ax, edgecolor="white", linewidth=0.5)
    g[g.province.isin(HI)].plot(ax=ax, facecolor="none", edgecolor=st.ORANGE, linewidth=1.6, zorder=4)
    ax.set_xlim(LON0, LON1); ax.set_ylim(LAT0, LAT1); ax.set_aspect(1.0, adjustable="box")
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(""); ax.set_ylabel("")
    for sp in ax.spines.values():
        sp.set_visible(True); sp.set_color(st.BORDER); sp.set_linewidth(0.6)
    fig.text(fx(L), fy(src_h + map_h + 0.08), "Sumatra and Java", fontsize=PT, fontweight="bold", color=st.INK, va="bottom")

    pts = g.set_index("province").representative_point()
    pts["Kepulauan Riau"] = gpd.points_from_xy([104.05], [1.05])[0]   # Batam: the province's polygon point falls in Natuna
    lbl = {  # province: (label x, label y, ha)
        "DKI Jakarta": (108.0, -3.9, "left"),
        "Banten":      (104.6, -9.2, "center"),
        "Jawa Barat":  (111.4, -9.2, "center"),
        "Kepulauan Riau": (107.0, 3.6, "left"),
    }
    for prov, (tx, ty, ha) in lbl.items():
        r = p.loc[prov]; pt = pts[prov]
        n = f"{r.unemployed/1e6:.2f}m" if r.unemployed >= 1e6 else f"{r.unemployed/1e3:.0f}k"
        hi = prov in HI
        ax.annotate(f"{prov}\n{r.rate:.1f}% · {n}", (pt.x, pt.y), xytext=(tx, ty), textcoords="data",
                    fontsize=PT, fontweight="bold" if hi else "normal", color=st.INK, ha=ha, va="center",
                    linespacing=1.15, zorder=8,
                    bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=st.ORANGE if hi else st.BORDER, lw=0.8),
                    arrowprops=dict(arrowstyle="-", color="#475569", lw=0.7))

    # Locator inset: all of Indonesia, with the main-panel frame
    ins = ax.inset_axes([0.008, 0.012, 0.31, 0.15])
    g.plot(column="rate", cmap=cmap, norm=norm, ax=ins, edgecolor="white", linewidth=0.15)
    ins.add_patch(Rectangle((LON0, LAT0), LON1 - LON0, LAT1 - LAT0, fill=False, ec=st.INK, lw=0.8))
    ins.set_xlim(94.5, 141.5); ins.set_ylim(-11.5, 6.5); ins.set_aspect(1.0, adjustable="box")
    ins.set_xticks([]); ins.set_yticks([]); ins.set_facecolor("white"); ins.set_xlabel(""); ins.set_ylabel("")
    for sp in ins.spines.values():
        sp.set_color(st.BORDER); sp.set_linewidth(0.6)
    ax.text(0.012, 0.172, "All Indonesia", transform=ax.transAxes, fontsize=PT, color=st.GREY, va="bottom", zorder=8)

    # Side panel: top 10 provinces by rate
    top = p.sort_values("rate", ascending=False).head(10)
    short = {"Kepulauan Riau": "Kep. Riau", "Kalimantan Timur": "Kalimantan Timur"}
    bar_h = map_h * 0.64
    bx = fig.add_axes([fx(bar_x + 1.20), fy(src_h + map_h - bar_h), fx(bar_w - 1.20 - 0.42), fy(bar_h)])
    y = list(range(len(top)))[::-1]
    bx.barh(y, top.rate, color=[st.ORANGE if i in HI else "#9dc8f7" for i in top.index], height=0.68, edgecolor="none")
    bx.set_yticks(y); bx.set_yticklabels([short.get(i, i) for i in top.index], fontsize=PT)
    for t, i in zip(bx.get_yticklabels(), top.index):
        if i in HI: t.set_fontweight("bold")
    bx.tick_params(axis="y", length=0, pad=3); bx.set_xticks([])
    for sp in bx.spines.values(): sp.set_visible(False)
    for yi, v in zip(y, top.rate):
        bx.text(v + 0.25, yi, f"{v:.1f}%", va="center", ha="left", fontsize=PT, color=st.INK)
    bx.set_xlim(0, top.rate.max()); bx.set_ylim(-0.6, len(top) - 0.4)
    fig.text(fx(bar_x), fy(src_h + map_h + 0.08), "Highest rates (top 10 of 34)", fontsize=PT, fontweight="bold",
             color=st.INK, va="bottom")

    # Callout under the bars
    fig.text(fx(bar_x), fy(src_h + 0.06), callout, fontsize=PT, fontweight="bold", color=st.INK, va="bottom",
             ha="left", linespacing=1.3,
             bbox=dict(boxstyle="round,pad=0.45", fc="#FFF7ED", ec=st.ORANGE, lw=1.0))

    # Source line, wrapped by measured width
    src = ("Source: BPS Sakernas, February 2026 (Angkatan Kerja menurut Provinsi). Papua's six provinces shown as the two "
           "pre-2022 provinces (counts summed); Kalimantan Utara and Papua Selatan unemployment corrected to labour force "
           "minus employed. Boundaries: BIG / Dukcapil.")
    rdr = fig.canvas.get_renderer(); lines, cur = [], ""
    for wd in src.split():
        trial = f"{cur} {wd}".strip(); t = fig.text(0, 0, trial, fontsize=PT)
        if t.get_window_extent(rdr).width / fig.dpi > W - L - R and cur: lines.append(cur); cur = wd
        else: cur = trial
        t.remove()
    lines.append(cur)
    assert len(lines) <= 3, len(lines)
    fig.add_artist(plt.Line2D([fx(L), 1 - fx(R)], [fy(src_h - 0.08)] * 2, transform=fig.transFigure, color=st.RULE, lw=0.6))
    fig.text(fx(L), fy(0.05), "\n".join(lines), fontsize=PT, color=st.GREY, va="bottom", linespacing=1.3)

    small = [t for t in fig.findobj(Text) if t.get_text().strip() and t.get_fontsize() < PT - 1e-6]
    assert not small, [(t.get_text()[:30], t.get_fontsize()) for t in small]
    fig.savefig(out + ".png", dpi=300); fig.savefig(out + ".svg", metadata={"Date": None})
    plt.close(fig)


if __name__ == "__main__":
    build_legacy_charts()
    build_unemployment_map()
    print("figures written to", FIG)
