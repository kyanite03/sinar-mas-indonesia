"""Step 1 - occupation screen: 407 occupations at skill levels 2-5 (v1 scores and ranks use the 379 at levels 3-5), plus the v1 pillar rankings.

Outputs: data/outputs/screen/academy_occupation_scores.csv, data/outputs/screen/v1_pillar_rankings.csv
Run from anywhere: python3 code/data_pipeline/analysis/01_occupation_screen.py

Screen history:
Scores blue-collar ANZSCO occupations (6-digit) on demand, growth, training, migration.
Inputs: cleaned CSVs only (+ one policy parameter: CSIT from 1 Jul 2026).
v2: adds live vacancies, 2025 state shortage breadth, DEWR apprenticeship priority list.
v3.1: fixes ANZSCO 2022 split skill levels ("3 Aus,4 NZ") that were being dropped (e.g. Cook).
v3: vacancies from JSA Internet Vacancy Index (replaces keyword totals); ageing (EQ07a) in growth;
    Your Career salary fallback + future-demand label; regional vacancy share; 2022-first code joins.
"""
import glob, os, numpy as np, pandas as pd
from pathlib import Path
DATA = Path(__file__).resolve().parents[3] / "data"
OUT = DATA / "outputs" / "screen" / "academy_occupation_scores.csv"
OUT.parent.mkdir(parents=True, exist_ok=True)
CSIT = 79423  # Core Skills Income Threshold, nominations lodged 1 Jul 2026 - 30 Jun 2027
_FILES = {os.path.basename(p): p for d in ("australia", "market") for p in glob.glob(f"{DATA / d}/**/*.csv", recursive=True)}
rd = lambda f: pd.read_csv(_FILES[f], dtype=str)
num = lambda s: pd.to_numeric(s, errors="coerce")
def pct(s):
    """Percentile (0-100) within the v1 universe: skill levels 3-5, the 379 occupations the v1 screen was built on.
    Skill level 2 rows (added for the v2 funnel, 9 Dec 2026) are placed against that distribution, so adding them
    leaves every v1 score and rank unchanged."""
    m = df.loc[s.index, "skill_level"].astype(int) >= 3
    base = s[m]
    out = base.rank(pct=True) * 100
    b = np.sort(base.dropna().to_numpy()); n = len(b)
    oth = s[~m]
    placed = pd.Series([(np.searchsorted(b, x, "left") + np.searchsorted(b, x, "right") + 1) / 2 / n * 100 if pd.notna(x) else np.nan
                        for x in oth], index=oth.index, dtype=float).clip(upper=100.0)  # clamp: a level-2 value above every level>=3 value must not exceed 100
    return pd.concat([out, placed]).reindex(s.index)

so = rd("shortage_status_occupation.csv")
ug = rd("shortage_status_unit_group.csv")
vis = rd("visa_occupation_lists.csv")
proj = rd("employment_projections_occupation.csv")
prof = rd("occupation_profile.csv")
bp = rd("bp0014_482_grants_by_unit_group.csv")
st25 = rd("shortage_status_occupation_2025_by_state.csv")
wal = rd("job_listings.csv")
wal = wal[wal.source == "Workforce Australia"].copy()
app = rd("apprenticeship_priority_occupations.csv")
ivi = rd("ivi_occupation_state_latest.csv")
ivr = rd("ivi_occupation_remoteness_latest.csv")
age = rd("employment_age_by_occupation_submajor.csv")
struct = rd("anzsco_2022_structure.csv")
yc = rd("your_career_profiles.csv")

