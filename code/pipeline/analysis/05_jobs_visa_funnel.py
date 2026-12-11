"""Step 5 - unit-group (4-digit ANZSCO) jobs-and-visa funnel and the final re-rank, 3 Dec 2026.

Outputs (data/outputs/ranking/): step1_demand_all_unit_groups.csv, step2_visa_pathway_unit_groups.csv,
                                 step3_5_visa_x_demand_categorised.csv, indonesian_penetration_index_9occ.csv,
                                 occupation_rerank_penetration.csv

Unit groups are used because job ads, projections and employment are all published at 4-digit level;
6-digit rows in the screen reuse unit-group figures, so counting jobs at 6-digit would double count.

Step 1  DEMAND (jobs)      Job openings = current job ads (JSA IVI, Oct 2026, 3-month avg)
                                         + projected new jobs May 2025 -> May 2030 (JSA projections)
Step 2  VISA (jobs)        Visa grants = primary 482 grants Jul-Dec 2025 (H1 2025-26), from Home Affairs BP0014
                                         complete pivot dataset (data/australia/home-affairs/bp0014_482_grants_by_unit_group.csv;
                                         replaces truncated BR0008 top-15 tables, eliminating artificial 0s and lower bounds).
                           Pathway gate = any occupation in the unit group on CSOL, 494 list, a labour agreement
                                          (aged care; Meat Industry LA for 831211/831212) or >= 3 of 13 DAMAs.
                           Unit groups with no pathway leave the funnel here.
Step 3  VISA x DEMAND      Score = sqrt( pct(job openings) x pct(visa grants) ), percentiles within the pathway set (0-100)
Step 4  CATEGORIES         Trades & hospitality = ANZSCO skill levels 2-3 (trade or diploma: Cert III/IV or Diploma, 3-4 yr apprenticeship + experience)
                           Care                 = skill levels 4-5 (Cert II/III or none; trainable in about 1 year or less)
                           Each category is sorted by Trainability (employment-weighted mean of occupation training scores).
Step 5  UNREALISTIC        Has a pathway and demand, but flagged unrealistic for the Talent Hub if any rule applies:
                           U1 State licence + compulsory onshore practical assessment (OSAP): Electricians 3411, Plumbers 3341
                           U2 Only route is DAMA and the DAMA gate test verdict is FAIL or UNPROVEN
                           U3 Too small to absorb cohorts: fewer than 5,000 employed nationally
                           U4 Fewer than 500 job openings (too few jobs, or employment shrinking)
                           U5 Child-safety and reputational risk (Child Carers)
                           U6 High employer trust needed before unsupervised work (ratings from data/outputs/ranking/apprentice_trust_analysis.csv)
                           U7 Needs a university or diploma-level qualification in Indonesia, or no Indonesian training route exists (incl. all 312x diploma technicians)
                           U8 Fewer than 50 primary 482 grants in six months (Jul-Dec 2025, BP0014)
Step 7  RE-RANK            Re-rank the top 9 priority groups (Visa x Demand >= 80), factoring in demonstrated
                           Indonesian sponsorship from BP0014 rather than the Census 2021 workforce stock.
                           Penetration score = percentile of (the group's Indonesian share of its FY2025-26
                           482 grants / the national Indonesian share) among all unit groups with >= 100 FY
                           grants - a fixed reference set, so the score does not depend on which groups qualify.
                           Adjusted score = 0.8 x Visa x Demand + 0.2 x penetration, both z-standardised so the
                           weights are proportional to each term's contribution, then re-expressed on the
                           Visa x Demand scale.
"""
import os, numpy as np, pandas as pd

from pathlib import Path
DATA = Path(__file__).resolve().parents[3] / "data"
OUT = DATA / "outputs" / "ranking"
OUT.mkdir(parents=True, exist_ok=True)
SC = DATA / "outputs" / "screen" / "academy_occupation_scores.csv"
J = lambda p: DATA / p

sc = pd.read_csv(SC, dtype={"anzsco_code": str})
sc["ug"] = sc.anzsco_code.str[:4]
# ANZSCO 2022 -> 2013 crosswalk for unit groups that JSA/ABS still publish on 2013 codes (agriculture)
XW = {"3625": "3622", "3626": "3622", "3627": "3622", "3633": "3612"}
sc["ug"] = sc.ug.replace(XW)
sc.loc[sc.ug.str[:2] == "84", "ug"] = "841"   # 2022 farm/forestry/garden worker groups -> 2013 minor group 841
dama = pd.read_csv(J("outputs/dama/occupation_dama_penetration.csv"), dtype={"anzsco": str})[["anzsco", "number_of_damas_confirmed"]]
gate = pd.read_csv(J("outputs/dama/high_potential_dama_occupations.csv"), dtype={"anzsco": str})[["anzsco", "gate_verdict"]]
sc = sc.merge(dama, left_on="anzsco_code", right_on="anzsco", how="left").drop(columns="anzsco")
sc = sc.merge(gate, left_on="anzsco_code", right_on="anzsco", how="left").drop(columns="anzsco")
sc["number_of_damas_confirmed"] = sc.number_of_damas_confirmed.fillna(0)

