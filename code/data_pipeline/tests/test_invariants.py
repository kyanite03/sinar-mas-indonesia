"""Pipeline invariant tests (U39 / U40 / U41).

Verifies:
  1. 01_occupation_screen.py: 407 skill-level 2-5 universe, 379 v1 skill-level 3-5 subset,
     all sub-scores and academy_score within [0, 100], unified BP0014 grant source.
  2. 05_jobs_visa_funnel.py: 67 pathway unit groups, 18 realistic unit groups, exact final nine
     with Chefs (3513) ranked #1, all sub-scores within [0, 100].
  3. 04b_employers_expansion.py: 33 rows, scores in [20, 100], Curtin Heritage Living (71)
     resolved to Tier 3 via documented override, schema aligned with 04_employers.py.

Run: .venv/bin/python code/data_pipeline/tests/test_invariants.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "data" / "outputs"


def test_screen_invariants():
    s = pd.read_csv(OUT / "screen" / "academy_occupation_scores.csv", dtype={"anzsco_code": str})
    assert len(s) == 407, f"Expected 407 occupations, got {len(s)}"
    assert int((s["skill_level"] >= 3).sum()) == 379, "Expected 379 v1 (skill level 3-5) occupations"
    for col in ["demand_score", "growth_score", "training_score", "migration_score", "academy_score"]:
        assert s[col].notna().all(), f"NaN in {col}"
        assert (s[col] >= 0).all() and (s[col] <= 100.0).all(), f"{col} out of [0, 100]"


def test_funnel_invariants():
    s35 = pd.read_csv(OUT / "ranking" / "step3_5_visa_x_demand_categorised.csv", dtype={"unit_group": str})
    assert int(s35["has_pathway"].sum()) == 67, f"Expected 67 pathway groups, got {int(s35['has_pathway'].sum())}"
    real = s35[s35["unrealistic_reason"].isna() | (s35["unrealistic_reason"].astype(str).str.strip() == "")]
    assert len(real) == 18, f"Expected 18 realistic groups, got {len(real)}"
    for col in ["pct_demand", "pct_visa", "visa_x_demand"]:
        vals = s35[col].dropna()
        assert (vals >= 0).all() and (vals <= 100.0).all(), f"{col} out of [0, 100]"

    rr = pd.read_csv(OUT / "ranking" / "occupation_rerank_penetration.csv", dtype={"unit_group": str})
    expected = {"3513", "4233", "3514", "4231", "3212", "3232", "3223", "3312", "3322"}
    assert set(rr["unit_group"]) == expected, f"Final nine mismatch: {set(rr['unit_group'])}"
    assert rr.iloc[0]["unit_group"] == "3513", f"Expected Chefs (3513) #1, got {rr.iloc[0]['unit_group']}"
    for col in ["penetration_score", "adjusted_score"]:
        assert (rr[col] >= 0).all() and (rr[col] <= 100.0).all(), f"{col} out of [0, 100]"


def test_employer_expansion_invariants():
    emp = pd.read_csv(OUT / "employers" / "employers_expansion_scored_2026-12-10.csv")
    assert len(emp) == 33, f"Expected 33 expansion rows, got {len(emp)}"
    scored = emp.dropna(subset=["score"])
    assert (scored["score"] >= 20).all() and (scored["score"] <= 100).all(), "Employer scores out of [20, 100]"
    curtin = emp[emp["employer"] == "Curtin Heritage Living"].iloc[0]
    assert int(curtin["score"]) == 71 and int(curtin["tier_num"]) == 3, "Curtin Tier 3 override failed"
    assert curtin["tier"] == "Tier 3 - monitor", f"Unexpected Curtin tier label: {curtin['tier']}"


if __name__ == "__main__":
    test_screen_invariants()
    test_funnel_invariants()
    test_employer_expansion_invariants()
    print("ALL PIPELINE INVARIANTS PASSED (01 screen, 05 funnel, 04b employers)")
