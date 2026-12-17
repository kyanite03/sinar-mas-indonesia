"""Step 6 - RTO partner ranking, experienced-worker pathway suitability and trainee pathway time to visa-ready.

The school has three streams (Care, Kitchen, Trades). Kitchen and Trades have two entry routes to the same
visa and employers: the experienced-worker pathway (RPL) and the trainee pathway (training plus a year of
documented paid work). Output file names keep their historical stream_b / stream_c labels.

Used by: docs/METHODOLOGY.md (Part 2) and the delivery-model figures (code/figures/figures.py).

Inputs  (data/market/):          rto_provider_evidence.csv, stream_c_course_duration.csv
        (data/outputs/ranking/):  occupation_rerank_penetration.csv  (final occupation order and score, from 05_jobs_visa_funnel.py)
Outputs (data/outputs/rto/):      rto_partner_ranking.csv, stream_b_suitability.csv, stream_c_time_to_visa.csv

RTO coverage score: all 10 priority occupations are weighted by rank, weight = 10 - rank
(rank 1 = 9 ... rank 10 Bakers and Pastrycooks = 0; all 10 on scope = 45).
Personal Care Workers and Aged Carers share one "care" qualification, so care carries both weights.
A provider gets the full weight where the qualification is on its Australian scope (Y), half where likely (L),
and 1.5x where it has verified in-person offshore delivery of that qualification (<occ>_offshore = Y).
Online-only delivery to offshore students (<occ>_offshore = "online") earns no bonus. Maximum 67.5.
Providers are ordered by tier first (1 = ongoing in Indonesia, 2 = past Indonesian projects, 3 = Asia-Pacific outside Indonesia,
4 = elsewhere, 5 = offshore advisory only; providers with no offshore activity are not listed), then by coverage.

Experienced-worker pathway suitability = 0.50 x final occupation score + 0.25 x Indonesian supply score + 0.25 x RTO evidence score.
  The three criteria are z-standardised across the six scored occupations before weighting, so the
  coefficients describe their actual influence; the result is re-expressed on the occupation-score scale.
  Supply: Verified = 100, Partial = 50 (Carpenters scored 50: Australian timber framing differs from Indonesian practice).
  RTO evidence: shortlisted providers (ranks 1-6) with Y for the occupation: 2+ = 100, 1 = 50, none = 0.
"""
import os
import pandas as pd
from pathlib import Path

D = Path(__file__).resolve().parents[3] / "data"
OUT = os.path.join(D, "outputs", "rto")
os.makedirs(OUT, exist_ok=True)

final = pd.read_csv(os.path.join(D, "outputs", "ranking", "occupation_rerank_penetration.csv"))
rto = pd.read_csv(os.path.join(D, "market", "rto_provider_evidence.csv"))
sc = pd.read_csv(os.path.join(D, "market", "stream_c_course_duration.csv"))

# ---- weights from the final occupation order ----
KEY = {4233: "pcw", 3514: "cook", 4231: "aged", 3212: "mech", 3232: "fitter", 3223: "welder", 3312: "carpenter", 3322: "painter", 3513: "chef"}
w = {KEY[u]: 10 - r for u, r in zip(final.unit_group, final.new_rank)}   # rank 1 -> 9 ... (9 ranked rows in the file)
w["baker"] = 10 - 10   # rank 10 Bakers and Pastrycooks (3511), outside the 9-row re-rank file -> weight 0
weights = {"care": w["pcw"] + w["aged"], "cook": w["cook"], "mech": w["mech"], "fitter": w["fitter"],
           "welder": w["welder"], "carpenter": w["carpenter"], "painter": w["painter"], "chef": w["chef"],
           "baker": w["baker"]}
assert len(w) == 10 and sum(weights.values()) == 45

OFFSHORE_BONUS = 0.5   # verified offshore delivery of the qualification (◆) earns 1.5x the occupation weight

def coverage(row):
    s = 0.0
    for k, wt in weights.items():
        v = row.get(f"{k}_status")
        base = wt if v == "Y" else wt / 2 if v == "L" else 0
        if row.get(f"{k}_offshore") == "Y":
            base = wt * (1 + OFFSHORE_BONUS)
        s += base
    return s

rto["coverage_score"] = rto.apply(coverage, axis=1)
rto["tier_order"] = pd.to_numeric(rto.tier, errors="coerce").fillna(9)
rto = rto.sort_values(["tier_order", "coverage_score"], ascending=[True, False]).reset_index(drop=True)
rto["rank"] = [i + 1 if t < 9 else "–" for i, t in enumerate(rto.tier_order)]
rto = rto.drop(columns="tier_order")
rto.insert(0, "rank", rto.pop("rank"))
rto.to_csv(os.path.join(OUT, "rto_partner_ranking.csv"), index=False)