prof = pd.read_csv(J("australia/jsa/occupation_profile.csv"), dtype={"anzsco_code": str})
proj = pd.read_csv(J("australia/jsa/employment_projections_occupation.csv"), dtype={"anzsco_code": str})
ivi = pd.read_csv(J("australia/jsa/ivi_occupation_state_latest.csv"), dtype={"anzsco_code": str}).rename(columns={"vacancies_latest": "current_vacancies"})
emp = prof[prof.anzsco_code.str.len() == 4].set_index("anzsco_code").employed
emp["841"] = prof[(prof.anzsco_code.str.len() == 4) & prof.anzsco_code.str.startswith("841")].employed.sum()
pj = proj[proj.anzsco_code.str.len().isin([3, 4])].set_index("anzsco_code")
ads = ivi[(ivi.state == "Australia") & (ivi.anzsco_code.str.len() == 4)].set_index("anzsco_code").current_vacancies
ads["841"] = ads[ads.index.str.startswith("841")].sum()
bp = pd.read_csv(J("australia/home-affairs/bp0014_482_grants_by_unit_group.csv"), dtype={"unit_group": str})
grants = bp.set_index("unit_group")["grants_482_h1_2025_26"]  # complete Home Affairs BP0014 primary 482 grants (Jul-Dec 2025)

MILA = {"831211", "831212"}
def occ_route(r):
    if r.pathway.startswith("Core Skills"): return 4, "CSOL"
    if r.pathway.startswith("Regional"): return 3, "494 regional"
    if r.pathway.startswith("Labour agreement"): return 2, "Labour agreement"
    if r.anzsco_code in MILA: return 2, "Labour agreement (MILA)"
    if r.number_of_damas_confirmed >= 3: return 1, f"DAMA ({int(r.number_of_damas_confirmed)})"
    return 0, "None"
sc[["route_rank", "route"]] = sc.apply(lambda r: pd.Series(occ_route(r)), axis=1)

rows = []
for ug, g in sc.groupby("ug"):
    best = g.sort_values(["route_rank", "employed"], ascending=False).iloc[0]
    w = g.employed.fillna(0) + 1
    # mode() tie-break note: 9 of 132 unit groups span more than one skill level; pandas takes the
    # lowest mode silently. The only pathway-set group with a tied mode is Child Carers (4211),
    # removed by rule U5 regardless, so the silent tie-break has no effect on the final nine.
    rows.append(dict(
        unit_group=ug, title=None, skill_level=int(g.skill_level.mode().iloc[0]), sector=g.sector.mode().iloc[0],
        employed=emp.get(ug, np.nan), job_ads=ads.get(ug, np.nan),
        new_jobs_2025_30=pj.change_2025_2030.get(ug, np.nan), growth_pct=pj.projected_growth_2025_2030_pct.get(ug, np.nan),
        visa_grants=grants.get(ug, 0.0), best_route=best.route, route_rank=best.route_rank,
        route_via=best.occupation if best.route_rank > 0 else "",
        dama_verdict=g.gate_verdict.dropna().iloc[0] if g.gate_verdict.notna().any() else "",
        trainability=round(np.average(g.training_score, weights=w), 1),
        occupations="; ".join(g.sort_values("employed", ascending=False, kind="stable").occupation.head(4))))
u = pd.DataFrame(rows)
titles = prof.set_index("anzsco_code").occupation
u["title"] = u.unit_group.map(titles)
u.loc[u.unit_group == "841", "title"] = "Farm, Forestry and Garden Workers (minor group)"
u.loc[u.unit_group == "3622", "title"] = "Gardeners, Arborists and Landscape Gardeners"
u.loc[u.unit_group.isin(["3631", "3632"]), "title"] = u.unit_group.map({"3631": "Senior Crop, Forestry and Aquaculture Workers (2022, no data)", "3632": "Senior Livestock Farm Workers (2022, no data)"})
u["job_openings"] = (u.job_ads.fillna(0) + u.new_jobs_2025_30.fillna(0)).round(0)