# ---- universe: all ANZSCO 2022 occupations in major groups 3,4,7,8 at skill levels 2-5
#      (skill level 2 added 9 Dec 2026 so Chef and other diploma-level trades go through the v2 funnel;
#       the v1 scores and ranks below still use skill levels 3-5 only).
# (Built from the ANZSCO structure, not the OSL: the OSL does not rate skill level 5, so building from it
#  silently dropped labourers, kitchenhands, farm and meat process workers.)
# Australian skill level: some ANZSCO 2022 rows read e.g. "3 Aus,4 NZ" -> take the Australian value
struct["skill_level"] = struct.skill_level.str.extract(r"(\d)\s*Aus", expand=False).fillna(struct.skill_level.str[0])
df = struct[struct.major_group_code.isin(list("3478")) & struct.skill_level.isin(list("2345"))][
    ["anzsco_code", "occupation", "skill_level", "major_group_code"]].copy()
df["occupation"] = df.occupation.str.replace(r" \(Aus\).*$", "", regex=True).str.strip()
drop = ("311", "313", "391", "411", "422", "44", "45")
df = df[~df.anzsco_code.str.startswith(drop) & ~df.occupation.str.contains(" nfd$", regex=True)]
df = df.merge(so[["anzsco_code", "shortage_rating"]], on="anzsco_code", how="left").rename(columns={"shortage_rating": "osl_rating"})
df["osl_rating"] = df.osl_rating.fillna(pd.Series(np.where(df.skill_level == "5", "not rated (skill level 5)", "not on OSL"), index=df.index))
df["skill_level"] = df.skill_level.astype(int)

# ---- visa list (match on 2022 code first, else 2013)
vis = vis.drop_duplicates("anzsco_code")
v22 = vis.set_index("anzsco_code")
df = df.join(v22[["anzsco_2013_code", "lists", "on_csol", "on_rol", "on_rsms_rol",
                  "visa_186_direct", "visa_494_employer", "visa_190", "visa_491_state",
                  "assessing_authority"]], on="anzsco_code")
# 2022 -> 2013 code: visa list mapping, else exact title match to the 2013-coded JSA occupation profile
# (needed for the farm/garden worker codes that ANZSCO 2022 renumbered 841x -> 842x/843x)
t13 = prof[prof.anzsco_level == "6"].assign(t=lambda x: x.occupation.str.lower().str.strip()).drop_duplicates("t").set_index("t").anzsco_code
df["code2013"] = df.anzsco_2013_code.fillna(df.occupation.str.lower().str.strip().map(t13)).fillna(df.anzsco_code)
b = lambda c: df[c].fillna("False").eq("True")

# ---- 4-digit joins (projections/profile are ANZSCO 2013 structure) with fallback up the hierarchy
pj = proj.set_index("anzsco_code")
def proj_lookup(code):
    for k in (code[:4], code[:3], code[:2]):
        if k in pj.index:
            return k
    return None
def proj_lookup2(c22, c13):
    if c22[:4] in pj.index: return c22[:4]
    return proj_lookup(c13)
df["proj_code"] = [proj_lookup2(a, b_) for a, b_ in zip(df.anzsco_code, df.code2013)]
for c in ["employment_2025", "change_2025_2030", "projected_growth_2025_2030_pct"]:
    df[c] = num(df.proj_code.map(pj[c]))
df["growth_level_used"] = df.proj_code.str.len().map({4: "unit group", 3: "minor group", 2: "sub-major group"})

p6 = prof[prof.anzsco_level == "6"].set_index("anzsco_code")
p4 = prof[prof.anzsco_level == "4"].set_index("anzsco_code")
def prof_val(code, col):
    for idx, k in ((p6, code), (p4, code[:4])):
        if k in idx.index and pd.notna(idx.loc[k, col]):
            return idx.loc[k, col]
    return np.nan
for c in ["employed", "median_full_time_weekly_earnings", "edu_postgrad_pct", "edu_bachelor_pct",
          "edu_diploma_pct", "edu_cert_iii_iv_pct", "edu_year10_below_pct", "median_age"]:
    df[c] = num(df.code2013.map(lambda x: prof_val(x, c)))
df["employed"] = df.employed.fillna(df.employment_2025)
ycs = yc.set_index("anzsco_code")
df["annual_ft_earnings"] = (df.median_full_time_weekly_earnings.fillna(num(df.anzsco_code.map(ycs.avg_weekly_salary)))) * 52
df["future_demand_yourcareer"] = df.anzsco_code.map(ycs.future_demand)