# ---- Route B ----
short = rto[rto["rank"].isin([1, 2, 3, 4, 5, 6])]
SUPPLY = {"cook": ("Partial", 50), "mech": ("Partial", 50), "fitter": ("Verified", 100), "welder": ("Verified", 100),
          "carpenter": ("Verified, method gap", 50), "painter": ("Verified", 100)}
rows = []
for u, r, t, adj in zip(final.unit_group, final.new_rank, final.title, final.adjusted_score):
    k = KEY[u]
    if k not in SUPPLY:          # care goes to the unskilled (care) stream; Chef is not scored for Route B (no supply verdict)
        continue
    ticks = short.loc[short[f"{k}_status"] == "Y", "provider"].tolist()
    rto_score = 100 if len(ticks) >= 2 else 50 if len(ticks) == 1 else 0
    verdict, sup = SUPPLY[k]
    rows.append(dict(occupation=t, final_rank=r, final_occupation_score=adj, indonesian_supply=verdict, supply_score=sup,
                     shortlisted_rtos_with_evidence="; ".join(ticks) or "None", rto_score=rto_score))
sb = pd.DataFrame(rows)
# The three criteria are all nominally 0-100, but their realised spreads are not comparable: these six
# are all funnel finalists, so final_occupation_score spans only about 16 points, while rto_score takes
# the full 0/50/100. Weighted raw, the 50% occupation term contributed under a quarter of the reachable
# movement. z-standardise first so 50/25/25 means 50/25/25, then re-express on the occupation-score
# scale so the published figures stay readable.
zs = lambda s: (s - s.mean()) / s.std(ddof=0) if s.std(ddof=0) > 0 else s * 0.0   # a criterion equal for every occupation cannot separate them
blend = 0.50 * zs(sb.final_occupation_score) + 0.25 * zs(sb.supply_score) + 0.25 * zs(sb.rto_score)
sb["suitability"] = (sb.final_occupation_score.mean() + blend * sb.final_occupation_score.std(ddof=0)).round(1)
sb = sb.sort_values("suitability", ascending=False)
sb.insert(0, "rank", range(1, len(sb) + 1))
sb.to_csv(os.path.join(OUT, "stream_b_suitability.csv"), index=False)

# ---- Route C ----
c = sc.copy()
c["course_weeks"] = pd.to_numeric(c.course_weeks, errors="coerce")
c["paid_work_after_weeks"] = pd.to_numeric(c.paid_work_after_weeks, errors="coerce")
c["total_weeks"] = c.course_weeks + c.paid_work_after_weeks
c["total_years"] = (c.total_weeks / 52).round(1)
# Data convention (see rto source CSV): weeks are left blank exactly where the analyst judged the
# occupation "not suited to Stream C" (Metal Fitters, Chef) — blank means unsuitable, not missing.
c["suited_to_stream_c"] = c.total_weeks.notna()
c.to_csv(os.path.join(OUT, "stream_c_time_to_visa.csv"), index=False)

# ---- check against the published figures (updated 14 Dec 2026: training.gov.au scope check for RTO statuses and A.2 re-rank scores; earlier 10 Dec 2026: BP0014 complete grant re-base, BP0014
#      Indonesian-grant penetration replacing the Census 2021 index, and z-standardised weighting in
#      Step 7 and Route B so the declared coefficients match their actual influence) ----
pub_cov = {"CQUniversity": 48.0, "Melbourne Polytechnic": 43.5, "Holmesglen Institute": 36.0, "University of New England (UNE)": 14.0, "TAFE Queensland": 62.5, "CDU TAFE": 51.0, "The Gordon Institute of TAFE": 45.0, "TAFE SA": 45.0, "RMIT University (vocational)": 16.0, "TAFE NSW": 45.0, "Chisholm Institute": 44.0, "South West TAFE": 44.0, "Box Hill Institute": 37.0, "William Angliss Institute": 24.0, "South Metropolitan TAFE": 45.0, "North Metropolitan TAFE": 45.0, "Kangan Institute": 45.0, "SuniTAFE": 44.0, "Federation University TAFE": 35.0}
for p, v in pub_cov.items():
    assert rto.loc[rto.provider == p, "coverage_score"].item() == v, p
pub_sb = {"Cooks": 81.8, "Metal Fitters and Machinists": 77.5, "Structural Steel and Welding Trades Workers": 77.0, "Motor Mechanics": 76.7, "Painting Trades Workers": 75.0, "Carpenters and Joiners": 73.2}
for t, v in pub_sb.items():
    assert sb.loc[sb.occupation == t, "suitability"].item() == v, t
print(rto[["rank", "provider", "tier", "coverage_score"]].to_string(index=False))
print(sb[["rank", "occupation", "suitability"]].to_string(index=False))
print(c[["occupation", "total_weeks", "total_years"]].to_string(index=False))
print("All published figures reproduced.")