# Step 1
u["s1_demand_rank"] = u.job_openings.rank(ascending=False, method="min").astype(int)
# Step 2
u["has_pathway"] = u.route_rank > 0
e = u[u.has_pathway].copy()
e["s2_visa_rank"] = e.visa_grants.rank(ascending=False, method="min").astype(int)
# Step 3
pct = lambda s: s.rank(pct=True, method="average") * 100
e["pct_demand"] = pct(e.job_openings).round(1)
e["pct_visa"] = pct(e.visa_grants).round(1)
e["visa_x_demand"] = np.sqrt(e.pct_demand * e.pct_visa).round(1)
e["s3_rank"] = e.visa_x_demand.rank(ascending=False, method="min").astype(int)
# Step 4
e["category"] = np.where(e.skill_level <= 3, "Trades & hospitality", "Care")
# Step 4b CERTIFIABILITY: years of training/experience before recognised as a professional
#   from_scratch_years  = nominal apprenticeship/traineeship term in Australia (Tasmania State Growth nominal-term list)
#   experience_years    = ANZSCO: >=3 yrs relevant experience substitutes for a skill level 2 or 3 qualification,
#                         >=1 yr for skill level 4, none for skill level 5
QUAL = {"3212": ("AUR30620", 48), "3211": ("AUR30320", 48), "3223": ("MEM31925", 48), "3232": ("MEM30219", 48),
        "3312": ("CPC30326", 48), "3311": ("CPC33020", 48), "3332": ("CPC31020", 48), "3322": ("CPC30620", 48),
        "3334": ("CPC31320", 48), "3941": ("MSF30322", 48), "3421": ("UEE32225", 48), "3514": ("SIT30821", 36),
        "3511": ("FBP30521", 48), "3512": ("AMP30815", 48), "4211": ("CHC30121", 24), "4231": ("CHC33021", 24),
        "4233": ("CHC33021", 24), "7212": ("RII30820", 36), "7331": ("TLI31222", 24), "3411": ("UEE30820", 48),
        "3341": ("CPC32420", 48), "3513": ("SIT40521", 48)}
DEFAULT = {2: 48, 3: 48, 4: 24, 5: 6}
e["qualification"] = e.unit_group.map(lambda x: QUAL.get(x, ("default by skill level", None))[0])
e["from_scratch_years"] = e.apply(lambda r: (QUAL.get(r.unit_group, (None, None))[1] or DEFAULT[r.skill_level]) / 12, axis=1)
e["experience_years"] = e.skill_level.map({2: 3, 3: 3, 4: 1, 5: 0})
e["certifiability_rank"] = e.experience_years.rank(method="min").astype(int)

# Step 5
U5_CHILD = {"4211"}                     # Child Carers: WWCC 'no card, no start', National Early Childhood Worker Register (Feb 2026)
U6_TRUST = {"7331": "trust High", "7212": "trust Medium + DAMA-only", "8217": "trust High", "7122": "trust Medium-High + DAMA-only"}  # trust ratings: data/outputs/ranking/apprentice_trust_analysis.csv
U7_STREAM = {"3999", "3611", "3613", "3995", "3121", "3122", "3123", "3125", "3126", "3129"}  # needs a degree/diploma-level qualification in Indonesia or has no Indonesian training route (vet nurses, optical dispensers, track riders, sound technicians;
#  all ANZSCO 312x skill level 2 building/engineering technicians & draftspersons: AQF Diploma in Australia / D3 polytechnic diploma in Indonesia)
U8_BULK_LA_EXCEPTION = set()  # add a unit group here if a large employer recruits it in bulk under an existing labour agreement
def flags(r):
    f = []
    if r.unit_group in ("3411", "3341"): f.append("U1 licence + onshore practical assessment")
    if r.route_rank == 1 and r.dama_verdict in ("FAIL", "UNPROVEN"): f.append(f"U2 DAMA gate {r.dama_verdict}")
    if r.employed < 5000: f.append("U3 <5,000 employed")
    if r.job_openings < 500: f.append("U4 <500 job openings (shrinking or too few jobs)")
    if r.unit_group in U5_CHILD: f.append("U5 child-safety and reputational risk")
    if r.unit_group in U6_TRUST: f.append("U6 high employer trust needed (" + U6_TRUST[r.unit_group] + ")")
    if r.unit_group in U7_STREAM: f.append("U7 degree-level or no training route in Indonesia")
    if r.visa_grants < 50 and r.unit_group not in U8_BULK_LA_EXCEPTION: f.append("U8 <50 primary 482 grants in 6 months")
    return "; ".join(f)