# ---- 482 grants Jul-Dec 2025 (H1 2025-26): unified with 05_jobs_visa_funnel.py on complete Home Affairs BP0014
bp["g"] = num(bp.grants_482_h1_2025_26).fillna(0)
bp_grants = bp.dropna(subset=["unit_group"]).groupby("unit_group")["g"].sum()
df["grants_482_h2_2025"] = df.anzsco_code.str[:4].map(bp_grants).fillna(df.code2013.str[:4].map(bp_grants)).fillna(0)

# ---- state breadth (2025 OSL is the latest state view): states/territories in full or regional shortage, of 8
br = st25.set_index("anzsco_code").states_in_regional_or_full_shortage_2025.fillna("")
df["states_in_shortage_2025"] = df.anzsco_code.map(br).fillna("").map(lambda x: len([t for t in x.split(";") if t]))

# ---- vacancies: JSA Internet Vacancy Index, Oct 2026, 3-month average, ANZSCO 2022 unit groups (national)
iv = ivi[(ivi.state == "Australia") & (ivi.suppressed != "True")].set_index("anzsco_code")
ug22 = df.anzsco_code.str[:4].where(df.anzsco_code.str[:4].isin(iv.index), df.code2013.str[:4])
ok = ug22.isin(iv.index)
df["vacancies_ivi_unit_group"] = num(ug22.map(iv.vacancies_latest))
df["vacancy_level_used"] = np.where(ok, "unit group", None)
# fallback for codes ANZSCO 2022 renumbered (farm/forestry/garden 842x/843x, senior farm 363x, 3625-3627,
# 4319): IVI minor-group total divided by its number of unit groups (an average unit group's vacancies)
ivn = iv.assign(v=num(iv.vacancies_latest), m=iv.index.str[:3])
ivn = ivn[ivn.index.str.len() == 4]
minor_avg = ivn.groupby("m").v.mean()
mmap = {"842": "841", "843": "841", "363": "362"}
mcode = df.anzsco_code.str[:3].replace(mmap)
fb = ~ok & mcode.isin(minor_avg.index)
df.loc[fb, "vacancies_ivi_unit_group"] = mcode[fb].map(minor_avg).round(1)
df.loc[fb, "vacancy_level_used"] = "minor group avg"
df["vacancy_change_12m_pct"] = num(ug22.map(iv.change_12m_pct))
df["vacancy_change_5y_pct"] = num(ug22.map(iv.change_5y_pct))
ug_emp = num(ug22.where(ok).map(pj.employment_2025))
ug_emp = ug_emp.fillna(num(mcode.map(pj.employment_2025)) / mcode.map(ivn.groupby("m").size())).fillna(df.employed)
df["vacancy_rate_pct"] = (100 * df.vacancies_ivi_unit_group / ug_emp).round(2)
rr = ivr[(ivr.classification == "Remoteness") & (ivr.anzsco_level == "4")].pivot_table(
    index="anzsco_code", columns="area", values="vacancies_latest", aggfunc=lambda x: num(x).sum())
df["regional_vacancy_share_pct"] = (100 * ug22.map(rr["Regional"] / (rr["Regional"] + rr["Major City"]))).round(1)
wal["ug"] = wal.anzsco_code.str[:4]
vis_ads = wal[wal.mentions_visa_or_sponsorship == "True"].groupby("ug").size()
df["wa_ads_mentioning_visa"] = df.code2013.str[:4].map(vis_ads).fillna(0).astype(int)

# ---- DEWR apprenticeship priority list: exact ANZSCO title match from the CSV, plus exact title match
# against this universe's (ANZSCO 2022) titles to recover some of the 41 unmatched
norm = lambda x: str(x).lower().replace("-", " ").strip()
# OSCA titles that renamed an existing ANZSCO occupation (unambiguous 1:1 renames only)
XWALK = {"Automotive Technician (General)": "321211", "Diesel Technician": "321212",
         "Motorcycle Technician": "321213", "Small Engine Technician": "321214",
         "Air Conditioning and Refrigeration Technician": "342111", "Mechanical Services Plumber": "334112",
         "Disability Support Worker": "423111", "Community Aged Care Support Worker": "423111",
         "Early Childhood Educator": "421111"}
