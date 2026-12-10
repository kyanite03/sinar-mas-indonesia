"""Step 7: the risk register behind the final report (Section 2/3 key risks + Appendix H full register) and the risk matrix (figure 22).

Run: python3 code/pipeline/analysis/07_risk_register.py  ->  data/outputs/risk/risk_register.csv

Updated 10 Dec 2026 from WS2_Risks.md (P/M/O/E numbering):
  - 20 Key Risks (key_risk=True) appear in the main report Risks section and Figure 22 (risk matrix).
  - 8 Secondary WS2 Risks (key_risk=False) appear in Appendix H alongside the 16 WS1 demand-side & data-limitation risks.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "data" / "outputs" / "risk"
OUT.mkdir(parents=True, exist_ok=True)

LIKELIHOOD = ["Low", "Medium", "High"]
IMPACT = ["Low", "Low–medium", "Medium", "High"]

# id, group, key_risk, short label, risk, likelihood, impact, rating_label, mitigation, owner, status
R = [
    # A. Policy and Visa
    ("P1", "Policy and visa", True, "Salary floor (A$79,423) excludes entry roles",
     "Core Skills Income Threshold (A$79,423 from 1 July 2026; 10% DAMA concession A$71,481) excludes most entry-level roles",
     "High", "Medium", "High (6)", "Use labour agreements and DAMAs; target CSOL occupations paid near the floor; lead with care.", "Talent Hub; employers", "Existing"),
    ("P2", "Policy and visa", True, "Hospitality & non-resources trades not Priority 1",
     "Hospitality and non-resources trades sit outside first-priority processing under MD 121/122; offshore ranks below onshore",
     "High", "Medium", "High (6)", "Weight pilot towards care; plan 6–8 month processing timelines; lodge complete applications.", "Talent Hub", "Existing"),
    ("P4", "Policy and visa", True, "Election-driven cuts to temporary migration",
     "Major party migration settings differ materially; policy tightening could reduce temporary skilled intakes",
     "Medium", "High", "High (6)", "Target pilot arrivals before next election; diversify occupations; monitor policy developments.", "Talent Hub", "New"),
    ("P5", "Policy and visa", True, "Indonesian assessment exemption removed",
     "IMMI 18/039 may be amended to add Indonesia to mandatory 482 skills-assessment list",
     "Low", "Medium", "Low (2)", "Maintain pre-departure skills testing; prepare MSA-ready documentation.", "Talent Hub", "Existing"),
    ("P6", "Policy and visa", True, "Offshore Cert III treated as overseas qual",
     "Certificate III completed in Indonesia treated as overseas qualification, requiring CWA or ANMAC assessment for care",
     "High", "Medium", "High (6)", "Budget assessments (A$545–595) and obtain written confirmation from assessors.", "RTO partner", "Existing"),
    ("P7", "Policy and visa", False, "Skills-assessment delays and fee increases",
     "TRA assessment delays and fee changes extend pre-departure timelines",
     "Medium", "Medium", "Medium (4)", "Build assessment time into planning; review fees regularly.", "Talent Hub; RTO partner", "New"),
    ("P8", "Policy and visa", True, "Indonesian regulatory change (Law 18/2017)",
     "Ongoing amendments to Law 18/2017 and KP2MI implementing regulations (incl. Reg 17/2025 & Reg 2/2026)",
     "Medium", "High", "High (6)", "Retain Indonesian legal counsel and engage KP2MI early.", "Talent Hub; Indonesian counsel", "New"),
    ("P10", "Policy and visa", False, "Sponsor compliance burden deters employers",
     "Labour market testing (28 days) and ongoing sponsor obligations deter smaller employers",
     "Medium", "Medium", "Medium (4)", "Provide employer compliance toolkit and templates.", "Talent Hub; employers", "New"),

    # B. Market and Employer
    ("M1", "Market and employer", True, "Few employers hire offshore",
     "Few employers hire offshore and demand for Indonesian workers is unproven (583 of 2,649 ACILA visas offshore to early 2025)",
     "High", "High", "Critical (9)", "Secure letters of intent before training starts; begin with employers already hiring offshore.", "Talent Hub", "Existing"),
    ("M2", "Market and employer", True, "Competition from Philippines, India & Nepal",
     "Philippines, India and Nepal dominate Australia's sponsored migration and have stronger English or scale",
     "High", "Medium", "High (6)", "Position Indonesia as a complementary source country; sell IMMI 18/039 exemption and pre-tested cohorts.", "Talent Hub", "Existing"),
    ("M3", "Market and employer", True, "Aged care LA requires union MoU",
     "Aged Care Industry Labour Agreement requires employers to sign a union MoU",
     "Medium", "Medium", "Medium (4)", "Focus on employers that already hold an active ACILA.", "Talent Hub; care employers", "Existing"),
    ("M5", "Market and employer", True, "Single care partner dependency",
     "ARRCS Indonesian intake is currently tied to Talent Connect",
     "Medium", "High", "High (6)", "Secure a second aged care labour-agreement holder by February 2027.", "Talent Hub", "Existing"),
    ("M7", "Market and employer", True, "Reliance on time-limited agreements",
     "DAMA and labour agreement renewals are uncertain (e.g. South West DAMA ends Dec 2026)",
     "Medium", "Medium", "Medium (4)", "Diversify employer base and recheck official Home Affairs register before each outreach wave.", "Talent Hub", "New"),
    ("M8", "Market and employer", True, "Employers struggle with upfront costs",
     "Aged care profitability under pressure; employers must fund sponsorship, SAF levy and placement costs",
     "High", "Medium", "High (6)", "Prioritise financially stronger providers; explore IA-CEPA Katalis co-funding for pilot.", "Talent Hub", "New"),
    ("M10", "Market and employer", False, "Retention and sponsor switching",
     "High turnover in rural/aged care workforce (27% rural aged care turnover) and sponsor mobility",
     "High", "Medium", "High (6)", "Increase pastoral support, regional housing planning and retention support.", "Talent Hub; employers", "New"),
    ("M12", "Market and employer", False, "Japan SSW competes for same workers",
     "Japan's SSW caregiver program (26,433 Indonesians by Jun 2026) and Fuji Academy in BSD City recruit from the same pool",
     "High", "Medium", "High (6)", "Position Australia on higher Award pay (~A$71,800/yr) and clear 2-year PR pathway.", "Talent Hub", "New"),

    # C. Operational
    ("O1", "Operational", True, "English proficiency (EF EPI 471)",
     "Indonesia scores 471 (low) on EF EPI 2025; IELTS 5.0–6.0 requirements apply across streams",
     "High", "High", "Critical (9)", "Embed IELTS preparation in all pathways; select at 5.0; lead with care.", "Talent Hub; RTO partner", "Existing"),
    ("O2", "Operational", True, "Lack of formal pay evidence",
     "TRA and visa rules require verifiable formal payroll evidence; cash-paid work does not count",
     "High", "High", "Critical (9)", "Require 12+ months on formal developer-group or partner payroll before visa lodgement.", "Talent Hub; employers", "Existing"),
    ("O3", "Operational", True, "P3MI licence capital & deposit (Rp6.5bn)",
     "Obtaining a P3MI licence directly requires Rp6.5bn in capital and deposit plus recruitment permits",
     "High", "Medium", "High (6)", "Partner with an existing licensed P3MI rather than applying directly.", "Talent Hub", "Existing"),
    ("O4", "Operational", True, "D-HUB 100% foreign ownership unconfirmed",
     "Applicability of 100% SEZ foreign ownership to VET providers (vs QS Top-100 universities) is untested in law",
     "Medium", "Medium", "Medium (4)", "Obtain Indonesian legal advice; keep 67% IA-CEPA joint venture as fallback.", "Developer; Indonesian counsel", "Existing"),
    ("O5", "Operational", True, "Carpentry timber-framing skills mismatch",
     "Australian residential work is mainly timber framing vs Indonesian concrete/masonry construction",
     "High", "Medium", "High (6)", "Introduce framing-specific bridging training; Route B experienced workers only.", "RTO partner", "Existing"),
    ("O7", "Operational", False, "Timeline slippage (up to 2-year build)",
     "Comparable offshore pipelines (e.g. Programmed) took up to two years to reach first placements",
     "High", "Medium", "High (6)", "Separate enrolment and arrival targets; start Wave 1 outreach in Dec 2026.", "Talent Hub", "New"),
    ("O9", "Operational", False, "Assessor document rules unclear",
     "Acceptance of Indonesian transcripts, payslips and placement records by assessors remains uncertain",
     "Medium", "High", "High (6)", "Obtain written confirmation of acceptable evidence from TRA, CWA and ANMAC.", "Talent Hub; RTO partner", "New"),
    ("O10", "Operational", False, "Care worker pre-departure screening",
     "Police checks, NDIS Worker Screening and health checks add lead time",
     "Medium", "Low", "Low (2)", "Initiate screening checks early in the training cycle.", "Talent Hub", "New"),
    ("O11", "Operational", True, "Evidence and data gaps (WS1/Sakernas)",
     "Trade-level Indonesian Pool B sizing requires Sakernas microdata; WS1 sector figures pending reconciliation",
     "Medium", "Medium", "Medium (4)", "Submit BPS SILASTIK microdata request; reconcile all WS1/WS2 figures before launch.", "WS1 / WS2", "New"),

    # D. Reputational and Ethical
    ("E1", "Reputational and ethical", True, "Recruitment debt & worker exploitation",
     "ABF enforcement (A$118,197 repayment sanction, Aug 2026), debt-bondage and modern slavery exposure",
     "Medium", "High", "Critical (8)", "Enforce Employer Pays Principle; use licensed P3MI only; audit recruitment chain.", "Talent Hub; P3MI partner", "Existing"),
    ("E2", "Reputational and ethical", True, "Overstaying and cash work after arrival",
     "About 1,800 Indonesian unlawful non-citizens in Australia (Jun 2023); non-compliance risks sponsor sanctions",
     "Low", "Medium", "Low (2)", "Strong visa monitoring, pastoral care and clear PR pathway.", "Employers; Talent Hub", "Existing"),
    ("E3", "Reputational and ethical", False, "Fake recruiters using project name",
     "Widespread overseas job scams in Indonesia (KP2MI removed 7,907 fake job ads in 2026)",
     "High", "Medium", "High (6)", "Use a single verified official recruitment channel and publish anti-scam warnings.", "Talent Hub", "New"),
]

for r in R:
    assert r[5] in LIKELIHOOD and r[6] in IMPACT, r[0]

with open(OUT / "risk_register.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "group", "key_risk", "label", "risk", "likelihood", "impact", "rating_label", "score", "mitigation", "owner", "status"])
    for r in R:
        score = (LIKELIHOOD.index(r[5]) + 1) * (IMPACT.index(r[6]) + 1)
        w.writerow([r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], score, r[8], r[9], r[10]])

print(f"wrote {len(R)} risks ({sum(1 for r in R if r[2])} key, {sum(1 for r in R if not r[2])} appendix-only) to {OUT / 'risk_register.csv'}")