e["unrealistic_reason"] = e.apply(flags, axis=1)
e["final_group"] = np.where(e.unrealistic_reason != "", "Unrealistic", e.category)

u.sort_values("s1_demand_rank").to_csv(f"{OUT}/step1_demand_all_unit_groups.csv", index=False)
e.sort_values("s2_visa_rank").to_csv(f"{OUT}/step2_visa_pathway_unit_groups.csv", index=False)
e.sort_values("s3_rank").to_csv(f"{OUT}/step3_5_visa_x_demand_categorised.csv", index=False)

pd.set_option("display.width", 260); pd.set_option("display.max_colwidth", 45)
print("UGs:", len(u), "with pathway:", len(e))
print("\nSTEP1\n", u.sort_values("s1_demand_rank").head(25)[["s1_demand_rank", "title", "unit_group", "skill_level", "employed", "job_ads", "new_jobs_2025_30", "job_openings", "best_route"]].to_string(index=False))
print("\nSTEP2\n", e.sort_values("s2_visa_rank").head(25)[["s2_visa_rank", "title", "visa_grants", "best_route", "route_via", "job_openings"]].to_string(index=False))
print("\nSTEP3-5\n", e.sort_values("s3_rank").head(40)[["s3_rank", "title", "skill_level", "job_openings", "visa_grants", "visa_x_demand", "trainability", "final_group", "unrealistic_reason"]].to_string(index=False))


# ==================================================================================================
# Step 6b: Indonesian penetration index (ABS Census 2021, employed persons by birthplace)
#   index = (country-born share of the occupation) / (country-born share of all employed persons)
#   1.0 = the occupation employs that country's migrants at the national average rate
# ==================================================================================================
c = pd.read_csv(J("australia/abs/census2021_occupation_by_birthplace.csv"))
occ = c[(c.table == "occupations") & (c.occupation != "Total")].copy()
emp_all = c[c.occupation == "Employed total (sum of codes 1-8, derived)"].iloc[0]
COUNTRIES = [("indonesia", "Indonesia"), ("philippines", "Philippines"), ("vietnam", "Vietnam"), ("india", "India")]
pi = pd.DataFrame({"occupation": occ.occupation, "all_birthplaces": occ.All_birthplaces})
for k, col in COUNTRIES:
    pi[k] = occ[col]
for k, col in COUNTRIES:
    share = occ[col] / occ.All_birthplaces * 100
    pi[f"{k}_share_pct"] = share.round(2)
    pi[f"{k}_pi"] = (share / (emp_all[col] / emp_all.All_birthplaces * 100)).round(2)
pi.sort_values("indonesia_pi", ascending=False).to_csv(OUT / "indonesian_penetration_index_9occ.csv", index=False)

# ==================================================================================================
# Step 7: re-rank the final occupations by demonstrated Indonesian sponsorship (Home Affairs BP0014)
#   ind_index          the group's Indonesian share of its FY2025-26 primary 482 grants, divided by
#                      the national Indonesian share. 1.0 = Indonesians are sponsored in this
#                      occupation at the national average rate. This replaces the Census 2021
#                      penetration index, which measured the existing Indonesia-born workforce
#                      (students, permanent residents, family stream) rather than the sponsored
#                      pipeline, and was counted on 10 Aug 2021 while the border was closed to most
#                      temporary visa holders. The census index is kept as a comparison column and
#                      still drives figure 02 (Step 6b).
#   penetration_score  percentile of ind_index among all unit groups with >= MIN_FY_GRANTS grants -
#                      a fixed reference set, so the score does not depend on which groups reach
#                      this step (min-max scaling across the final 9 did, and forced the extremes
#                      to 0 and 100 regardless of how close the underlying values were).
#   adjusted_score     0.8 x Visa x Demand + 0.2 x penetration, both z-standardised first. Without
#                      standardising, the two terms are not on comparable spreads - visa_x_demand
#                      spans about 17 points across the final nine - and the 0.2 term carried 68%
#                      of the variance. Standardising makes the contributions proportional to the
#                      weights (sd ratio 4:1). Re-expressed on the Visa x Demand scale to read.
# ==================================================================================================
MIN_FY_GRANTS = 100  # reference-set floor; the ranking is unchanged at 50, 200 and 500
d = pd.read_csv(f"{OUT}/step3_5_visa_x_demand_categorised.csv")
pen = pd.read_csv(OUT / "indonesian_penetration_index_9occ.csv")
names = {4233:"Nursing Support and Personal Care Workers",3212:"Motor Mechanics",4231:"Aged and Disabled Carers",
         3232:"Metal Fitters and Machinists",3312:"Carpenters and Joiners",3514:"Cooks",
         3223:"Structural Steel and Welding Trades Workers",3322:"Painting Trades Workers",3513:"Chefs"}