app["anzsco_code_title_match"] = app.anzsco_code_title_match.fillna(app.occupation.map(XWALK))
app_codes = set(app.anzsco_code_title_match.dropna())
app_titles = {norm(t): r for t, r in zip(app.occupation, app.housing_construction_apprenticeship)}
df["apprenticeship_priority"] = df.anzsco_code.isin(app_codes) | df.code2013.isin(app_codes) | df.occupation.map(norm).isin(app_titles)
hc_codes = set(app.loc[app.housing_construction_apprenticeship == "True", "anzsco_code_title_match"].dropna())
df["housing_construction_apprenticeship"] = df.anzsco_code.isin(hc_codes) | df.occupation.map(lambda t: app_titles.get(norm(t)) == "True")

# ================= SCORES (0-100) =================
# DEMAND: OSL 2026 6-digit shortage (national > regional-only), unit-group shortage as backstop,
# plus market depth (employment size) - a shortage in a 150k-worker occupation absorbs more placements.
rated = df.osl_rating.isin(["S", "R", "M", "NS"])
short = df.osl_rating.map({"S": 100, "R": 65, "M": 65, "NS": 0}).fillna(0)
ugr = df.anzsco_code.str[:4].map(ug.set_index("anzsco_code").shortage_rating).map({"S": 40, "R": 25}).fillna(0)
short = np.maximum(0.75 * short + 0.25 * df.states_in_shortage_2025 / 8 * 100, ugr)
scale = pct(np.log1p(df.employed.fillna(0)))
# vacancy signal: volume (50%), intensity = vacancies per worker (30%), 12-month momentum (20%)
vac = 0.5 * pct(np.log1p(df.vacancies_ivi_unit_group)) + 0.3 * pct(df.vacancy_rate_pct) + 0.2 * pct(df.vacancy_change_12m_pct).fillna(50)
# where a live-vacancy signal exists: 50% shortage, 20% scale, 30% vacancies; otherwise 70/30 (no penalty for no coverage)
# rated: 50% shortage, 20% scale, 30% vacancies.  Not rated by the OSL (skill level 5 / not listed): 40% scale, 60% vacancies
df["demand_score"] = np.where(rated, np.where(vac.notna(), 0.5 * short + 0.2 * scale + 0.3 * vac, 0.7 * short + 0.3 * scale),
                              np.where(vac.notna(), 0.4 * scale + 0.6 * vac, scale))

# GROWTH: 5-yr (2025-30) JSA projection - % growth (60%) and absolute new jobs (40%)
# + replacement demand: share of the sub-major group's workers aged 55+ (EQ07a) who retire out within ~10 years
age["n"] = num(age.employed_total_4qtr_avg)
older = age[age.age_group.isin(["55-64 years", "65 years and over"])].groupby("occupation_submajor").n.sum()
age55 = 100 * older / age.groupby("occupation_submajor").n.sum()
sm = df.anzsco_code.map(struct.set_index("anzsco_code").submajor_group)
df["share_aged_55plus_pct"] = sm.map(age55).round(1)
df["growth_score"] = (0.5 * pct(df.projected_growth_2025_2030_pct) + 0.3 * pct(df.change_2025_2030)
                      + 0.2 * pct(df.share_aged_55plus_pct).fillna(50)).fillna(0)

