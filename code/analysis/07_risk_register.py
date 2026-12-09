"""Step 7: the risk register behind the draft final report (Section 3) and the risk matrix (figure 22).

Run: python3 code/analysis/07_risk_register.py  ->  data/outputs/risk/risk_register.csv

The register is hand-coded here, like the employer evidence in 04_employers.py. Each risk carries the
evidence it rests on (reference numbers as in reports/Final_Report_DRAFT.md). Likelihood and impact are
the authors' judgement against the rating definitions in the report's Appendix A.6 (re-checked 9 December 2026),
not measurements. Australian demand risks are still to be added.

Scales: likelihood Low / Medium / High; impact Low / Low-medium / Medium / High.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "outputs" / "risk"
OUT.mkdir(parents=True, exist_ok=True)

LIKELIHOOD = ["Low", "Medium", "High"]
IMPACT = ["Low", "Low–medium", "Medium", "High"]

# id, group, short label (for the matrix key), risk, likelihood, impact, mitigation, owner, evidence
R = [
 ("R1", "Policy and visa", "Salary floor excludes entry roles",
  "The Core Skills Income Threshold (A$79,499 from 1 July 2026) excludes most entry-level roles",
  "High", "Medium", "Use labour agreements and DAMAs, which allow concessions; target occupations on the Core Skills list",
  "Talent Hub operator; employers", "125"),
 ("R2", "Policy and visa", "Hospitality not first-priority processing",
  "Hospitality is outside first-priority visa processing, and offshore applicants rank below onshore ones",
  "High", "Medium", "Weight the pilot to care (first priority); plan 6–8-month visa timelines for hospitality and welding, as Programmed experienced",
  "Talent Hub operator", "42; 21"),
 ("R3", "Policy and visa", "Migration policy tightens",
  "Migration policy tightens (net overseas migration forecast at 245,000 in 2026–27; the Opposition has pledged to cap it at the number of homes built the year before)",
  "Medium", "Medium", "Both major parties pledge to protect skilled and construction visas; spread placements across streams and routes",
  "Talent Hub operator", "300; 301"),
 ("R4", "Policy and visa", "Assessment exemption removed",
  "Indonesia is added to the mandatory 482 skills-assessment list (IMMI 18/039)",
  "Low", "Low–medium", "Keep pre-departure skills testing regardless", "Talent Hub", "8"),
 ("R5", "Policy and visa", "Cert III treated as overseas",
  "A Certificate III completed in Indonesia is treated as an overseas qualification, so care graduates need a skills assessment",
  "High", "Low–medium", "Budget Community Work Australia or ANMAC assessments; confirm the position with both assessors", "RTO partner", "265; 266"),
 ("R6", "Market and employer", "Few employers hire offshore",
  "Few employers hire offshore, and demand for Indonesian workers is unproven (583 of 2,649 aged care agreement visas went offshore, to early 2025)",
  "High", "High", "Letters of intent before training starts; begin with employers already running offshore pipelines",
  "Talent Hub operator (employer engagement)", "44"),
 ("R7", "Market and employer", "Competing source countries",
  "Competition from the Philippines, India and Nepal, which supply far more sponsored workers",
  "High", "Medium", "Sell the assessment exemption, pre-tested cohorts and documented work experience", "Talent Hub operator", "3; 10"),
 ("R8", "Market and employer", "Union MoU for aged care agreement",
  "The aged care labour agreement requires the employer to sign a union MoU",
  "Medium", "Low–medium", "Partner only with employers that already hold an agreement", "Talent Hub operator; care employers", "5"),
 ("R9", "Market and employer", "Labour agreements change or lapse",
  "Employers' labour agreements change or lapse: the South West DAMA is not renewed beyond December 2026, affecting two shortlisted employers that hold other routes (all were checked against the official list, current at 30 Sep 2026)",
  "High", "Low–medium", "Recheck the official Home Affairs list before each outreach wave", "Talent Hub operator", "130; 186"),
 ("R10", "Market and employer", "Single care partner",
  "A single care partner: ARRCS's Indonesian intake is tied to Talent Connect",
  "Medium", "High", "Secure a second aged care agreement holder by February 2027", "Talent Hub operator", "14"),
 ("R11", "Market and employer", "Japan competes for candidates",
  "Japan's caregiver programs recruit from the same pool, including a training centre in BSD City (600+ trainees sent by October 2025; 26,433 Indonesian SSW caregivers by June 2026)",
  "High", "Medium", "Compete on pay and the route to permanent residence; lead the trades streams, where Japan's intake is smaller",
  "Talent Hub operator", "303; 314"),
 ("R12", "Operational", "English",
  "English: Indonesia scores 471 (low) on the EF EPI 2025",
  "High", "High", "Build IELTS training into the curriculum; select at 5.0; lead with care, which has the lowest bar",
  "Talent Hub; RTO partner", "10"),
 ("R13", "Operational", "No formal pay evidence",
  "Candidates lack formal pay evidence (chefs, trades); cash-paid work does not count",
  "High", "High", "12+ months on the developer's group or partner payroll before application", "Talent Hub; employers in Indonesia", "79"),
 ("R14", "Operational", "No licensed placement partner",
  "No suitable licensed P3MI partner is secured; applying for a licence directly needs Rp6.5bn in capital and deposit",
  "Low", "High", "Shortlist and partner with an existing licensed P3MI (many already operate)", "Talent Hub operator", "117"),
 ("R15", "Operational", "Zone ownership unconfirmed",
  "Full foreign ownership of a training provider in the D-HUB zone is not confirmed in law; government guidance ties 100% ownership in special economic zones to foreign higher education providers meeting QS Top-100 criteria",
  "High", "Low–medium", "Confirm with Indonesian counsel before structuring the campus; fall back to a 67% IA-CEPA joint venture",
  "Developer; Indonesian counsel", "268; 112; 323"),
 ("R16", "Operational", "Carpentry skills mismatch",
  "Carpentry skills mismatch: Australian residential work is mainly timber framing, Indonesian construction mainly masonry (team judgement); industry has called for carpenter gap training",
  "High", "Low–medium", "Framing-specific gap training; Route B only", "RTO partner", "320"),
 ("R17", "Worker protection", "Recruitment debt and exploitation",
  "Recruitment debt and exploitation (August 2026: the ABF ordered a NSW aged care provider to repay A$118,197 recovered from 13 workers)",
  "Medium", "High", "Employer-paid model; licensed P3MI partner only; audit agents", "Talent Hub operator; P3MI partner", "299"),
 ("R18", "Worker protection", "Overstaying and cash work",
  "Overstaying and cash work after arrival (about 1,800 Indonesian unlawful non-citizens in Australia at 30 June 2023, a third of them overstaying 15 years or more)",
  "Low", "Low–medium", "Pastoral care; a clear route to permanent residence", "Employers; Talent Hub (pre-departure)", "321"),
]

for r in R:
    assert r[4] in LIKELIHOOD and r[5] in IMPACT, r[0]
with open(OUT / "risk_register.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "group", "label", "risk", "likelihood", "impact", "score", "mitigation", "owner", "evidence_refs"])
    for r in R:
        score = (LIKELIHOOD.index(r[4]) + 1) * (IMPACT.index(r[5]) + 1)   # 1-12, for ordering only
        w.writerow([*r[:6], score, *r[6:]])
print(f"wrote {len(R)} risks to {OUT / 'risk_register.csv'}")