d = d[d.unit_group.isin(names)][["unit_group","title","visa_x_demand","s3_rank"]].copy()
d["unit_group"] = d.unit_group.astype(str)

bpc = bp.dropna(subset=["unit_group"])  # exclude the 'Not Specified' bucket from the national rate
NAT_IND_SHARE = bpc.grants_482_fy_2025_26_indonesia.fillna(0).sum() / bpc.grants_482_fy_2025_26.sum()
ref = bpc[bpc.grants_482_fy_2025_26 >= MIN_FY_GRANTS]
ref_idx = np.sort((ref.grants_482_fy_2025_26_indonesia.fillna(0) / ref.grants_482_fy_2025_26 / NAT_IND_SHARE).to_numpy())

d = d.merge(bpc[["unit_group","grants_482_fy_2025_26","grants_482_fy_2025_26_indonesia"]], on="unit_group", how="left")
d["indonesian_grants_fy"] = d.grants_482_fy_2025_26_indonesia.fillna(0).astype(int)
share = d.grants_482_fy_2025_26_indonesia.fillna(0) / d.grants_482_fy_2025_26
d["ind_share_pct"] = (100 * share).round(2)
ind_index = share / NAT_IND_SHARE
d["ind_index"] = ind_index.round(3)
lo = np.searchsorted(ref_idx, ind_index.to_numpy(), "left")
hi = np.searchsorted(ref_idx, ind_index.to_numpy(), "right")
d["penetration_score"] = ((lo + hi) / 2 / len(ref_idx) * 100).round(1)

d = d.merge(pen[["occupation","indonesia_pi"]], left_on="title", right_on="occupation", how="left").rename(
    columns={"indonesia_pi": "census_2021_pi"}).drop(columns="occupation")

z = lambda s: (s - s.mean()) / s.std(ddof=0)
blend = 0.8 * z(d.visa_x_demand) + 0.2 * z(d.penetration_score)
d["adjusted_score"] = (d.visa_x_demand.mean() + blend * d.visa_x_demand.std(ddof=0)).round(1)
d = d.sort_values("adjusted_score", ascending=False)
d["new_rank"] = range(1, len(d)+1)
d = d.rename(columns={"s3_rank":"old_rank_visa_x_demand"})
cols = ["new_rank","unit_group","title","visa_x_demand","old_rank_visa_x_demand","indonesian_grants_fy",
        "grants_482_fy_2025_26","ind_share_pct","ind_index","penetration_score","census_2021_pi","adjusted_score"]
d[cols].to_csv(OUT / "occupation_rerank_penetration.csv", index=False)

# ---- Invariant checks (U39 / U40)
_s35 = pd.read_csv(f"{OUT}/step3_5_visa_x_demand_categorised.csv")
assert int(_s35["has_pathway"].sum()) == 67, f"Expected 67 pathway unit groups, got {int(_s35['has_pathway'].sum())}"
_real = _s35[_s35["unrealistic_reason"].isna() | (_s35["unrealistic_reason"].astype(str).str.strip() == "")]
assert len(_real) == 18, f"Expected 18 realistic unit groups, got {len(_real)}"
EXPECTED_FINAL_NINE = {"3513", "4233", "3514", "4231", "3212", "3232", "3223", "3312", "3322"}
assert set(d["unit_group"].astype(str)) == EXPECTED_FINAL_NINE, f"Final nine mismatch: {set(d['unit_group'])}"
assert d.iloc[0]["unit_group"] == "3513", f"Expected Chefs (3513) rank 1, got {d.iloc[0]['unit_group']}"
for _col in ["pct_demand", "pct_visa", "visa_x_demand"]:
    assert (_s35[_col].dropna() >= 0).all() and (_s35[_col].dropna() <= 100.0).all(), f"{_col} exceeds [0, 100]"
for _col in ["penetration_score", "adjusted_score"]:
    assert (d[_col] >= 0).all() and (d[_col] <= 100.0).all(), f"{_col} exceeds [0, 100]"

print(f"national Indonesian share of 482 grants {100*NAT_IND_SHARE:.2f}%; "
      f"penetration percentiled against {len(ref_idx)} unit groups with >= {MIN_FY_GRANTS} FY grants")
print(d[["new_rank","title","visa_x_demand","indonesian_grants_fy","ind_share_pct","ind_index","penetration_score","census_2021_pi","adjusted_score"]].to_string(index=False))