# TRAINING: how feasibly an academy can produce a job-ready worker.
# ANZSCO skill level (5 = Cert I/short course ... 3 = Cert III + apprenticeship) and
# share of the current workforce NOT holding diploma/degree (lower formal barrier).
lvl = df.skill_level.map({5: 100, 4: 85, 3: 55, 2: 35})
nondeg = 100 - df[["edu_postgrad_pct", "edu_bachelor_pct", "edu_diploma_pct"]].sum(axis=1, min_count=1)
# + DEWR apprenticeship priority: defined national qualifications (TGA codes) an academy can align its curriculum to
df["training_score"] = 0.55 * lvl + 0.30 * nondeg.fillna(nondeg[df.skill_level >= 3].median()) + 15 * df.apprenticeship_priority

# MIGRATION: real visa pathway for an Indonesian worker.
# Under complete BP0014, require >= 70 primary 482 grants in 6 months to classify an unlisted
# occupation as having an active broad labour-agreement pathway (captures ACILA carers/PCWs and
# transport LAs while excluding niche Fishing LA / ad-hoc grants, preserving the 67-group pathway set).
LA_MIN_GRANTS = 70
la = df.grants_482_h2_2025.ge(LA_MIN_GRANTS) & df.lists.isna()   # active labour-agreement route in use
base = np.select([b("on_csol"), b("on_rol") | b("visa_494_employer"), la, b("on_rsms_rol")], [55, 30, 30, 20], 0)
df["pathway"] = np.select([b("on_csol"), b("on_rol") | b("visa_494_employer"), la, b("on_rsms_rol"), df.lists.notna()],
    ["Core Skills list (482/186)", "Regional list only (494)", "Labour agreement (482 grants, no list)",
     "Regional RSMS list only", "Listed - limited visas"], "No standard pathway (LA/DAMA only)")
perm = 10 * b("visa_186_direct") + 5 * (b("visa_190") | b("visa_491_state"))
uptake = np.minimum(20 * np.log1p(df.grants_482_h2_2025) / np.log1p(df.grants_482_h2_2025[df.skill_level >= 3].max()), 20)  # scale fixed to the v1 universe (skill levels 3-5); cap at the documented 20 points (Chef exceeds the level>=3 ceiling)
wage = np.where(df.annual_ft_earnings >= CSIT, 10, np.where(df.annual_ft_earnings.isna(), 5, 0))
df["migration_score"] = np.clip(base + perm + uptake + wage, 0, 100)
df["meets_csit"] = np.where(df.annual_ft_earnings.isna(), "unknown",
                            np.where(df.annual_ft_earnings >= CSIT, "yes", "no"))

# ACADEMY: weighted geometric mean (all four rated 'Very High') so a near-zero on any
# dimension (e.g. no visa pathway) drags the occupation down instead of being averaged away.
S = ["demand_score", "growth_score", "training_score", "migration_score"]
df["academy_score"] = np.exp(np.log(df[S].clip(lower=5)).mean(axis=1))

# sector tag for the brief's priority sectors
def sector(c, name):
    n = name.lower()
    if c[:2] in ("33", "34") or c[:3] in ("312", "821", "712") or c[:4] in ("3311", "3312", "3221", "7212", "7213") or "construction" in n or "scaffold" in n: s = "Construction & Infrastructure"
    else: s = ""
    if c[:3] == "423": s = "Aged Care & Healthcare Support"
    if c[:3] in ("361", "362", "363", "841", "721") and c[:4] not in ("7212", "7213"): s = s or "Agriculture & Horticulture"
    if c[:4] in ("8312", "8313"): s = "Meat Processing"
    if c[:3] in ("351", "431", "851") or "chef" in n or "cook" in n: s = "Hospitality"
    if not s and (c[:2] in ("32", "39", "83", "71") or c[:3] in ("323", "839")): s = "Manufacturing"
    if not s and (c[:2] in ("73", "72", "74") or c[:3] in ("741", "733")): s = s or "Transport & Logistics"
    return s or "Other"
df["sector"] = [sector(c, n) for c, n in zip(df.anzsco_code, df.occupation)]

