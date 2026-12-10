"""Step 6 - RTO partner ranking, Route B suitability and Route C time to visa-ready.

The school has two streams: Care stream (no prior paid work required) and Trades & hospitality stream (chefs, cooks, trades). The Trades & hospitality stream has two
entry routes to the same visa and employers: Route B (experienced workers, RPL) and Route C (trainees plus
a year of documented paid work).

Used by: reports/RTO_Partner_Model_BSD.qmd and the delivery-model figures (code/figures.py).

Inputs  (data/market/):          rto_provider_evidence.csv, stream_c_course_duration.csv
        (data/outputs/ranking/):  occupation_rerank_penetration.csv  (final occupation order and score, from 05_jobs_visa_funnel.py)
Outputs (data/outputs/rto/):      rto_partner_ranking.csv, stream_b_suitability.csv, stream_c_time_to_visa.csv

RTO coverage score: each final occupation is weighted by its rank (rank 1 = 9 ... rank 9 = 1).
Personal Care Workers and Aged Carers share one "care" qualification, so care carries both weights.
A provider gets the full weight where it is shown to deliver (Y) and half where it is likely (L). Maximum 45.
Providers are ordered by tier first (1 = ongoing in Indonesia ... 4 = elsewhere, 5 = no offshore delivery
found — ranked last for completeness rather than ruled out), then by coverage.

Route B suitability = 0.50 x final occupation score + 0.25 x Indonesian supply score + 0.25 x RTO evidence score.
  Supply: Verified = 100, Partial = 50 (Carpenters scored 50: Australian timber framing differs from Indonesian practice).
  RTO evidence: shortlisted providers (ranks 1-6) with Y for the occupation: 2+ = 100, 1 = 50, none = 0.
"""
import os
import pandas as pd
from pathlib import Path

D = Path(__file__).resolve().parents[2] / "data"
OUT = os.path.join(D, "outputs", "rto")
os.makedirs(OUT, exist_ok=True)

final = pd.read_csv(os.path.join(D, "outputs", "ranking", "occupation_rerank_penetration.csv"))
rto = pd.read_csv(os.path.join(D, "market", "rto_provider_evidence.csv"))
sc = pd.read_csv(os.path.join(D, "market", "stream_c_course_duration.csv"))

# ---- weights from the final occupation order ----
KEY = {4233: "pcw", 3514: "cook", 4231: "aged", 3212: "mech", 3232: "fitter", 3223: "welder", 3312: "carpenter", 3322: "painter", 3513: "chef"}
w = {KEY[u]: 10 - r for u, r in zip(final.unit_group, final.new_rank)}   # rank 1 -> 9 ... rank 9 -> 1
weights = {"care": w["pcw"] + w["aged"], "cook": w["cook"], "mech": w["mech"], "fitter": w["fitter"],
           "welder": w["welder"], "carpenter": w["carpenter"], "painter": w["painter"], "chef": w["chef"]}
assert sum(weights.values()) == 45

def coverage(row):
    s = 0.0
    for k, wt in weights.items():
        v = row.get(f"{k}_status")
        s += wt if v == "Y" else wt / 2 if v == "L" else 0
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
                     shortlisted_rtos_with_evidence="; ".join(ticks) or "None", rto_score=rto_score,
                     suitability=round(0.5 * adj + 0.25 * sup + 0.25 * rto_score, 1)))
sb = pd.DataFrame(rows).sort_values("suitability", ascending=False)
sb.insert(0, "rank", range(1, len(sb) + 1))
sb.to_csv(os.path.join(OUT, "stream_b_suitability.csv"), index=False)

# ---- Route C ----
c = sc.copy()
c["course_weeks"] = pd.to_numeric(c.course_weeks, errors="coerce")
c["paid_work_after_weeks"] = pd.to_numeric(c.paid_work_after_weeks, errors="coerce")
c["total_weeks"] = c.course_weeks + c.paid_work_after_weeks
c["total_years"] = (c.total_weeks / 52).round(1)
c["suited_to_stream_c"] = c.total_weeks.notna()
c.to_csv(os.path.join(OUT, "stream_c_time_to_visa.csv"), index=False)

# ---- check against the published figures (updated 10 Dec 2026: BP0014 complete grant re-base, 9 priority occupations) ----
pub_cov = {"CQUniversity": 16.5, "Holmesglen Institute": 15.5, "University of New England (UNE)": 14.0, "Melbourne Polytechnic": 13.0, "CDU TAFE": 29.0, "TAFE Queensland": 25.0, "The Gordon Institute of TAFE": 3.5, "Box Hill Institute": 16.5, "William Angliss Institute": 16.0, "South Metropolitan TAFE": 22.5, "North Metropolitan TAFE": 22.5, "Kangan Institute": 12.0, "South Regional TAFE": 21.0, "Central Regional TAFE": 0.0, "North Regional TAFE": 0.0}
for p, v in pub_cov.items():
    assert rto.loc[rto.provider == p, "coverage_score"].item() == v, p
pub_sb = {"Cooks": 82.5, "Motor Mechanics": 77.4, "Metal Fitters and Machinists": 62.4, "Structural Steel and Welding Trades Workers": 61.9, "Carpenters and Joiners": 61.4, "Painting Trades Workers": 60.0}
for t, v in pub_sb.items():
    assert sb.loc[sb.occupation == t, "suitability"].item() == v, t
print(rto[["rank", "provider", "tier", "coverage_score"]].to_string(index=False))
print(sb[["rank", "occupation", "suitability"]].to_string(index=False))
print(c[["occupation", "total_weeks", "total_years"]].to_string(index=False))
print("All published figures reproduced.")