out = df.assign(**{k: df[k].round(1) for k in S + ["academy_score"]}).sort_values(["academy_score", "demand_score"], ascending=False, kind="stable")  # ties broken by current demand
# v1 rank: among the 379 skill level 3-5 occupations only, so the published v1 ranks stay fixed.
# Skill level 2 rows (used by the v2 funnel, not by v1) get no v1 rank.
v1 = out.skill_level >= 3
out.insert(0, "rank", pd.Series(pd.NA, index=out.index, dtype="Int64"))
out.loc[v1, "rank"] = range(1, v1.sum() + 1)
cols = ["rank", "occupation", "demand_score", "growth_score", "training_score", "migration_score", "academy_score",
        "anzsco_code", "sector", "skill_level", "osl_rating", "lists", "assessing_authority",
        "states_in_shortage_2025", "vacancies_ivi_unit_group", "vacancy_rate_pct", "vacancy_change_12m_pct",
        "vacancy_change_5y_pct", "vacancy_level_used", "regional_vacancy_share_pct", "apprenticeship_priority",
        "housing_construction_apprenticeship", "employed", "projected_growth_2025_2030_pct", "change_2025_2030", "growth_level_used", "share_aged_55plus_pct", "future_demand_yourcareer",
        "pathway", "grants_482_h2_2025", "wa_ads_mentioning_visa", "annual_ft_earnings", "meets_csit"]
# ---- Invariant checks (U39 / U40)
assert len(out) == 407, f"Expected 407 skill-level 2-5 occupations, got {len(out)}"
assert int(v1.sum()) == 379, f"Expected 379 v1 skill-level 3-5 occupations, got {int(v1.sum())}"
for _col in S + ["academy_score"]:
    assert out[_col].notna().all(), f"NaN values found in {_col}"
    assert (out[_col] >= 0).all() and (out[_col] <= 100.0).all(), f"{_col} out of [0, 100] bounds: min={out[_col].min()}, max={out[_col].max()}"

out[cols].to_csv(OUT, index=False)
print(out[cols[:13]].head(30).to_string(index=False))
print(len(out), out.sector.value_counts().to_dict())


# ==================================================================================================
# v1 pillar rankings
# Separate rankings for Job Demand, Trainability and Visa Access,
# the combined Talent Hub ranking and a weighting sensitivity test (v1 method, superseded by the
# v2 funnel in 05_jobs_visa_funnel.py; kept so the v1 vs v2 comparison in docs/METHODOLOGY.md (Part 1, §4.1) can be reproduced).
#
#
# Pillars (all 0-100, each sub-score floored at 5 before multiplying, as in the screen above):
#   Job Demand   J = sqrt(Demand x Growth)          (geometric mean of current and future demand)
#   Trainability T = Training score
#   Visa Access  V = Migration score
#   Combined     A = (Demand x Growth x Training x Migration)^(1/4)
#                  = J^0.50 x T^0.25 x V^0.25        (identical; this shows Job Demand carries half the weight)
# Sensitivity  A3 = (J x T x V)^(1/3)                (equal thirds)
# ==================================================================================================
d = pd.read_csv(OUT, dtype={"anzsco_code": str})
d = d[d.skill_level >= 3].copy()   # v1 universe: skill levels 3-5 (379 occupations)
f = lambda s: s.clip(lower=5)
d["job_demand"] = np.sqrt(f(d.demand_score) * f(d.growth_score)).round(1)
d["trainability"] = d.training_score
d["visa_access"] = d.migration_score
d["combined"] = d.academy_score
d["combined_equal_thirds"] = (f(d.job_demand) * f(d.trainability) * f(d.visa_access)) ** (1 / 3)
d["combined_equal_thirds"] = d.combined_equal_thirds.round(1)

rk = lambda s: s.rank(ascending=False, method="min").astype(int)
for c in ["demand_score", "growth_score", "job_demand", "trainability", "visa_access", "combined", "combined_equal_thirds"]:
    d[f"rank_{c}"] = rk(d[c])

# Band labels so each pillar can be read on its own
def band(s):
    return pd.cut(s, [-1, 39.999, 59.999, 74.999, 101], labels=["Low", "Medium", "High", "Very high"]).astype(str)
for c in ["job_demand", "trainability", "visa_access"]:
    d[f"{c}_band"] = band(d[c])

keep = ["occupation", "anzsco_code", "sector", "skill_level", "pathway",
        "demand_score", "growth_score", "job_demand", "trainability", "visa_access", "combined", "combined_equal_thirds",
        "rank_demand_score", "rank_growth_score", "rank_job_demand", "rank_trainability", "rank_visa_access",
        "rank_combined", "rank_combined_equal_thirds", "job_demand_band", "trainability_band", "visa_access_band",
        "osl_rating", "vacancies_ivi_unit_group", "employed", "projected_growth_2025_2030_pct",
        "grants_482_h2_2025", "annual_ft_earnings", "meets_csit"]
d = d.sort_values("rank_combined")
d[keep].to_csv(OUT.with_name("v1_pillar_rankings.csv"), index=False)

def md(df, cols, names):
    s = "| " + " | ".join(names) + " |\n|" + "---|" * len(names) + "\n"
    for _, r in df.iterrows():
        s += "| " + " | ".join(str(r[c]) for c in cols) + " |\n"
    return s

print("## Top 15 Job Demand\n", md(d.sort_values("rank_job_demand").head(15),
      ["rank_job_demand", "occupation", "demand_score", "growth_score", "job_demand", "rank_combined"],
      ["Rank", "Occupation", "Demand", "Growth", "Job Demand", "Combined rank"]))
print("## Top 15 Trainability\n", md(d.sort_values(["rank_trainability", "rank_combined"]).head(15),
      ["rank_trainability", "occupation", "skill_level", "trainability", "rank_combined"],
      ["Rank", "Occupation", "Skill level", "Trainability", "Combined rank"]))
print("## Top 15 Visa Access\n", md(d.sort_values(["rank_visa_access", "rank_combined"]).head(15),
      ["rank_visa_access", "occupation", "pathway", "grants_482_h2_2025", "visa_access", "rank_combined"],
      ["Rank", "Occupation", "Pathway", "482 grants Jul-Dec 2025", "Visa Access", "Combined rank"]))
top = d.head(20)
print("## Combined top 20\n", md(top, ["rank_combined", "occupation", "sector", "job_demand", "rank_job_demand", "trainability",
      "rank_trainability", "visa_access", "rank_visa_access", "combined", "rank_combined_equal_thirds"],
      ["Rank", "Occupation", "Sector", "Job Demand", "(rank)", "Trainability", "(rank)", "Visa Access", "(rank)", "Combined", "Equal-thirds rank"]))
t10 = set(d.nsmallest(10, "rank_combined").occupation); t10b = set(d.nsmallest(10, "rank_combined_equal_thirds").occupation)
print("Equal thirds: enters top10", t10b - t10, "leaves", t10 - t10b)
print("Spearman combined vs equal thirds:", round(d.rank_combined.corr(d.rank_combined_equal_thirds, method="spearman"), 3))
print("Bands:", {c: d[f"{c}_band"].value_counts().to_dict() for c in ["job_demand", "trainability", "visa_access"]})
for sec in ["Aged Care & Healthcare Support", "Hospitality", "Construction & Infrastructure", "Manufacturing", "Meat Processing", "Agriculture & Horticulture"]:
    print(sec, d[d.sector == sec].head(1)[["occupation", "rank_combined"]].values.tolist())
print(d[d.occupation.isin(["Aged or Disabled Carer", "Nursing Support Worker", "Personal Care Assistant", "Chef", "Earthmoving Plant Operator (General)", "Excavator Operator", "Truck Driver (General)", "Bricklayer", "Baker", "Pastrycook", "Driller", "Sheetmetal Trades Worker", "Metal Fabricator", "Welder (First Class)"])][
      ["occupation", "rank_demand_score", "rank_job_demand", "rank_trainability", "rank_visa_access", "rank_combined", "pathway"]].to_string())
